"""Validated content collections and static scientific postcard rendering."""
import json, re
from datetime import date
from html import escape
from urllib.parse import urlsplit
from pathlib import Path
from scripts.publication_merge import scholarly_links, scix_url
from scripts.citation import ARXIV, aastex, bibtex, citation_details, validate_citation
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
FIGURE_FIELDS = {'path','alt','caption','credit','source_url','source_figure',
                 'license','license_url','permission_status','modifications',
                 'review_evidence','review_date'}

def validate_figure(f, root=ROOT):
    check(isinstance(f,dict) and set(f)==FIGURE_FIELDS,'Invalid figure fields')
    check(all(text(f[k]) for k in FIGURE_FIELDS-{'license_url'}),'Invalid figure metadata')
    check(f['permission_status']=='approved','Figure permission must be approved')
    check(url(f['source_url']),'Invalid figure source URL')
    check(f['license_url'] is None or url(f['license_url']),'Invalid figure license URL')
    check(not f['license'].startswith('CC-') or f['license_url'] is not None,'Creative Commons license requires URL')
    validate_review_date(f['review_date'],'figure')
    validate_image_path(f['path'],root,'figure')

VIDEO_KINDS = {'simulation':'Simulation','explanation':'Explanation','interview':'Interview','coverage':'News coverage'}
VIDEO_SOURCES = {'authors':'From the study authors','publisher':'From the journal publisher','independent':'Independent source'}
VIDEO_CAPTIONS = {'available':'Captions available','automatic':'Automatic captions only','none':'No captions','unconfirmed':''}
# vertical is optional and marks a YouTube Short, which is taller than it is wide.
YOUTUBE_ID = re.compile(r'[A-Za-z0-9_-]{11}')
VIDEO_FIELDS = {'youtube_id','title','creator','kind','source','description','start','captions','review_evidence','review_date'}

SIMULATION_FIELDS = {'path','poster','title','description','credit','permission_status','modifications','review_evidence','review_date'}

def validate_review_date(value, label):
    try: check(text(value) and date.fromisoformat(value).isoformat()==value,f'Invalid {label} review date')
    except ValueError: raise ValueError(f'Invalid {label} review date') from None

MAX_FIGURES = 6

def validate_gallery(record, root=ROOT):
    """Further figures of a study, shown after its main figure in the same popup."""
    gallery=record['gallery']
    check(isinstance(gallery,list) and bool(gallery) and record['figure'] is not None,'A gallery adds to a main figure')
    check(len(gallery)<MAX_FIGURES,f'At most {MAX_FIGURES} figures per study')
    for figure in gallery: validate_figure(figure,root)
    paths=[f['path'] for f in [record['figure'],*gallery]]
    check(len(set(paths))==len(paths),'A figure may appear only once per study')

def validate_image_path(path, root, label):
    check(isinstance(path,str) and re.fullmatch(r'assets/images/[A-Za-z0-9_.-]+\.(?:png|jpg|jpeg|webp|svg)',path) and (root/path).resolve().is_relative_to((root/'assets/images').resolve()) and (root/path).is_file(),f'Invalid {label} path')

def validate_video(v, root=ROOT):
    """One reviewed YouTube video for a study. Structure only; a person confirms the association."""
    check(isinstance(v,dict) and set(v)-{'vertical'}==VIDEO_FIELDS and v.get('vertical',True) is True,'Invalid video fields')
    check(all(text(v[k]) for k in ('title','creator','description','review_evidence')),'Invalid video metadata')
    check(isinstance(v['youtube_id'],str) and YOUTUBE_ID.fullmatch(v['youtube_id']),'Invalid YouTube ID')
    for key,allowed in (('kind',VIDEO_KINDS),('source',VIDEO_SOURCES),('captions',VIDEO_CAPTIONS)):
        check(isinstance(v[key],str) and v[key] in allowed,f'Invalid video {key}')
    check(v['start'] is None or (type(v['start']) is int and 0<v['start']<86400),'Invalid video start time')
    validate_review_date(v['review_date'],'video')

def validate_simulation(s, root=ROOT):
    """One reviewed simulation stored with the site; data/media.json holds its checksum."""
    check(isinstance(s,dict) and set(s)==SIMULATION_FIELDS and all(text(v) for v in s.values()),'Invalid simulation')
    check(s['permission_status']=='approved','Simulation permission must be approved')
    validate_review_date(s['review_date'],'simulation')
    validate_image_path(s['poster'],root,'simulation poster')
    entries=json.loads((root/'data/media.json').read_text()).values()
    check(any(m['path']==s['path'] and m['poster']==s['poster'] and m['required'] is True for m in entries),'Simulation must match a required media record')

