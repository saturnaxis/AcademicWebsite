#!/usr/bin/env python3
"""Generate an offline-friendly, dependency-free static site."""
import argparse, base64, html, json, shutil
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
def read(path):return (ROOT/path).read_text(encoding='utf-8')
def esc(value):return html.escape(str(value),quote=True)
def safe_json(value):return json.dumps(value,ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
def load():
    projects=json.loads(read('data/projects.json'))
    config=json.loads(read('data/config.json'))
    assert len({p['id'] for p in projects})==len(projects)
    for p in projects:
        assert p['public'] is True
        assert p['repo']==f"https://github.com/saturnaxis/{p['id']}"
        assert p['category'] in ('education','research','games')
        if p['homepage']: assert urlparse(p['homepage']).scheme=='https' and urlparse(p['homepage']).hostname=='saturnaxis.github.io'
    return projects,config
def render():
    projects,config=load()
    cards=[]
    for p in projects:
        link=p['homepage'] or p['repo']
        words=' '.join(str(p[k]) for k in ('title','kind','description','id','category')).lower()
        cards.append(f'''<article class="project-card" data-category="{esc(p['category'])}" data-search="{esc(words)}">
<p class="kind">{esc(p['kind'])}</p><h3>{esc(p['title'])}</h3><p class="summary">{esc(p['description'])}</p>
<div class="card-actions"><a href="{esc(link)}" data-launch="{esc(p['id'])}" aria-label="Open {esc(p['title'])}">{'Visit project' if p['homepage'] else 'View repository'}</a><button type="button" data-project-detail="{esc(p['id'])}" aria-label="About {esc(p['title'])}">Details</button></div></article>''')
    result=read('index.template.html')
    substitutions={'CARDS':'\n'.join(cards),'JSON':safe_json(projects),'CONFIG':safe_json(config),'VERSION':read('VERSION').strip(),'TOTAL_COUNT':str(len(projects))}
    for cat in ('education','research','games'):substitutions[cat.upper()+'_COUNT']=str(sum(p['category']==cat for p in projects))
    for key,value in substitutions.items():result=result.replace('@@'+key+'@@',value)
    assert '@@' not in result
    return result
def build(out,preview=None):
    out.mkdir(parents=True,exist_ok=True)
    source=render()
    (out/'index.html').write_text(source,encoding='utf-8')
    for directory in ('css','js','assets'):shutil.copytree(ROOT/directory,out/directory,dirs_exist_ok=True)
    (out/'.nojekyll').touch()
    redirects={'teaching':'projects','latest-research':'research','publications':'publications','about-me':'about','contact-me':'contact'}
    for page,anchor in redirects.items():
        target='../#'+anchor
        directory=out/page;directory.mkdir(exist_ok=True)
        # The contact hash opens the contact dialog in site.js.
        (directory/'index.html').write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page moved | Billy Quarles</title><meta http-equiv="refresh" content="0;url={target}"></head><body><p>This page has moved. <a href="{target}">Open the new page.</a></p></body></html>',encoding='utf-8')
    if preview:
        def uri(name):return 'data:image/jpeg;base64,'+base64.b64encode((ROOT/'assets/images'/name).read_bytes()).decode()
        css=read('css/site.css').replace('../assets/images/carina.jpg',uri('carina.jpg'))
        source=source.replace('<link rel="stylesheet" href="css/site.css">','<style>'+css+'</style>').replace('<script defer src="js/site.js"></script>','').replace('src="assets/images/portrait.jpg"','src="'+uri('portrait.jpg')+'"')
        source=source.replace('</body>','<script>'+read('js/site.js')+'</script>\n</body>')
        preview.parent.mkdir(parents=True,exist_ok=True)
        preview.write_text(source,encoding='utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'_site');p.add_argument('--preview',type=Path);a=p.parse_args();build(a.output,a.preview)
