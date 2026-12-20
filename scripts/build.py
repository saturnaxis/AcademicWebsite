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
def project_art(p,root):
    category=p['category']; artwork=p.get('artwork')
    fallback=f'{root}assets/images/tile-{category}.svg'
    if artwork:
        path=artwork['path']
        assert path.startswith('assets/images/') and '..' not in Path(path).parts
        assert (ROOT/path).is_file() and artwork.get('credit')
        alt=artwork.get('alt','')
        return f'<div class="project-art"><img src="{esc(root+path)}" data-fallback="{esc(fallback)}" alt="{esc(alt)}" width="640" height="360" loading="lazy" decoding="async"></div>'
    return f'<div class="project-art"><img src="{esc(fallback)}" alt="" width="640" height="360" loading="lazy" decoding="async"></div>'
def render(page='home'):
    projects,config=load();root='' if page=='home' else '../';cards=[]
    selected=[p for p in projects if p['category']==page]
    if page=='education':
        order=('Current course resources','Companion references','Course archives')
        selected.sort(key=lambda p:order.index(p['group']))
    if page=='research':
        order=('Planetary orbital stability','Exomoons and tides','Climate and habitability','Research guides and tutorials')
        selected.sort(key=lambda p:order.index(p['group']))
    for p in selected:
        link=p['homepage'] or p['repo'];words=' '.join(str(p.get(k,'')) for k in ('title','kind','description','id','category','group')).lower()
        cards.append(f'''<article class="project-card" data-category="{esc(p['category'])}" data-search="{esc(words)}">{project_art(p,root)}<div class="project-body"><p class="kind">{esc(p['kind'])}</p>{f'<p class="project-group">{esc(p["group"])}</p>' if p.get("group") else ""}<h3><button type="button" data-project-detail="{esc(p['id'])}">{esc(p['title'])}</button></h3><p class="summary">{esc(p['description'])}</p><div class="card-actions"><a href="{esc(link)}" target="_blank" rel="noopener noreferrer" data-launch="{esc(p['id'])}">{'Visit project' if p['homepage'] else 'View repository'} ↗</a><button type="button" data-project-detail="{esc(p['id'])}" aria-label="Details for {esc(p['title'])}">Details</button></div></div></article>''')
    if page=='home':body=section('home')+section('projects')
    elif page in ('education','research','games'):
        intro=section('research') if page=='research' else ''
        catalog=section('catalog');start=catalog.index('<div class="filters"');end=catalog.index('</div>',start)+6;catalog=catalog[:start]+catalog[end:]
        category_nav='<nav class="category-nav" aria-label="Project categories"><a href="../index.html#projects">Dashboard</a>'+''.join(f'<a href="../{cat}/"'+(' aria-current="page"' if cat==page else '')+f'>{cat.title()}</a>' for cat in ("education","research","games"))+'</nav>'
        body=f'<section class="wrap section" id="projects">{category_nav}<p class="eyebrow dark">Project dashboard</p><h1>{page.title()}</h1><p class="lead">{ "Open course materials, mathematical companions and archived teaching resources. Search by course number, topic or resource type." if page=="education" else "Explore public research software, data and computational tutorials. Search by scientific theme, topic or resource type." if page=="research" else "Explore three Physics Quest adventures: platforming, apparatus puzzles and role-playing. Search by gameplay style or scientific topic."}</p>{catalog}</section>'+intro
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
    out = Path(out)
    if out.is_symlink():
        raise ValueError("Build output must not be a symlink")
    out = out.resolve()
    if out == ROOT or out in ROOT.parents or any(out == ROOT/d or ROOT/d in out.parents or out in (ROOT/d).parents for d in ('assets','css','js','data','sections','scripts','tests','Design','.github')):
        raise ValueError("Build output overlaps source directories")
    if out.exists() and any(out.iterdir()):
        if not (out/'.nojekyll').is_file() or not (out/'index.html').is_file():
            raise ValueError("Refusing to clean an unrecognized output directory")
        shutil.rmtree(out)
    out.mkdir(parents=True,exist_ok=True)
    for page in PAGES:
        directory=out if page=='home' else out/page;directory.mkdir(exist_ok=True);(directory/'index.html').write_text(render(page),encoding='utf-8')
    for directory in ('css','js','assets'):shutil.copytree(ROOT/directory,out/directory,dirs_exist_ok=True)
    (out/'.nojekyll').touch()
    for page,target in {'teaching':'../education/','latest-research':'../research/','about-me':'../about/','contact-me':'../#contact'}.items():
        directory=out/page;directory.mkdir(exist_ok=True);(directory/'index.html').write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, follow"><title>Page moved | Billy Quarles</title><meta http-equiv="refresh" content="0;url={target}"></head><body><a href="{target}">Open the new page</a></body></html>')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'_site');a=p.parse_args();build(a.output)