# Editorial lengths approved in Design/ROADMAP.md, in words.
STORY_WORDS = {'headline':(6,14), 'overview':(60,90), 'finding':(25,45)}

def validate_story(story, ident):
    check(isinstance(story,dict) and set(story)==set(STORY_WORDS) and all(text(v) for v in story.values()),f'Publication {ident}: invalid story')
    for key,(low,high) in STORY_WORDS.items():
        count=len(story[key].split())
        check(low<=count<=high,f'Publication {ident}: {key} must contain {low}–{high} words, found {count}')

def validate(data, projects, root=ROOT):
    check(isinstance(data,dict) and set(data)==set(FIELDS),'Invalid content collections')
    ids={}
    for group, fields in FIELDS.items():
        rows=data[group]; check(isinstance(rows,list),group+' must be a list'); ids[group]=set()
        for r in rows:
            check(isinstance(r,dict) and set(fields)<=set(r)<=set(fields)|({'code','description','methods','status','resource_roles','summary'} if group=='courses' else {'children','projects','references','keywords'} if group=='research' else {'bibcode','story','gallery','video','simulation','arxiv','citation'} if group=='publications' else set()),group+' invalid fields')
            check(ident(r['id']) and r['id'] not in ids[group],group+' invalid or duplicate ID'); ids[group].add(r['id'])
    project_ids={p['id'] for p in projects}
    def refs(values, allowed, context):
        check(isinstance(values,list), f'{context}: references must be a list')
        seen=set()
        for v in values:
            check(isinstance(v,str), f'{context}: reference must be a string: {v!r}')
            check(v in allowed, f'{context}: unknown reference {v!r}; allowed IDs: {sorted(allowed)}')
            check(v not in seen, f'{context}: duplicate reference {v!r}')
            seen.add(v)
    eligible_research={p['id'] for p in projects if p['category']=='research' and p['public']}
    reference_ids={p['id'] for p in projects if p['id'] in eligible_research and p['group']=='Research guides and tutorials'}
    for r in data['research']:
        refs(r.get('projects',[]),eligible_research-reference_ids,f"Research theme {r['id']} projects")
        refs(r.get('references',[]),reference_ids,f"Research theme {r['id']} references")
        check(text(r['title']) and text(r['overview']),'Invalid research theme')
        # Only a topic with a page of its own has keywords, because they stand on that page.
        words=r.get('keywords')
        check(words is None if 'children' in r else words is None or isinstance(words,list) and bool(words) and all(map(text,words)) and len({w.casefold() for w in words})==len(words),f"Research theme {r['id']}: invalid keywords")
        if 'children' in r:
            refs(r['children'],ids['research'],f"Research theme {r['id']} children")
            check(bool(r['children']) and all('children' not in x for x in data['research'] if x['id'] in r['children']), 'Research umbrella must reference leaf themes only')
    children=[c for r in data['research'] for c in r.get('children',[])]
    check(len(children)==len(set(children)), 'Research theme has multiple umbrella parents')
    for r in data['resources']:
        check(isinstance(r['project'],str) and r['project'] in project_ids and text(r['group']),'Invalid teaching resource')
        check(any(p['id']==r['project'] and p['category'] in ('education','games') and p['public'] for p in projects),'Resource must be public teaching or educational game project')
    for r in data['courses']:
        check(text(r['title']) and text(r['institution']) and all(text(r[k]) for k in ('code','description','methods') if k in r),'Invalid course'); refs(r['resources'],ids['resources'],f"Course {r['id']} ({r['title']}) resources")
        check('summary' not in r or (text(r['summary']) and 15<=len(r['summary'].split())<=25), f"Course {r['id']}: summary must contain 15–25 words")
        check('status' not in r or r['status'] in ('taught','planned'),'Invalid course status')
        roles=r.get('resource_roles',{})
        check(isinstance(roles,dict) and (not roles or set(roles)==set(r['resources'])),'Invalid resource role coverage')
        check(all(isinstance(v,str) and v in RESOURCE_ROLES for v in roles.values()),'Invalid resource role')
        check(r['institution'] not in ('Valdosta State University','University of Nebraska at Kearney') or (not r['resources'] and not roles), f"Historical course {r['id']}: project cross-listing prohibited")
        check('primary' not in roles.values() or r['institution']=='East Texas A&M University','Historical adoption not established')
        for ref,role in roles.items():
            project=next(p for p in projects if p['id']==next(x['project'] for x in data['resources'] if x['id']==ref))
            check((role=='game')==(project['category']=='games'),'Resource role/category mismatch')
    for r in data['publications']:
        check(text(r['title']) and type(r['year']) is int and 1800<=r['year']<=2100 and text(r['type']),'Invalid publication metadata')
        check(isinstance(r['authors'],list) and bool(r['authors']) and all(text(a) for a in r['authors']),'Invalid authors')
        refs(r['themes'],ids['research'],f"Publication {r['id']} themes"); refs(r['projects'],project_ids,f"Publication {r['id']} projects")
        s=r['summary']; check(isinstance(s,dict) and set(s)=={'about','importance','relevance'} and all(text(v) for v in s.values()),'Invalid summary')
        check(text(r['result']),'Missing result')
        if 'story' in r: validate_story(r['story'],r['id'])
        f=r['figure']
        if f is not None:
            validate_figure(f, root)
        if 'gallery' in r:
            check('story' in r,f"Publication {r['id']}: a gallery requires a story"); validate_gallery(r,root)
        if 'video' in r:
            check('story' in r and 'video' not in r['links'],f"Publication {r['id']}: a video requires a story and replaces the video link")
            validate_video(r['video'],root)
        if 'simulation' in r:
            check('story' in r and 'video' not in r and 'video' not in r['links'],f"Publication {r['id']}: a simulation requires a story and replaces a video")
            validate_simulation(r['simulation'],root)
        check('bibcode' not in r or scix_url(r['bibcode']) is not None,'Invalid bibcode')
        links=r['links']; check(isinstance(links,dict) and set(links)<= {'publication','software','audio','video'} and all(url(v) for v in links.values()),'Invalid links')
        check('arxiv' not in r or isinstance(r['arxiv'],str) and ARXIV.fullmatch(r['arxiv']),'Invalid arXiv number')
        if 'citation' in r:
            check(links.get('publication','').startswith('https://doi.org/'),'A citation requires a DOI')
            validate_citation(r['citation'],r); bibtex(r); aastex(r)
    for r in data['highlights']:
        check(r['kind'] in ('publications','resources','projects'),'Invalid highlight kind')
        check(r['target'] in (project_ids if r['kind']=='projects' else ids[r['kind']]),'Invalid highlight target')
    return data

