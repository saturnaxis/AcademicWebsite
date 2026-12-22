"""Pure fixture merge; never loaded by the production build."""
from copy import deepcopy
import re
from urllib.parse import quote
from scripts.scix_sync import require

BIB = re.compile(r'[A-Za-z0-9.&]{19}')
def doi(value):
    if not isinstance(value, str): return None
    value = re.sub(r'^https?://(?:dx\.)?doi\.org/|^doi:\s*', '', value.strip(), flags=re.I).lower()
    return value if re.fullmatch(r'10\.\d{4,9}/[^\s<>"\\]+', value) else None

def scix_url(bib):
    return 'https://scixplorer.org/abs/'+quote(bib,safe='')+'/abstract' if isinstance(bib,str) and BIB.fullmatch(bib) else None

def scholarly_links(record):
    links = record.get('links', {})
    result = {}
    d = doi(links.get('publication'))
    if d: result['publication'] = 'https://doi.org/'+quote(d,safe='/():;.-_')
    if scix_url(record.get('bibcode')): result['scix'] = scix_url(record['bibcode'])
    # Existing curated repository associations are the local approval source.
    if re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+/?', links.get('software','')): result['software'] = links['software']
    for key in ('audio','video'):
        if key in links: result[key] = links[key]
    return result

def merge_fixture(local, snapshot, *, aliases=None, overrides=None):
    """Return an isolated candidate; aliases map reviewed bibcodes to local IDs.
    New records remain bibliography-only; never write or publish this result.
    """
    require(snapshot.get('synthetic') is True, 'Only synthetic snapshots allowed')
    rows = deepcopy(local); aliases = aliases or {}; overrides = overrides or {}
    byid = {r['id']:r for r in rows}; require(len(byid)==len(rows),'Duplicate local ID')
    require(set(aliases.values()) <= set(byid) and set(overrides)<=set(byid),'Unknown reviewed ID')
    bibs={}; dois={}
    def index(mapping,key,id):
        if key is not None:
            require(key not in mapping or mapping[key]==id,'Conflicting identifiers')
            mapping[key]=id
    for r in rows:
        index(bibs,r.get('bibcode'),r['id']); index(dois,doi(r.get('links',{}).get('publication')),r['id'])
    for b,id in aliases.items():
        require(scix_url(b) is not None,'Invalid alias'); index(bibs,b,id)
    seen=set(); seen_dois=set(); matched=set(); new=[]
    for p in snapshot['publications']:
        b=p['bibcode']; require(scix_url(b) is not None and b not in seen,'Invalid or duplicate bibcode'); seen.add(b)
        ds=p['doi']; require(isinstance(ds,list) and all(doi(d) for d in ds),'Invalid DOI')
        normalized={doi(d) for d in ds}; require(not seen_dois.intersection(normalized),'Duplicate incoming DOI'); seen_dois.update(normalized)
        candidates={x for x in [bibs.get(b),*(dois.get(doi(d)) for d in ds)] if x is not None}
        require(len(candidates)<=1,'Conflicting matches')
        if not candidates:
            id='scix-'+b.encode().hex(); require(id not in byid,'Local ID collision')
            new.append({'id':id,'bibliography_only':True,'metadata':deepcopy(p)}); continue
        id=candidates.pop(); require(id not in matched,'Multiple records match local ID'); matched.add(id)
        r=byid[id]; old=doi(r.get('links',{}).get('publication'))
        require(not old or not ds or old in [doi(d) for d in ds] or aliases.get(b)==id,'DOI replacement requires review')
        r['bibcode']=b; r['metadata']=deepcopy(p)
        # Keep curated title/author display and all scientific content unchanged.
        if not old and len(ds)==1: r.setdefault('links',{})['publication']='https://doi.org/'+quote(doi(ds[0]),safe='/')
    for id, fields in overrides.items():
        require(set(fields)<= {'title','authors','summary','result','figure','themes','projects','links'},'Invalid override field')
        byid[id].update(deepcopy(fields))
    return {'synthetic':True,'publications':rows,'bibliography_only':new,'metrics':deepcopy(snapshot.get('metrics'))}


def research_projection(local, *, fixture_candidate=None):
    """Project explicit associations only; fixture candidates never enter build inputs.

    Bibliography-only records contribute to collection size, not scientific edges.
    The production caller supplies only validated local records.
    """
    rows = local
    extra = []
    if fixture_candidate is not None:
        require(fixture_candidate.get('synthetic') is True, 'Only isolated fixtures allowed')
        rows = fixture_candidate['publications']
        extra = fixture_candidate['bibliography_only']
        require(all(r.get('bibliography_only') is True and not r.get('themes') for r in extra), 'Unreviewed research association')
    ids = [r['id'] for r in rows + extra]
    require(len(ids) == len(set(ids)), 'Duplicate publication ID')
    return {'bibliography_total': len(ids), 'associated': [r for r in rows if r.get('themes')]}
