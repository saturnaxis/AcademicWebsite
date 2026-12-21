"""Validated content collections and static scientific postcard rendering."""
import json, re
from html import escape
from urllib.parse import urlsplit
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
FIELDS = {
 'research': ('id','title','overview'),
 'publications': ('id','title','authors','year','type','themes','summary','result','figure','links','projects'),
 'courses': ('id','title','institution','resources'),
 'resources': ('id','project','group'),
 'highlights': ('id','kind','target'),
}
def check(ok, message):
    if not ok: raise ValueError(message)
def text(v): return isinstance(v,str) and bool(v.strip())
def ident(v): return text(v) and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',v)
def url(v):
    if not text(v) or any(c.isspace() or ord(c)<32 for c in v) or '\\' in v: return False
    try:
        p=urlsplit(v)
        return p.scheme=='https' and bool(p.hostname) and not p.username and not p.password and p.port in (None,443)
    except ValueError: return False
def validate(data, projects, root=ROOT):
    check(isinstance(data,dict) and set(data)==set(FIELDS),'Invalid content collections')
    ids={}
    for group, fields in FIELDS.items():
        rows=data[group]; check(isinstance(rows,list),group+' must be a list'); ids[group]=set()
        for r in rows:
            check(isinstance(r,dict) and set(r)==set(fields),group+' invalid fields')
            check(ident(r['id']) and r['id'] not in ids[group],group+' invalid or duplicate ID'); ids[group].add(r['id'])
    project_ids={p['id'] for p in projects}
    def refs(values, allowed):
        check(isinstance(values,list) and all(isinstance(v,str) and v in allowed for v in values) and len(set(values))==len(values),'Invalid or duplicate reference')
    for r in data['research']: check(text(r['title']) and text(r['overview']),'Invalid research theme')
    for r in data['resources']:
        check(r['project'] in project_ids and text(r['group']),'Invalid teaching resource')
        check(any(p['id']==r['project'] and p['category']=='education' for p in projects),'Resource must be teaching project')
    for r in data['courses']:
        check(text(r['title']) and text(r['institution']),'Invalid course'); refs(r['resources'],ids['resources'])
    for r in data['publications']:
        check(text(r['title']) and type(r['year']) is int and 1800<=r['year']<=2100 and text(r['type']),'Invalid publication metadata')
        check(isinstance(r['authors'],list) and bool(r['authors']) and all(text(a) for a in r['authors']),'Invalid authors')
        refs(r['themes'],ids['research']); refs(r['projects'],project_ids)
        s=r['summary']; check(isinstance(s,dict) and set(s)=={'about','importance','relevance'} and all(text(v) for v in s.values()),'Invalid summary')
        check(text(r['result']),'Missing result')
        f=r['figure']
        if f is not None:
            check(isinstance(f,dict) and set(f)=={'path','alt','caption','credit'} and all(text(v) for v in f.values()),'Invalid figure')
            check(re.fullmatch(r'assets/images/[A-Za-z0-9_.-]+\.(?:png|jpg|jpeg|webp|svg)',f['path']) and (root/f['path']).resolve().is_relative_to((root/'assets/images').resolve()) and (root/f['path']).is_file(),'Invalid figure path')
        links=r['links']; check(isinstance(links,dict) and set(links)<= {'publication','software','audio','video'} and all(url(v) for v in links.values()),'Invalid links')
    for r in data['highlights']:
        check(r['kind'] in ('publications','resources','projects'),'Invalid highlight kind')
        check(r['target'] in (project_ids if r['kind']=='projects' else ids[r['kind']]),'Invalid highlight target')
    return data

def load(projects):
    return validate({k:json.loads((ROOT/'data'/f'{k}.json').read_text()) for k in FIELDS},projects)

def postcard(record, root='', compact=False):
    """Render a validated publication; optional media are ordinary links, never embeds."""
    e=lambda v:escape(str(v),quote=True)
    r=record; s=r['summary']; f=r['figure']; parts=[f'<article class="scientific-postcard" id="paper-{e(r["id"])}"><p class="postcard-meta">{e(r["year"])} · {e(r["type"])}</p><h3>{e(r["title"])}</h3><p>{e(", ".join(r["authors"]))}</p>']
    if f: parts.append(f'<figure><img src="{e(root+f["path"])}" alt="{e(f["alt"])}" loading="lazy" decoding="async"><figcaption>{e(f["caption"])} <span>Credit: {e(f["credit"])}</span></figcaption></figure>')
    for key,label in [('about','What is this about?'),('importance','Why is it important in astronomy?'),('relevance','Why do I care?')]: parts.append(f'<h4>{label}</h4><p>{e(s[key])}</p>')
    if not compact: parts.append(f'<h4>Main result</h4><p>{e(r["result"])}</p>')
    links=[f'<a href="{e(r["links"][k])}" rel="noreferrer">{label}</a>' for k,label in [('publication','Read paper'),('software','Software'),('audio','Audio overview'),('video','Video')] if k in r['links']]
    if links: parts.append('<div class="postcard-links">'+''.join(links)+'</div>')
    return ''.join(parts)+'</article>'


def recent_activity(data, projects, root=''):
    """Render curated references, never duplicate project metadata."""
    e=lambda v:escape(str(v),quote=True)
    pubs={r['id']:r for r in data['publications']}
    resources={r['id']:r for r in data['resources']}
    catalog={r['id']:r for r in projects if r['public']}
    papers=[]; other=[]
    for h in data['highlights']:
        if h['kind']=='publications':
            papers.append(postcard(pubs[h['target']],root,compact=True))
        else:
            key=resources[h['target']]['project'] if h['kind']=='resources' else h['target']
            p=catalog[key]; label={'education':'Teaching','games':'Games','research':'Research'}[p['category']]
            other.append(f'<article class="scientific-postcard"><p class="postcard-meta">{label} · Featured resource</p><h3>{e(p["title"])}</h3><p>{e(p["description"])}</p><div class="postcard-links"><a href="{e(p["homepage"] or p["repo"])}">Explore {e(p["title"])}</a></div></article>')
    if not papers and not other: return ''
    # A section heading is followed directly by article headings (h3).
    return '<section id="recent-activity" class="wrap section"><h2>Recent activity</h2><p class="lead">Selected research and educational projects.</p><div class="activity-grid">'+''.join(papers+other)+'</div></section>'