def load(projects):
    return validate({k:json.loads((ROOT/'data'/f'{k}.json').read_text()) for k in FIELDS},projects)

def postcard_authors(authors):
    """Display-only abbreviation for the current given-name-first metadata.

    Preserve explicit surname-first names and hyphenated surnames; canonical
    author strings are never modified. Future complex names need structured metadata.
    """
    formatted=[]
    for name in authors[:4]:
        if ',' in name:
            surname, given = name.split(',', 1)
        else:
            parts=name.split()
            surname, given=parts[-1], ' '.join(parts[:-1])
        initials=' '.join(part[0]+'.' for part in given.split())
        formatted.append(surname.strip()+(', '+initials if initials else ''))
    return ', '.join(formatted)+(', et al.' if len(authors)>4 else '')


def scholarly_anchor(label, href, name=''):
    spoken=f'{label}: {name}' if name else label
    return f'<a href="{escape(href,quote=True)}" target="_blank" rel="noopener noreferrer" aria-label="{escape(spoken,quote=True)} (opens in new tab)">{escape(label)}</a>'

def image_size(path):
    """Pixel size from the file header, so the page reserves space before a figure loads."""
    data=path.read_bytes()
    if data[:8]==b'\x89PNG\r\n\x1a\n': return int.from_bytes(data[16:20],'big'),int.from_bytes(data[20:24],'big')
    if data[:4]==b'RIFF' and data[8:12]==b'WEBP':
        kind=data[12:16]
        if kind==b'VP8X': return int.from_bytes(data[24:27],'little')+1,int.from_bytes(data[27:30],'little')+1
        if kind==b'VP8L':
            bits=int.from_bytes(data[21:25],'little'); return (bits&0x3fff)+1,(bits>>14&0x3fff)+1
        if kind==b'VP8 ': return int.from_bytes(data[26:28],'little')&0x3fff,int.from_bytes(data[28:30],'little')&0x3fff
    if data[:2]==b'\xff\xd8':
        at=2
        while at+9<len(data) and data[at]==0xff:
            if data[at+1] in (0xc0,0xc1,0xc2): return int.from_bytes(data[at+7:at+9],'big'),int.from_bytes(data[at+5:at+7],'big')
            at+=2+int.from_bytes(data[at+2:at+4],'big')
    return None  # SVG files carry their own proportions.

