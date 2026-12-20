#!/usr/bin/env python3
"""Build the static portfolio, with relative links for project Pages hosting."""
import argparse, html, json, shutil
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
PAGES=('home','education','research','games','publications','about')
def read(path):return (ROOT/path).read_text(encoding='utf-8')
def esc(value):return html.escape(str(value),quote=True)
def safe_json(value):return json.dumps(value,ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
def load():
    projects=json.loads(read('data/projects.json'));config=json.loads(read('data/config.json'))
    assert len({p['id'] for p in projects})==len(projects)
    for p in projects:
        assert p['public'] is True and p['repo']==f"https://github.com/saturnaxis/{p['id']}"
        assert p['category'] in ('education','research','games')
        if p['homepage']:assert urlparse(p['homepage']).scheme=='https' and urlparse(p['homepage']).hostname=='saturnaxis.github.io'
    return projects,config
def section(name):return read(f'sections/{name}.html')
def render(page='home'):
    projects,config=load();root='' if page=='home' else '../';cards=[]
    selected=[p for p in projects if p['category']==page]
    for p in selected:
        link=p['homepage'] or p['repo'];words=' '.join(str(p[k]) for k in ('title','kind','description','id','category')).lower()
        cards.append(f'''<article class="project-card" data-category="{esc(p['category'])}" data-search="{esc(words)}"><p class="kind">{esc(p['kind'])}</p><h3><button type="button" data-project-detail="{esc(p['id'])}">{esc(p['title'])}</button></h3><p class="summary">{esc(p['description'])}</p><div class="card-actions"><a href="{esc(link)}" target="_blank" rel="noopener noreferrer" data-launch="{esc(p['id'])}">{'Visit project' if p['homepage'] else 'View repository'} ↗</a><button type="button" data-project-detail="{esc(p['id'])}">Details</button></div></article>''')
    if page=='home':body=section('home')+section('projects')
    elif page in ('education','research','games'):
        intro=section('research') if page=='research' else ''
        catalog=section('catalog');start=catalog.index('<div class="filters"');end=catalog.index('</div>',start)+6;catalog=catalog[:start]+catalog[end:]
        body=f'<section class="wrap section" id="projects"><p class="eyebrow dark">Project dashboard</p><h1>{page.title()}</h1><p class="lead">Explore public {page} projects.</p>{catalog}</section>'+intro
    else:body=section(page).replace('<h2>','<h1>',1).replace('</h2>','</h1>',1)
    result=read('index.template.html').replace('@@BODY@@',body)
    subs={'ROOT':root,'PAGE_TITLE': 'Physics & Astronomy' if page=='home' else page.title(),'CARDS':'\n'.join(cards),'JSON':safe_json(projects),'CONFIG':safe_json(config),'VERSION':read('VERSION').strip(),'TOTAL_COUNT':str(len(selected))}
    for cat in ('education','research','games'):subs[cat.upper()+'_COUNT']=str(sum(p['category']==cat for p in projects))
    for key,value in subs.items():result=result.replace('@@'+key+'@@',value)
    result=result.replace('href="css/','href="'+root+'css/').replace('src="js/','src="'+root+'js/')
    result=result.replace('id="project-launch"','id="project-launch" target="_blank" rel="noopener noreferrer"').replace('id="project-repo"','id="project-repo" target="_blank" rel="noopener noreferrer"')
    current=root+('index.html' if page=='home' else page+'/');result=result.replace(f'<a href="{current}">',f'<a href="{current}" aria-current="page">',1)
    assert '@@' not in result
    return result
def build(out):
    out.mkdir(parents=True,exist_ok=True)
    for page in PAGES:
        directory=out if page=='home' else out/page;directory.mkdir(exist_ok=True);(directory/'index.html').write_text(render(page),encoding='utf-8')
    for directory in ('css','js','assets'):shutil.copytree(ROOT/directory,out/directory,dirs_exist_ok=True)
    (out/'.nojekyll').touch()
    for page,target in {'teaching':'../education/','latest-research':'../research/','about-me':'../about/','contact-me':'../#contact'}.items():
        directory=out/page;directory.mkdir(exist_ok=True);(directory/'index.html').write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, follow"><title>Page moved | Billy Quarles</title><meta http-equiv="refresh" content="0;url={target}"></head><body><a href="{target}">Open the new page</a></body></html>')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'_site');a=p.parse_args();build(a.output)
