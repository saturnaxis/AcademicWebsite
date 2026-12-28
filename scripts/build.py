#!/usr/bin/env python3
"""Build the static portfolio, with relative links for project Pages hosting."""
import argparse, html, json, shutil, re, math, hashlib
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlparse
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.publication_merge import scix_url
from scripts.content import load as load_content, fold, institution_id, page_contents, recent_activity, teaching_portfolio, research_navigation, research_theme_cards, research_theme_page, postcard, featured_research, study_href
from scripts.addresses import MOVED, NOT_FOUND, address_tags, load_site, moved_page, not_found_page, robots, site_map, site_path
from scripts.career import CV_DESCRIPTION, CV_TITLE, about_page, cv_page, load_career
from scripts.games import check_catalog, game_details, game_guides, guide_links, load_games, load_guides
from scripts.labels import page_labels
from scripts.media_mentions import load_mentions, media_carousel
from scripts.papers import all_papers, constellation, load_papers, paper_card, publications_page
from scripts.records import RECORD_PAGES, load_records, record_page
ROOT=Path(__file__).resolve().parents[1]
PAGE_CATEGORIES={'teaching':'education','research':'research','games':'games'}
CATEGORY_PAGES={category:page for page,category in PAGE_CATEGORIES.items()}
RECORD_ROUTES=tuple('research/'+name for name in RECORD_PAGES)
PAGES=('home','teaching','research','publications','games','about','about/cv','teaching/dashboard',*RECORD_ROUTES)
CONTACT_PRIVACY=('<p class="muted">When you send the contact form, Formspree receives your name, email address, subject and message. '
                 'It delivers them to me and stores a copy on servers in the United States. Nothing is sent before you press Send message.</p>')