def media_popup(kind, title, link, content, credit=''):
    """A button-like link and the content its popup shows. The browser requests nothing inside a template.
    Without scripting the link opens the file or YouTube page, and a noscript credit stays with the card."""
    e=lambda v:escape(str(v),quote=True)
    label,href,name=link
    anchor=f'<a href="{e(href)}" data-media-open="{kind}" aria-label="{e(label)}: {e(name)}">{e(label)}</a>'
    return anchor,f'<template data-media="{kind}" data-title="{e(title)}">{content}</template>'+(f'<noscript><p class="postcard-credit">{credit}</p></noscript>' if credit else '')

def postcard_figure(figures, name, root=''):
    """Approved figures only, main figure first. The caption, credit, license and source travel with each image.
    One popup holds them all; with several, the reader steps through them."""
    e=lambda v:escape(str(v),quote=True)
    several=len(figures)>1; content=[]; credits=[]
    for number,figure in enumerate(figures,1):
        validate_figure(figure)
        src=e(root+figure['path'])
        label=figure['license'].replace('-',' ') if figure['license'].startswith('CC-') else figure['license']
        license=scholarly_anchor(label,figure['license_url']) if figure['license_url'] else e(label)
        size=image_size(ROOT/figure['path']); reserve=f' width="{size[0]}" height="{size[1]}"' if size else ''
        credit=f'Credit: {e(figure["credit"])} · {license} · Changes: {e(figure["modifications"])}'
        source=f'Source: {scholarly_anchor(figure["source_figure"],figure["source_url"])}'
        content.append(f'<img src="{src}" alt="{e(figure["alt"])}"{reserve} decoding="async"><div>{e(figure["caption"])} <span>{credit}</span><span>{source}</span></div>')
        opening=scholarly_anchor(f'Figure {number}',root+figure['path']) if several else 'Figure'
        credits.append(f'{opening}. {credit} · {source}')
    return media_popup('figure',('Figures: ' if several else 'Figure: ')+name,('Figures' if several else 'Main figure',root+figures[0]['path'],name),
        ''.join(content),'<br>'.join(credits))

def youtube_player(video_id, title, start=None, vertical=False):
    """The standard address lets YouTube recognize a signed-in Premium member."""
    e=lambda v:escape(str(v),quote=True)
    player=f'https://www.youtube.com/embed/{video_id}?rel=0'+(f'&start={start}' if start else '')
    # YouTube rejects players that send no referrer (error 153). Send the site origin only.
    return f'<iframe class="media-player{" media-player-vertical" if vertical else ""}" src="{e(player)}" title="YouTube video: {e(title)}" allow="encrypted-media; fullscreen; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>'

def postcard_video(video, name, root=''):
    """The YouTube player loads when the reader opens the popup, and waits there for play."""
    validate_video(video)
    e=lambda v:escape(str(v),quote=True)
    title=f'{VIDEO_KINDS[video["kind"]]}: {video["title"]}'; start=video['start']
    watch='https://www.youtube.com/watch?v='+video['youtube_id']+(f'&t={start}s' if start else '')
    captions=f' · {label}' if (label:=VIDEO_CAPTIONS[video['captions']]) else ''  # Say nothing until a person has checked.
    return media_popup('video',title,('YouTube',watch,name),
        youtube_player(video['youtube_id'],video['title'],start,video.get('vertical',False))+
        f'<p>{e(video["description"])}</p><p class="media-credit">{e(video["creator"])} · {VIDEO_SOURCES[video["source"]]}{captions}</p>'
        f'<p>If the player does not appear, {scholarly_anchor("watch on YouTube",watch)}.</p>')

def postcard_simulation(simulation, name, root=''):
    """A local, silent simulation with the browser's own controls."""
    validate_simulation(simulation)
    e=lambda v:escape(str(v),quote=True)
    title='Simulation: '+simulation['title']; path=root+simulation['path']
    size=image_size(ROOT/simulation['poster']); reserve=f' width="{size[0]}" height="{size[1]}"' if size else ''
    credit=f'Credit: {e(simulation["credit"])} · No sound · Changes: {e(simulation["modifications"])}'
    return media_popup('video',title,('Simulation',path,name),
        f'<video class="media-player" controls playsinline preload="metadata" poster="{e(root+simulation["poster"])}"{reserve} aria-label="{e(title)}" src="{e(path)}"></video>'
        f'<p>{e(simulation["description"])}</p><p class="media-credit">{credit}</p>'
        f'<p>If the player does not appear, {scholarly_anchor("open the video file",path)}.</p>',
        f'Simulation. {credit}')

