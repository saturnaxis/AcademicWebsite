"""Validated identifiers and outgoing links of a paper."""
import re
from urllib.parse import quote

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