def read(path):return (ROOT/path).read_text(encoding='utf-8')
def esc(value):return html.escape(str(value),quote=True)
def safe_json(value):return json.dumps(value,ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
GROUPS = {'education': ('Current course resources','Companion references','Course archives'), 'research': ('Planetary orbital stability','Exomoons and tides','Climate and habitability','Research guides and tutorials'), 'games': ('Research-inspired action','Physics puzzles and exploration','Science fiction and exploration')}
def require(condition, message):
    if not condition: raise ValueError(message)
def validate_config(config):
    require(isinstance(config, dict) and set(config)=={'analyticsMeasurementId','contactEndpoint'}, 'Configuration must contain only the two public integration identifiers')
    for key, pattern in [('analyticsMeasurementId',r'G-[A-Z0-9]+'),('contactEndpoint',r'https://formspree\.io/f/[A-Za-z0-9]+')]:
        value=config[key]
        require(isinstance(value,str) and (not value or re.fullmatch(pattern,value)), f'Invalid public configuration: {key}')
def validate_profile(profile):
    require(isinstance(profile,dict) and set(profile)=={'name','social','scholarly'}, 'Invalid profile fields')
    require(profile['name']=='Billy Quarles', 'Invalid profile name')
    patterns={'x':r'https://x\.com/[A-Za-z0-9_]{1,15}', 'linkedin':r'https://www\.linkedin\.com/in/[A-Za-z0-9_-]+/?', 'github':r'https://github\.com/[A-Za-z0-9-]+', 'orcid':r'https://orcid\.org/\d{4}-\d{4}-\d{4}-\d{3}[0-9X]', 'scix':r'https://scixplorer\.org/[A-Za-z0-9/_-]+', 'googleScholar':r'https://scholar\.google\.com/citations\?user=[A-Za-z0-9_-]+'}
    for group,keys in [('social',{'x','linkedin','github'}),('scholarly',{'orcid','scix','googleScholar'})]:
        values=profile[group]
        require(isinstance(values,dict) and set(values)==keys, 'Invalid profile group: '+group)
        for key,value in values.items():
            require(value is None or (isinstance(value,str) and re.fullmatch(patterns[key],value)), 'Invalid profile URL: '+key)

def footer_pages(root):
    pages=(('Teaching','teaching/'),('Research','research/'),('Publications','publications/'),('Games','games/'),('About','about/'),('CV','about/cv/'))
    return '<nav class="footer-pages" aria-label="Site pages">'+''.join(f'<a href="{root}{path}">{label}</a>' for label,path in pages)+'</nav>'

def render_social(profile,root):
    validate_profile(profile)
    labels={'github':'GitHub','x':'X','linkedin':'LinkedIn'}
    scholarly=(('ORCID',profile['scholarly']['orcid']),('Google Scholar',profile['scholarly']['googleScholar']),('SciX library',profile['scholarly']['scix']))
    papers=[f'<a href="{esc(url)}" rel="me noreferrer">{label}</a>' for label,url in scholarly if url]
    links=[f'<a href="{esc(profile["social"][key])}" rel="me noreferrer"><img src="{root}assets/icons/{key}.svg" alt="" width="24" height="24">{label}</a>' for key,label in labels.items() if profile['social'][key]]
    group=lambda name,label,links: f'<div class="{name}" role="group" aria-label="{label}">'+''.join(links)+'</div>' if links else ''
    return group('footer-scholarly','Research profiles',papers),group('footer-social','Other profiles',links)

def validate_projects(projects):
    require(isinstance(projects,list), 'Projects must be a list')
    seen=set()
    for p in projects:
        require(isinstance(p,dict), 'Project must be an object')
        require(set(p)<= {'id','category','title','kind','description','repo','homepage','public','featured','group','artwork'}, 'Unexpected project metadata field')
        for key in ('id','category','title','kind','description','repo','group'):
            require(isinstance(p.get(key),str) and p[key].strip(), f'Missing or invalid project field: {key}')
        ident=p['id']; category=p['category']
        require(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*',ident) and ident.lower() not in seen, 'Invalid or duplicate project identifier')
        seen.add(ident.lower())
        require(p.get('public') is True and p['repo']==f'https://github.com/saturnaxis/{ident}', f'Invalid public repository: {ident}')
        require(category in ('education','research','games'), f'Invalid category: {ident}')
        require(p['group'] in GROUPS[category], f'Invalid group: {ident}')
        require('homepage' in p, f'Missing homepage: {ident}')
        homepage=p['homepage']
        require(homepage is None or isinstance(homepage,str), f'Invalid homepage: {ident}')
        if homepage:
            require(re.fullmatch(r'https://saturnaxis\.github\.io/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*/?',homepage) and all(x not in ('.','..') for x in urlparse(homepage).path.split('/')) and urlparse(homepage).path.split('/')[1].lower()==ident.lower(), f'Invalid homepage: {ident}')
        if 'featured' in p: require(isinstance(p['featured'],bool), f'Invalid featured flag: {ident}')
        if 'artwork' in p:
            art=p['artwork']; require(isinstance(art,dict) and {'path','alt','credit'}<=set(art)<={'path','alt','credit','url'} and all(isinstance(v,str) for v in art.values()), f'Invalid artwork metadata: {ident}')
            path=art['path']; asset=(ROOT/path).resolve()
            require(re.fullmatch(r'assets/images/[A-Za-z0-9_.-]+',path) and asset.is_relative_to((ROOT/'assets/images').resolve()) and asset.is_file() and art.get('url','https://').startswith('https://') and ('url' not in art or art['credit'].strip()), f'Invalid artwork: {ident}')
def load():
    projects=json.loads(read('data/projects.json'));config=json.loads(read('data/config.json'))
    validate_config(config);validate_projects(projects);load_content(projects)
    return projects,config
def section(name):return read(f'sections/{name}.html')
def project_art(p,root):
    category=p['category']; artwork=p.get('artwork')
    fallback=f'{root}assets/images/tile-{category}.svg'
    if artwork:
        path=artwork['path']
        alt=artwork.get('alt','')
        return f'<div class="project-art"><img src="{esc(root+path)}" data-fallback="{esc(fallback)}" alt="{esc(alt)}" width="640" height="360" loading="lazy" decoding="async"></div>'
    return f'<div class="project-art"><img src="{esc(fallback)}" alt="" width="640" height="360" loading="lazy" decoding="async"></div>'
def featured_teaching(projects, root):
    """Curated action tiles referencing the canonical public project inventory."""
    ids=json.loads(read('data/teaching-featured.json'))
    catalog={p['id']:p for p in projects if p['public'] and p['category'] in ('education','games')}
    require(isinstance(ids,list) and len(ids)==4 and all(isinstance(i,str) and i in catalog for i in ids) and len(set(ids))==4, 'Invalid featured teaching selection')
    tiles=[]
    for ident in ids:
        p=catalog[ident]; title=esc(p['title']); link=esc(p['homepage'] or p['repo'])
        tiles.append(f'<article class="teaching-feature"><a class="teaching-feature-link" href="{link}" target="_blank" rel="noopener noreferrer" data-launch="{esc(ident)}" aria-label="Open {title} (opens in new tab)">{project_art(p,root)}<span>{title} ↗</span></a><button type="button" data-project-detail="{esc(ident)}" aria-label="Featured project details: {title}">Details</button></article>')
    tiles.append(f'<a class="teaching-dashboard-tile" href="{root}teaching/dashboard/"><span aria-hidden="true" class="dashboard-mark">▦</span><strong>Open Teaching Dashboard</strong><span>Browse all resources →</span></a>')
    return '<section class="teaching-featured" aria-labelledby="teaching-featured-title"><h2 id="teaching-featured-title">Featured teaching projects</h2><div class="teaching-action-grid">'+''.join(tiles)+'</div></section>'

TEACHING_THEMES = ('Physics','Astronomy and Astrophysics','Mathematics and Computation','Academic Resources','Interactive Learning')
def teaching_groups(projects):
    mapping=json.loads(read('data/teaching-themes.json'))
    eligible={p['id']:p for p in projects if p['category'] in ('education','games') and p['public']}
    require(tuple(mapping)==TEACHING_THEMES,'Invalid teaching themes')
    ids=[i for group in mapping.values() for i in group]
    require(len(ids)==len(set(ids)) and set(ids)<=eligible.keys(),'Invalid teaching theme membership')
    require(all(p['id'] in ids for p in eligible.values() if p['category']=='education'),'Unclassified teaching resource')
    return [(theme,eligible[i]) for theme,group in mapping.items() for i in group]

def leo_graph(projects):
    data=json.loads(read('data/leo-anchors.json'))
    content=load_content(projects)
    papers=all_papers(content,load_papers(content)); picks=constellation(content,papers,json.loads(read('data/constellation.json')))
    themes={s['theme'] for s in data['stars'] if s['theme']}
    memberships={t:{p['id'] for p in papers if t in p['themes']} for t in sorted(themes)}
    data['publication_total']=len({p['id'] for p in papers})
    data['counts']={t:len(ids) for t,ids in memberships.items()}
    data['shared']=[{'source':a,'target':b,'count':len(memberships[a]&memberships[b])} for a in memberships for b in memberships if a<b and memberships[a]&memberships[b]]
    catalog={p['id']:p for p in projects}
    records={r['id']:r for r in content['research']}
    def resource(ident):
        p=catalog[ident]
        return {k:p[k] for k in ('id','title','description')} | {'href':p['homepage'] or p['repo']}
    data['details']={}
    for t in sorted(themes):
        r=records[t]
        related={other for other in themes if other!=t and memberships[t]&memberships[other]}
        for parent in records.values():
            if t in parent.get('children',[]):
                related.update(set(parent['children']) & themes - {t})
        data['details'][t]={'title':r['title'],'overview':r['overview'],
            'projects':[resource(i) for i in r.get('projects',[])],
            'references':[resource(i) for i in r.get('references',[])],
            'papers':[{'id':p['id'],'title':p['title'],'label':short_title(p),'year':p['year'],'reason':' · '.join(reasons)} for p,reasons in picks[t]],
            'related':[{'id':i,'title':records[i]['title'],'shared':len(memberships[t]&memberships[i])} for i in sorted(related)]}
    return data

def short_title(paper):
    """The main title without its subtitle."""
    return paper['title'].removeprefix('Main-sequence systems: ').split(':')[0].split(' around an Earth-mass')[0]

def research_explorer(projects):
    """Papers by topic and year as ordinary links. leo.js adds the choices and the connected view to this list."""
    content=load_content(projects); records={p['id']:p for p in content['publications']}
    papers=[{**p,'label':short_title(p)} for p in sorted(records.values(),key=lambda p:(p['year'],p['id']))]; topics=[r for r in content['research'] if 'children' not in r]
    lanes=[]
    for topic in topics:
        years={}
        for p in papers:
            if topic['id'] in p['themes']: years.setdefault(p['year'],[]).append(p)
        if not years: continue
        rows=''.join(f'<li data-year="{y}"><strong>{y}</strong><ul>'+''.join(f'<li><a href="{esc(study_href(content,records[p["id"]],"../"))}" data-paper="{esc(p["id"])}">{esc(p["label"])}</a></li>' for p in group)+'</ul></li>' for y,group in years.items())
        lanes.append(f'<section class="explorer-lane" data-topic="{esc(topic["id"])}"><h3><a href="{esc(topic["id"])}/">{esc(topic["title"])}</a></h3><ul class="explorer-years">{rows}</ul></section>')
    option=lambda value,label,chosen=False: f'<option value="{esc(value)}"{" selected" if chosen else ""}>{esc(label)}</option>'
    # One topic at a time keeps the opened explorer short however many papers are added.
    choices=option('all','All topics')+''.join(option(t['id'],t['title'],t is topics[0]) for t in topics)
    years=option('all','All years')+''.join(option(y,y) for y in sorted({p['year'] for p in papers}))
    views=''.join(f'<button type="button" data-view="{v}" aria-pressed="{str(v=="time").lower()}">{label}</button>' for v,label in (('time','Research through time'),('connected','Connected research')))
    return ('<details id="research-explorer"><summary>Explore papers by topic and year</summary>'
        '<p>Follow my papers through time or see which topics they share. Each title opens its study.</p>'
        f'<div id="explorer-controls" hidden><div id="explorer-views" role="group" aria-label="Research explorer view">{views}</div>'
        f'<label>Research topic <select id="explorer-topic">{choices}</select></label><label>Publication year <select id="explorer-year">{years}</select></label>'
        '<p id="explorer-status" role="status"></p></div>'
        f'<div id="explorer-connected" hidden></div><div id="explorer-time">{"".join(lanes)}</div></details>')

def leo_preview():
    data=json.loads(read('data/leo-anchors.json'))
    stars={s['id']:s for s in data['stars']}
    def xy(ident):
        s=stars[ident]; return (320-(s['ra_deg']-162)*math.cos(math.radians(19))*15, 150-(s['dec_deg']-19)*15)
    parts=['<svg viewBox="0 0 640 300" role="img" aria-labelledby="leo-title leo-desc"><title id="leo-title">Leo, the Lion</title><desc id="leo-desc">North is up and east is left. Denebola is at the left, the Sickle at the right, and Regulus marks the central research question.</desc>']
    for a,b in data['edges']:
        x,y=xy(a); u,v=xy(b); parts.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{u:.2f}" y2="{v:.2f}" class="leo-line"/>')
    for ident,s in stars.items():
        x,y=xy(ident); center=s['role']=='center'; parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{7 if center else 4}" data-leo-star="{esc(ident)}" class="leo-star{ " leo-heart" if center else ""}"/>')
        if center or ident=='denebola': parts.append(f'<text x="{x:.2f}" y="{y+(33 if center else 22):.2f}" text-anchor="middle">{esc(s["name"])}</text>')
    return ''.join(parts)+'</svg>'

def research_routes(projects):
    return tuple('research/'+r['id'] for r in load_content(projects)['research'] if 'children' not in r)

def credit_link(record):
    return f' <a href="{esc(record["url"])}">{esc(record.get("link","Source"))}</a>' if record.get('url') else ''

def artwork_credits(page, body, projects):
    """Scope decorative credits to rendered content, not embedded catalog JSON."""
    records=json.loads(read('data/artwork-credits.json'))
    entries=[]
    for r in records:
        if r.get('page')==page or re.search(r'(?:src|poster)="[^" ]*/'+re.escape(r['path'])+r'"',body):
            entries.append(f'<li><strong>{esc(r["title"])}</strong>: {esc(r["credit"])}{credit_link(r)}</li>')
    for p in projects:
        art=p.get('artwork')
        if art and art['credit'] and re.search(r'src="[^" ]*'+re.escape(art['path'])+r'"',body):
            entries.append(f'<li><strong>{esc(p["title"])}</strong>: {esc(art["credit"])}{credit_link(art)}</li>')
    if not entries: entries.append('<li>Figure credits are in the captions.</li>')
    return '<details id="artwork-credits" class="artwork-credits"><summary>Image credits</summary><ul>'+''.join(entries)+'</ul></details>'

def artwork_info(records, hero=False):
    label=' / '.join(r['title'] for r in records)
    entries=''.join(f'<p'+(f' data-credit-theme="{esc(r["path"].split("-")[-1].split(".")[0])}"' if hero else '')+f'><strong>{esc(r["title"])}</strong>: {esc(r["credit"])}'+credit_link(r)+'</p>' for r in records)
    return f'<button type="button" class="artwork-info" aria-label="Image credits: {esc(label)}" aria-expanded="false" hidden>ⓘ</button><div class="artwork-overlay" hidden>{entries}<button type="button" class="artwork-dismiss">Close credits</button></div>'

def decorate_artwork(page, body, projects):
    records=json.loads(read('data/artwork-credits.json'))
    # A picture inside a tile that is one link has no room for a second control; its credit is in the footer.
    by_path={r['path']:r for r in records if not r.get('footer_only')}
    by_path.update({p['artwork']['path'].split('/')[-1]:{'title':p['title'],**p['artwork']} for p in projects if p.get('artwork') and p['artwork']['credit']})
    # Do not nest interactive controls inside featured project launch links.
    def wrap(m):
        tag=m.group(0); path=re.search(r'src="[^" ]*/([^/" ]+)"',tag)
        if not path or path[1] not in by_path:return tag
        return '<div class="artwork-local">'+tag+artwork_info([by_path[path[1]]])+'</div>'
    # Featured links retain their launch behavior; move credit controls outside the anchor.
    def featured(m):
        link=m.group(0); path=re.search(r'src="[^" ]*/([^/" ]+)"',link)
        if not path or path[1] not in by_path:return link
        return '<div class="artwork-local featured-credit">'+link+artwork_info([by_path[path[1]]])+'</div>'
    body=re.sub(r'<a class="teaching-feature-link"[^>]*>.*?</a>',featured,body,flags=re.S)
    # Skip featured images already handled above.
    body=re.sub(r'<div class="artwork-local featured-credit">.*?</a>.*?</div></div>|<img\b[^>]*>',lambda m:m.group(0) if m.group(0).startswith('<div') else wrap(m),body,flags=re.S)
    if page=='home':
        body=body.replace('<section id="home" class="hero">','<section id="home" class="hero artwork-local">'+artwork_info([r for r in records if r.get('page')=='home'], hero=True))
    return body

def binary_guide(projects):
    guide=next(p for p in projects if p['id']=='exoplanet-binary')
    return guide['homepage'] or guide['repo']

def render(page='home'):
    projects,config=load();profile=json.loads(read('data/profile.json'));validate_profile(profile);site=load_site();root='' if page=='home' else site_path(site) if page==NOT_FOUND else '../../' if page in ('teaching/dashboard','about/cv') or page.startswith('research/') else '../';cards=[]
    games=load_games()
    category=PAGE_CATEGORIES.get('teaching' if page=='teaching/dashboard' else page)
    selected=[p for p in projects if p['category']==category]
    if category in GROUPS:
        selected.sort(key=lambda p:GROUPS[category].index(p['group']))
    grouped=teaching_groups(projects) if page=='teaching/dashboard' else [(p['group'],p) for p in selected] if page!='teaching' else []
    selected=[p for _,p in grouped]
    previous_group=None
    if page=='games':
        cards.append('<section class="catalog-group games-catalog"><h2 class="sr-only">All games</h2><div class="project-grid">')
    for group,p in grouped:
        link=p['homepage'] or p['repo'];words=' '.join(str(p.get(k,'')) for k in ('title','kind','description','id','category','group')).lower()
        if page!='games' and group != previous_group:
            if previous_group is not None: cards.append('</div></section>')
            cards.append(f'<section class="catalog-group"><h2>{esc(group)}</h2><div class="project-grid">')
            previous_group=group
        action='Play' if p['category']=='games' else 'Visit project' if p['homepage'] else 'View repository'
        cards.append(f'''<article class="project-card" data-category="{esc(p['category'])}" data-theme-group="{esc(group)}" data-search="{esc(words+' '+group.lower())}">{project_art(p,root)}<div class="project-body"><p class="kind">{esc(p['kind'])}</p><h3><button type="button" data-project-detail="{esc(p['id'])}">{esc(p['title'])}</button></h3><p class="summary">{esc(p['description'])}</p><div class="card-actions"><a href="{esc(link)}" target="_blank" rel="noopener noreferrer" data-launch="{esc(p['id'])}" aria-label="{action}: {esc(p['title'])} (opens in new tab)">{action} ↗</a><button type="button" data-project-detail="{esc(p['id'])}" aria-label="Details for {esc(p['title'])}">Details</button></div></div></article>''')
    if previous_group is not None or page=='games': cards.append('</div></section>')
    if page=='home':body=section('home')+section('projects')+media_carousel(load_mentions(),'about/#in-the-media')+recent_activity(load_content(projects),projects,root)
    elif page in PAGE_CATEGORIES or page=='teaching/dashboard':
        intro=section('research').replace('@@LEO_PREVIEW@@',leo_preview()).replace('@@LEO_DATA@@',safe_json(leo_graph(projects))).replace('@@RESEARCH_EXPLORER@@',research_explorer(projects)) if page=='research' else ''
        if page=='teaching': intro='' 
        catalog=section('catalog');start=catalog.index('<div class="filters"');end=catalog.index('</div>',start)+6;catalog=catalog[:start]+catalog[end:]
        if page=='teaching/dashboard':
            catalog=section('catalog');start=catalog.index('<div class="filters"');end=catalog.index('</div>',start)+6
            filters='<div class="filters" role="group" aria-label="Filter teaching themes">'+''.join(f'<button type="button" data-filter="{esc(t)}" aria-pressed="{str(t=="all").lower()}">{esc("All" if t=="all" else t)}</button>' for t in ('all',*TEACHING_THEMES))+'</div>'
            catalog=catalog[:start]+filters+catalog[end:]
        if page=='teaching': catalog=''
        # Three cards need no search.
        if page=='games': guides=load_guides(games);catalog=guide_links(guides)+'<div id="project-grid" class="catalog-groups">@@CARDS@@</div>'+game_guides(guides,projects)
        body=f'<section class="wrap section" id="projects"><p class="eyebrow dark">{("Teaching portfolio" if page=="teaching" else "Research portfolio" if page=="research" else "Games portfolio" if page=="games" else "Project dashboard")}</p><h1>{('Teaching Dashboard' if page=='teaching/dashboard' else page.title())}</h1><p class="lead">{ "Explore course materials, mathematical companions and interactive learning resources." if category=="education" else "Explore my research on planetary systems." if page=="research" else "Learn physics by playing. Each game runs in your browser, with nothing to install and no account."}</p>{(featured_teaching(projects,root)+teaching_portfolio(load_content(projects),projects) if page=='teaching' else '')}{catalog}</section>'
        if page=='research':
            count=sum(p['category']=='research' and p['public'] for p in projects)
            body=intro.replace('@@RESEARCH_CATALOG@@',fold('<h2 id="research-resources-title">Research software and resources</h2>',f'{count} projects','<p>Find software, tutorials and guides for studying planetary systems.</p>'+catalog))
            body=body.replace('@@RESEARCH_THEMES@@',research_theme_cards(load_content(projects)))
            body=body.replace('@@FEATURED_RESEARCH@@',featured_research(load_content(projects),root))
            body=body.replace('@@BINARY_GUIDE@@',esc(binary_guide(projects)))
        if page=="teaching":
            start=body.index('<p class="eyebrow'); end=body.index('<section class="teaching-featured'); body=body[:start]+'<div class="teaching-intro"><div>'+body[start:end]+'</div><img src="../assets/images/teaching-caricature.webp" width="384" height="480" alt="Caricature of Billy Quarles with physics and astronomy motifs" decoding="async"></div>'+body[end:]
            courses=load_content(projects)['courses']; first={c['institution']:c for c in reversed(courses)}
            links=[('teaching-featured-title','Featured projects'),*((institution_id(first[i]),i) for i in dict.fromkeys(c['institution'] for c in courses))]
            opening='<section class="wrap section" id="projects">'; require(body.startswith(opening) and body.endswith('</section>'),'Unexpected Teaching page')
            body='<section class="wrap section contents-layout" id="projects">'+page_contents('Teaching sections',links,body[len(opening):-len('</section>')])+'</section>'
    elif page in RECORD_ROUTES:
        content=load_content(projects)
        body=record_page(page.split('/')[1],load_records(content['publications']),content,binary_guide(projects),root)
    elif page.startswith('research/'):
        body=research_theme_page(load_content(projects),projects,page.split('/',1)[1])
    elif page=='publications':
        content=load_content(projects); body=publications_page(content,load_papers(content),profile)
    elif page=='about': body=about_page(section(page),load_career(),profile)
    elif page==NOT_FOUND: body=not_found_page(root,section('projects'))
    else:
        content=load_content(projects); body=cv_page(load_career(),profile,content,load_papers(content),load_records(content['publications']),content['courses'])
    body=body.replace('@@CARDS@@','\n'.join(cards))
    body+=''.join(game_details(ident,game,root) for ident,game in games.items() if f'data-project-detail="{ident}"' in body)
    if page in ('home','research'):
        content=load_content(projects); records=content['publications']
        shown={p['id'] for d in leo_graph(projects)['details'].values() for p in d['papers']} if page=='research' else set()
        ids=shown or {h['target'] for h in content['highlights'] if h['kind']=='publications'}
        for p in records:
            if p['id'] not in ids: continue
            body+=f'<template id="paper-detail-{esc(p["id"])}">{postcard(p,root,anchor=False)}</template>'
            if page=='research':
                body+=f'<template id="paper-preview-{esc(p["id"])}">{postcard(p,root,variant="contextual",heading=5,anchor=False,study=study_href(content,p,root))}</template>'
        for row in all_papers(content,load_papers(content)):
            if row['id'] in shown and 'study' not in row: body+=f'<template id="paper-detail-{esc(row["id"])}">{paper_card(row,3)}</template><template id="paper-preview-{esc(row["id"])}">{paper_card(row)}</template>'

    credits=artwork_credits(page,body,projects)
    body=decorate_artwork(page,body,projects)
    result=read('index.template.html').replace('@@BODY@@',body).replace('@@ARTWORK_CREDITS@@',credits)
    descriptions={'home':'Billy Quarles, planetary dynamicist and physics and astronomy professor. Explore teaching, research and science games.', 'teaching':'Open physics and astronomy course materials, calculus companions and teaching archives by Billy Quarles.', 'research':'Explore planetary dynamics, orbital stability, exomoons, habitability and computational research resources.', 'games':'Play physics games by Billy Quarles in your browser: a research platformer, a point-and-click mystery and a role-playing adventure.', 'publications':'Search papers by Billy Quarles on exoplanets, exomoons, binary star systems and planetary dynamics.', NOT_FOUND:'This address does not lead to a page. Find teaching resources, research, publications and games by Billy Quarles.', 'about':'Learn about Billy Quarles’s academic background, positions, service and planetary dynamics research.'}
    theme=next((r for r in load_content(projects)['research'] if page=='research/'+r['id']),None) if page.startswith('research/') else None
    record=RECORD_PAGES.get(page.split('/')[1]) if page in RECORD_ROUTES else None
    has_video=any('video' in p for p in load_content(projects)['publications'])
    subs={'CONTACT_PRIVACY':CONTACT_PRIVACY if config['contactEndpoint'] else '','VIDEO_PRIVACY':'<p class="muted">YouTube receives data about your visit, and may use cookies, only when you open one of its videos.</p>' if has_video else '',**dict(zip(('SCHOLARLY','SOCIAL'),render_social(profile,root))),'FOOTER_PAGES':footer_pages(root),'YEAR':str(datetime.now(timezone.utc).year),'DESCRIPTION':esc(('Browse physics, astronomy and mathematics resources by topic.' if page=='teaching/dashboard' else theme['overview'] if theme else record[1] if record else CV_DESCRIPTION if page=='about/cv' else descriptions[page])),'ROOT':root,'PAGE_TITLE': 'Physics & Astronomy' if page=='home' else 'Teaching Dashboard' if page=='teaching/dashboard' else theme['title'] if theme else record[0] if record else CV_TITLE if page=='about/cv' else 'Page not found' if page==NOT_FOUND else page.title(),'CARDS':'\n'.join(cards),'JSON':safe_json(projects),'CONFIG':safe_json(config),'CATEGORY_ROUTES':safe_json(CATEGORY_PAGES),'VERSION':read('VERSION').strip(),'TOTAL_COUNT':str(len(selected))}
    subs['ADDRESS_TAGS']=address_tags(page,html.unescape(subs['PAGE_TITLE']),html.unescape(subs['DESCRIPTION']),site)
    papers=[]
    if page=='publications':
        content=load_content(projects); listed=load_papers(content)
        papers=[*all_papers(content,listed),*(p for p in listed if p['kind']=='book')]
    if labels:=page_labels(page,site,profile,load_career(),papers,theme): subs['ADDRESS_TAGS']+='\n<script type="application/ld+json">'+safe_json(labels)+'</script>'
    for cat in ('education','research','games'):subs[cat.upper()+'_COUNT']=str(sum(p['category']==cat for p in projects))
    for key,value in subs.items():result=result.replace('@@'+key+'@@',value)
    result=result.replace('href="css/','href="'+root+'css/').replace('src="js/','src="'+root+'js/')
    result=result.replace('id="project-launch"','id="project-launch" target="_blank" rel="noopener noreferrer"').replace('id="project-repo"','id="project-repo" target="_blank" rel="noopener noreferrer"')
    current=root+('index.html' if page=='home' else 'teaching/' if page=='teaching/dashboard' else 'research/' if theme or record else 'about/' if page=='about/cv' else page+'/');result=result.replace(f'<a href="{current}">',f'<a href="{current}" aria-current="page">',1)
    require('@@' not in result, 'Unresolved template token')
    return result
def version_assets(markup):
    """Fingerprint local stylesheet/script references, preserving their routes."""
    def fingerprint(match):
        prefix, route, relative = match.groups()
        path = ROOT / relative
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        return prefix + route + relative + '?v=' + digest + '"'
    return re.sub(r'(\b(?:href|src)=")((?:\.\./)*|/(?:[^"/?]+/)*)((?:css|js)/[^"?]+\.(?:css|js))"', fingerprint, markup)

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
    from scripts.media import verify
    verify(ROOT)
    projects,_=load();site=load_site();pages=(*PAGES,*research_routes(projects))
    check_catalog(load_games(),projects)
    for page in pages:
        directory=out if page=='home' else out/page;directory.mkdir(parents=True,exist_ok=True);(directory/'index.html').write_text(version_assets(render(page)),encoding='utf-8')
    # GitHub Pages shows this page for every address that does not exist, at any depth.
    (out/(NOT_FOUND+'.html')).write_text(version_assets(render(NOT_FOUND)),encoding='utf-8')
    (out/'sitemap.xml').write_text(site_map(pages,site),encoding='utf-8');(out/'robots.txt').write_text(robots(site),encoding='utf-8')
    for directory in ('css','js','assets'):shutil.copytree(ROOT/directory,out/directory,dirs_exist_ok=True)
    (out/'.nojekyll').touch()
    for page,target in MOVED.items():
        directory=out/page;directory.mkdir(parents=True,exist_ok=True);(directory/'index.html').write_text(moved_page(target,site),encoding='utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'_site');a=p.parse_args();build(a.output)