def postcard_citation(record, details, name):
    """Both entries are ready to copy. Without scripting the link opens the paper's SciX record."""
    e=lambda v:escape(str(v),quote=True)
    blocks=''.join(f'<section><h3>{label}</h3><button type="button" data-copy="{label}">Copy {label}</button>'
                   f'<pre tabindex="0" role="region" aria-label="{label}"><code>{e(details[kind])}</code></pre></section>'
                   for label,kind in (("BibTeX","bibtex"),("AASTeX","aastex")))
    return media_popup('citation','Export citation',('Cite',scix_url(details['bibcode']),name),
        f'<p>{e(record["title"])}</p>{blocks}<p class="copy-status" role="status"></p>')

def study_href(data, record, root=''):
    """One shareable address per study: its first leaf theme page and publication ID."""
    leaves={r['id'] for r in data['research'] if 'children' not in r}
    theme=next((t for t in record['themes'] if t in leaves),None)
    return f'{root}research/{theme}/#paper-{record["id"]}' if theme else None

def postcard(record, root='', compact=False, *, variant=None, heading=3, anchor=True, study=None):
    """Render a validated publication. Every variant ends with the same action bar; its popups wait in templates.
    study is the address of the full study, for cards that do not show it; scripting opens it in place.

    A record with a reviewed story uses the in-depth layout in its full variant.
    Other full records keep the three guiding questions.
    """
    e=lambda v:escape(str(v),quote=True)
    variant=variant or ('condensed' if compact else 'full')
    check(variant in ('condensed','contextual','full') and heading in (3,4,5) and not (study and variant=='full'),'Invalid postcard presentation')
    r=record; s=r['summary']; f=r['figure']; ident_attr=f' id="paper-{e(r["id"])}"' if anchor else ''
    story=r.get('story') if variant=='full' else None
    meta=f'<p class="postcard-meta">{e(r["year"])} · {e(r["type"])}</p>'
    authors=f'<p class="postcard-authors">{e(postcard_authors(r["authors"]))}</p>'
    name=story['headline'] if story else r['title']
    if story:
        parts=[f'<article class="scientific-postcard" data-postcard-variant="full" data-postcard-story{ident_attr}><h{heading} class="postcard-headline">{e(story["headline"])}</h{heading}><p class="postcard-title">{e(r["title"])}</p>{meta}{authors}'
               f'<div class="postcard-story"><p class="postcard-overview">{e(story["overview"])}</p><div class="postcard-result"><h{heading+1}>Main finding</h{heading+1}><p>{e(story["finding"])}</p></div></div>']
    else:
        parts=[f'<article class="scientific-postcard" data-postcard-variant="{variant}"{ident_attr}>{meta}<h{heading} class="postcard-title">{e(r["title"])}</h{heading}>{authors}']
        if variant=='full':
            for key,label in [('about','What is this about?'),('importance','Why is it important in astronomy?'),('relevance','Why do I care?')]: parts.append(f'<div class="postcard-question"><h{heading+1}>{label}</h{heading+1}><p>{e(s[key])}</p></div>')
        parts.append(f'<div class="postcard-question postcard-result"><h{heading+1}>Main finding</h{heading+1}><p>{e(r["result"])}</p></div>')
    bar=[]; popups=[]; links=scholarly_links(r); details=citation_details(r)
    def popup(pair): bar.append(pair[0]); popups.append(pair[1])
    def link(label,href):
        if href: bar.append(scholarly_anchor(label,href,name))
    if study: bar.append(f'<a href="{e(study)}" data-paper-detail="{e(r["id"])}" aria-label="View: {e(name)}">View</a>')
    link('arXiv','https://arxiv.org/abs/'+details['arxiv'] if details['arxiv'] else None)
    link('Journal',links.get('publication'))
    if f is not None: popup(postcard_figure([f,*r.get('gallery',[])],name,root))
    if 'video' in r: popup(postcard_video(r['video'],name,root))
    if 'simulation' in r: popup(postcard_simulation(r['simulation'],name,root))
    for key,label in [('video','Video'),('scix','SciX'),('software','GitHub'),('audio','Audio overview')]: link(label,links.get(key))
    if details['bibcode']: popup(postcard_citation(r,details,name))
    parts.extend(popups)
    if bar: parts.append('<div class="postcard-links postcard-actions" role="group" aria-label="Paper, media and citation">'+''.join(bar)+'</div>')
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
            papers.append(postcard(pubs[h['target']],root,compact=True,study=study_href(data,pubs[h['target']],root)))
        else:
            key=resources[h['target']]['project'] if h['kind']=='resources' else h['target']
            p=catalog[key]; label={'education':'Teaching','games':'Games','research':'Research'}[p['category']]
            other.append(f'<article class="activity-resource"><p class="postcard-meta">{label} · Featured resource</p><h3>{e(p["title"])}</h3><p>{e(p["description"])}</p><div class="postcard-links"><a href="{e(p["homepage"] or p["repo"])}">Explore {e(p["title"])}</a></div></article>')
    if not papers and not other: return ''
    # A section heading is followed directly by article headings (h3).
    return '<section id="recent-activity" class="wrap section"><h2>Recent activity</h2><p class="lead">Selected research and educational projects.</p><div class="activity-grid">'+''.join(papers+other)+'</div></section>'


RESOURCE_ROLES = {"primary":"Course materials", "related":"Related resource", "companion":"Companion reference", "computation":"Computational resource", "game":"Educational game"}

def fold(heading, note, content):
    """A section under its own title. It starts closed on phones, where the note says what is inside, and open elsewhere or without scripting."""
    return (f'<details class="fold" open><summary>{heading}<span class="fold-note">{escape(note)}</span></summary>{content}</details>'
            "<script>if(matchMedia('(max-width:600px)').matches)document.currentScript.previousElementSibling.open=false</script>")

def textbook_link(course, resources, catalog):
    """The book of a course, straight from its tile. Related and companion resources stay in the details."""
    book=next((r for r in course['resources'] if course.get('resource_roles',{}).get(r)=='primary'),None)
    if book is None: return ''
    p=catalog[resources[book]['project']]
    return (f'<p class="course-book"><a href="{escape(p["homepage"] or p["repo"],quote=True)}" target="_blank" rel="noopener noreferrer" '
            f'aria-label="Open textbook: {escape(p["title"],quote=True)} (opens in new tab)">Open textbook ↗</a></p>')

def teaching_portfolio(data, projects):
    """Render institutional course records; resource destinations remain canonical."""
    resources={r['id']:r for r in data['resources']}
    catalog={p['id']:p for p in projects}
    parts=[]
    for number,institution in enumerate(dict.fromkeys(c['institution'] for c in data['courses'])):
        courses=[c for c in data['courses'] if c['institution']==institution]
        section_id=institution_id(courses[0])
        page=parts; parts=[]; years=''
        if institution=='East Texas A&M University':
            parts.append('<p class="lead">Assistant Professor · August 2024–present. Courses taught and planned; this is not a current-semester schedule.</p>')
        elif institution=='Valdosta State University':
            years='2021–2024'; parts.append('<p class="lead">Assistant Professor · August 2021–May 2024. Previously taught courses.</p>')
        elif institution=='University of Nebraska at Kearney':
            years='2015–2016'; parts.append('<p class="lead">Visiting Assistant Professor · August 2015–May 2016. Previously taught courses.</p>')
        if institution=='University of Nebraska at Kearney': parts.append('<div class="unk-layout">')
        parts.append('<div class="course-grid">')
        for c in courses:
            heading = (c["code"] + " · " if c.get("code") else "") + c["title"]
            parts.append(f'<article class="course-card" id="{escape(c["id"])}"><h3><button type="button" class="course-detail" data-course-detail="{escape(c["id"])}" aria-haspopup="dialog">{escape(heading)} <span aria-hidden="true">›</span></button></h3>')
            if c.get('status')=='planned': parts.append('<p class="course-status">Offered Spring 2027</p>')
            parts.append(f'<p class="course-summary">{escape(c.get("summary",c.get("description",heading)))}</p>'+textbook_link(c,resources,catalog)+'</article>')
            parts.append(f'<template id="course-detail-{escape(c["id"])}"><p class="eyebrow dark">{escape(institution)}</p><h2 data-course-title>{escape(heading)}</h2>')
            if c.get('status')=='planned': parts.append('<p>Offered Spring 2027</p>')
            for key in ('description','methods'):
                if c.get(key): parts.append(f'<h3>{"Course description" if key=="description" else "Instructional approach"}</h3><p>{escape(c[key])}</p>')
            if c['resources']: parts.append('<div class="course-resources">')
            for ref in c['resources']:
                p=catalog[resources[ref]['project']]
                role=RESOURCE_ROLES[c.get("resource_roles",{}).get(ref,"related")]
                parts.append(f'<a class="course-resource" href="{escape(p["homepage"] or p["repo"],quote=True)}" target="_blank" rel="noopener noreferrer"><span><span class="resource-role">{escape(role)}</span>{escape(p["title"])} ↗</span><span class="sr-only"> (opens in new tab)</span></a>')
            if c['resources']: parts.append('</div>')
            parts.append('</template>')
        parts.append('</div>')
        if institution=='University of Nebraska at Kearney':
            from scripts.media import render_unk
            parts.append(render_unk(ROOT))
            parts.append('</div>')
        heading=f'<h2 id="{escape(section_id)}">{escape(institution)}</h2>'; body=''.join(parts); parts=page
        parts.append(f'<section class="teaching-institution{" band" if number%2==0 else ""}" aria-labelledby="{escape(section_id)}">'
                     +(fold(heading,f'{years} · {len(courses)} courses',body) if years else heading+body)+'</section>')
    return ''.join(parts)


def page_contents(label, links, main, scripted=()):
    """"On this page", as on Research, beside the content. Links to targets that need scripting stay hidden without it."""
    # On phones the menu button names the section in view. A bare year or "Search papers" would not read as a place there.
    place=lambda target: f' data-place="Papers from {target[5:]}"' if target.startswith('year-') else ' data-place="Paper search"' if target=='paper-search' else ''
    items=''.join(f'<a href="#{escape(target)}"{place(target)}{" hidden" if target in scripted else ""}>{escape(title)}</a>' for target,title in links)
    return ('<aside class="research-contents page-contents" aria-label="On this page"><strong>On this page</strong>'
            '<button type="button" id="contents-toggle" hidden aria-expanded="false" aria-controls="page-links"><span aria-hidden="true">☰</span> <span class="contents-label">On this page</span> <span class="contents-place"></span></button>'
            f'<nav id="page-links" aria-label="{escape(label)}">{items}</nav>'
            "<script>if(matchMedia('(max-width:900px)').matches){document.querySelector('.research-contents').classList.add('enhanced');document.getElementById('contents-toggle').hidden=false;document.getElementById('page-links').hidden=true}</script></aside>"
            f'<div class="contents-main">{main}</div>')

def institution_id(course): return 'institution-'+course['id']

def research_theme_cards(data):
    """Render canonical leaf themes; umbrella IDs remain valid publication references."""
    return "".join(f'<article id="theme-{escape(r["id"])}"><h3><a href="{escape(r["id"])}/">{escape(r["title"])}</a></h3><p>{escape(r["overview"])}</p></article>' for r in data["research"] if "children" not in r)


def featured_research(data, root='../', selection=None):
    """Independent editorial selection; full inline cards use canonical records."""
    if selection is None:
        selection=json.loads((ROOT/'data/research-featured.json').read_text())
    records={p['id']:p for p in data['publications']}
    leaves={r['id'] for r in data['research'] if 'children' not in r}
    check(isinstance(selection,list) and len(selection)==3 and all(isinstance(i,str) for i in selection) and len(set(selection))==3,'Expected three distinct featured studies')
    check(all(i in records and leaves.intersection(records[i]['themes']) for i in selection),'Featured study must reference a canonical themed publication')
    check(all('story' in records[i] for i in selection),'Featured study requires a reviewed story')
    cards=''.join(postcard(records[i],root) for i in selection)
    return '<section id="featured-research" class="band" aria-labelledby="featured-research-title"><h2 id="featured-research-title">Featured research</h2><p>Selected studies on planetary systems and their evolution.</p><div class="featured-research-studies">'+cards+'</div></section>'


def research_navigation(data, current=None):
    """Themes, then the other parts of Research. current is a theme ID or a record page name."""
    prefix='../' if current else ''
    items=[]
    for r in data['research']:
        if 'children' in r: continue
        active=' aria-current="page"' if r['id']==current else ''
        items.append(f'<div id="theme-{escape(r["id"])}"><h3><a href="{prefix}{escape(r["id"])}/"{active}>{escape(r["title"])}</a></h3><p class="sr-only">{escape(r["overview"])}</p></div>')
    return '<aside id="research-themes" class="research-sidebar"><details open><summary>Research themes</summary><nav aria-label="Research themes"><a href="'+('../' if current else './')+'"'+('' if current else ' aria-current="page"')+'>Research overview</a>'+''.join(items)+'</nav><nav class="research-section-nav" aria-label="Research sections">'+''.join(f'<a href="{prefix}{name}/"'+(' aria-current="page"' if name==current else '')+f'>{title}</a>' for name,title in RECORD_LINKS)+'<a href="'+('../' if current else '')+'#research-constellation">Heart of the Lion</a><a href="'+('../' if current else '')+'#research-resources">Software and resources</a></nav></details>'+COLLAPSE_THEMES+'</aside>'


# Runs while the page is read, so that the text below does not jump on phones when site.js arrives.
COLLAPSE_THEMES = "<script>if(matchMedia('(max-width:900px)').matches)document.querySelector('#research-themes details').open=false</script>"
RECORD_LINKS = (('students','Students'),('talks','Talks'),('grants','Grants'))
STUDY_FILTER_MIN = 6  # A short list is quicker to read than to search.

def browse_studies(papers, root='../../'):
    """Study index and complete postcards. Filters appear only when scripting can apply them."""
    e=lambda v:escape(str(v),quote=True)
    items=''.join(f'<li><a href="#paper-{e(p["id"])}">{e(p["story"]["headline"] if "story" in p else p["title"])}</a> <span>{e(p["year"])}</span></li>' for p in papers)
    index=f'<nav class="study-index" aria-label="Studies on this page"><ul>{items}</ul></nav>' if len(papers)>1 else ''
    controls=''
    if len(papers)>=STUDY_FILTER_MIN:
        videos=sum('video' in p or 'simulation' in p for p in papers)
        video='<label class="study-video"><input type="checkbox" id="study-video"> Has video</label>' if 0<videos<len(papers) else ''
        controls=f'<div class="study-filter" role="search" aria-label="Studies on this page" hidden><label for="study-search">Search titles and authors</label><input type="search" id="study-search">{video}<p id="study-count" role="status"></p></div>'
    cards=''.join(postcard(p,root) for p in papers)
    return f'<h2 id="studies">Browse studies</h2>{controls}{index}<div class="theme-postcards">{cards}</div>'

def related_themes(data, theme_id):
    """Leaf themes that share a study, project or guide with this one; nothing is inferred."""
    leaves=[r for r in data['research'] if 'children' not in r]
    def shared(r): return {('paper',p['id']) for p in data['publications'] if r['id'] in p['themes']}|{(k,i) for k in ('projects','references') for i in r.get(k,[])}
    own=shared(next(r for r in leaves if r['id']==theme_id))
    return [r for r in leaves if r['id']!=theme_id and shared(r)&own]

def research_theme_page(data, projects, theme_id):
    """Render a leaf route from canonical records; no inferred umbrella inheritance."""
    r=next(x for x in data['research'] if x['id']==theme_id and 'children' not in x)
    e=lambda v:escape(str(v),quote=True)
    catalog={p['id']:p for p in projects}
    parts=['<section class="wrap section research-theme-page research-layout">'+research_navigation(data,theme_id)+'<div class="research-main"><p><a href="../">← Research overview</a></p>',f'<h1>{e(r["title"])}</h1><p class="lead">{e(r["overview"])}</p>'+(f'<p class="topic-keywords"><b>Keywords:</b> {e(", ".join(r["keywords"]))}</p>' if r.get('keywords') else '')]
    if theme_id == 'circumbinary-planets':
        parts[1] = '<div class="research-intro"><div>'+parts[1]+'</div><figure><img src="../../assets/images/research-portrait.webp" width="480" height="480" alt="Creative portrait of Billy Quarles looking toward two setting suns" decoding="async"></figure></div>'
    papers=[p for p in data['publications'] if theme_id in p['themes']]
    parts.append(browse_studies(papers) if papers else '<p>For more work on this topic, browse my publications.</p>')
    for key,title in [('projects','Software and projects'),('references','Research guides and methods')]:
        if not r.get(key): continue
        parts.append(f'<h2>{title}</h2><div class="research-resource-grid">')
        for ref in r[key]:
            p=catalog[ref]; parts.append(f'<article><h3><a href="{e(p["homepage"] or p["repo"])}">{e(p["title"])}</a></h3><p>{e(p["description"])}</p></article>')
        parts.append('</div>')
    related=related_themes(data,theme_id)
    if related:
        parts.append('<h2>Related themes</h2><ul class="related-themes">'+''.join(f'<li><a href="../{e(t["id"])}/">{e(t["title"])}</a></li>' for t in related)+'</ul>')
    parts.append('<p><a href="../../publications/">View publications</a></p></div></section>')
    return ''.join(parts)
