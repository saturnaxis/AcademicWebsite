"""Dependency-free source/HTML design preflight. Not a computed-style or browser test."""
import json
import os
import re
from pathlib import Path
from html.parser import HTMLParser
from design_contract import (POSTCARD_ACTIONS, GRID_SELECTOR, TARGET_SELECTORS, MIN_TARGET_PX,
    RESEARCH_BODY_PX, RESEARCH_GRID, RESEARCH_SECTIONS, RESEARCH_THEME_COUNT, FEATURED_COUNT, SHARED_TARGETS,
    CONTENTS_BREAKPOINT, CONTENTS_WIDTH, WIZARD_WIDTH, WIZARD_MOBILE_WIDTH, WIZARD_BREAKPOINT,
    POSTCARD_COLUMNS_MIN, FIGURE_MIN_PX, FIGURE_WIDE_MIN_PX, VIDEO_MIN_PX, THEME_SECTIONS, STUDY_FILTER_MIN)

ROOT = Path(__file__).resolve().parents[1]

# Preserve quoted strings while removing comments and recognizing block delimiters.
TOKEN = re.compile(r'''/\*.*?\*/|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[{}]|[^{}"'/]+|/''', re.S)

def rules(css):
    stack, buf = [], []
    for match in TOKEN.finditer(css):
        token = match.group()
        if token.startswith('/*'):
            continue
        if token == '{':
            stack.append(''.join(buf).strip()); buf = []
        elif token == '}':
            if not stack:
                raise ValueError('unbalanced CSS')
            selector = stack.pop()
            if not selector.startswith('@'):
                declarations = {}
                for part in ''.join(buf).split(';'):
                    if ':' in part:
                        key, value = part.split(':', 1)
                        declarations.setdefault(key.strip(), []).append(value.strip())
                yield tuple(stack), selector, declarations
            buf = []
        else:
            buf.append(token)
    if stack:
        raise ValueError('unbalanced CSS')

def compact(value):
    return re.sub(r'\s+', '', value)

def check_css(css):
    errors = []
    parsed = list(rules(css))
    def declarations(selector, prop):
        return [(context, value) for context, selectors, props in parsed
                if selector in [s.strip() for s in selectors.split(',')]
                for value in props.get(prop, [])]
    def exact(selector, prop, expected):
        found = declarations(selector, prop)
        if not found or not any(not ctx for ctx, _ in found) or any(compact(v) != compact(expected) for _, v in found):
            errors.append(f'{selector}: {prop} must be {expected}; found {found}')
    exact('.research-layout', 'font-size', f'{RESEARCH_BODY_PX/16:g}rem')
    exact('.research-layout .lead', 'font-size', f'{RESEARCH_BODY_PX/16:g}rem')
    exact('.research-layout .project-card .summary', 'font-size', f'{RESEARCH_BODY_PX/16:g}rem')
    exact('.catalog-group:not(.games-catalog) .project-card', 'flex-direction', 'row')
    for selector in (*TARGET_SELECTORS, *SHARED_TARGETS):
        found = declarations(selector, 'min-height')
        if not found or not any(not ctx for ctx, _ in found) or any(not re.fullmatch(r'\d+(?:\.\d+)?px', v) or float(v[:-2]) < MIN_TARGET_PX for _, v in found):
            errors.append(f'{selector}: min-height must be at least {MIN_TARGET_PX}px; found {found}')
    for selector in ('.header #theme-toggle', '.header .nav-contact', '.postcard-links a', '.study-index a', '.related-themes a', '.research-contents a', '.research-contents button', *SHARED_TARGETS):
        exact(selector, 'min-width', f'{MIN_TARGET_PX}px')
    expected = {(f'@media(max-width:{width}px)',) if width else ():
                f'repeat({cols},minmax(0,1fr))' if cols > 1 else 'minmax(0,1fr)' for width, cols in RESEARCH_GRID}
    found = declarations(GRID_SELECTOR, 'grid-template-columns')
    if {tuple(compact(c) for c in ctx) for ctx, _ in found} != set(expected) or any(expected.get(tuple(compact(c) for c in ctx)) != compact(v) for ctx,v in found):
        errors.append(f'{GRID_SELECTOR}: grid/breakpoint contract mismatch: {found}')
    for selector in ('.research-layout', '.research-landing.research-layout'):
        if declarations(selector, 'width') or declarations(selector, 'max-width'):
            errors.append(f'{selector}: must inherit shared wrap width')
    def responsive(selector, prop, expected):
        actual = [(tuple(compact(c) for c in ctx), compact(v)) for ctx,v in declarations(selector, prop)]
        if actual != expected:
            errors.append(f'{selector}: {prop} expected {expected}, found {actual}')
    mobile = (f'@media(max-width:{CONTENTS_BREAKPOINT}px)',)
    phone = (f'@media(max-width:{WIZARD_BREAKPOINT}px)',)
    responsive('.research-landing.research-layout', 'grid-template-columns',
               [((), f'minmax(0,1fr){CONTENTS_WIDTH}px')])
    responsive('.research-landing.research-layout','display',[(mobile,'block')])
    responsive('.research-landing > .research-main', 'grid-area', [((), '1/1')])
    responsive('.research-contents', 'grid-area', [((), '1/2')])
    exact('.research-layout','display','grid')
    exact('.research-contents','top','16px')
    exact('.research-contents','align-self','start')
    responsive('.research-contents', 'position', [((), 'sticky'), (mobile, 'static')])
    responsive('.research-contents.enhanced', 'position', [(mobile, 'sticky')])
    responsive('.research-contents.enhanced', 'top', [(mobile, '0')])
    responsive('.research-intro', 'grid-template-columns',
               [((), f'minmax(0,1fr)minmax(0,{WIZARD_WIDTH}px)'), (phone, '1fr')])
    responsive('.research-intro figure','max-width',[(phone,f'{WIZARD_MOBILE_WIDTH}px')])
    exact('.research-intro','display','grid')
    responsive('.research-intro figure','margin-inline',[(phone,'auto')])
    exact('.research-intro', 'align-items', 'center')
    exact('.research-intro img', 'width', '100%')
    exact('.research-intro img', 'height', 'auto')
    exact('.research-overview > .research-intro figure', 'width', '100%')
    for _, selector, props in parsed:
        for part in selector.split(','):
            part = part.strip()
            if '.research-intro' not in part: continue
            if part.endswith('.research-intro') and part != '.research-intro' and {'grid-template-columns','align-items'} & props.keys():
                errors.append('Conflicting introduction grid: '+part)
            if part.endswith((' img',' figure')) and part not in ('.research-intro img', '.research-intro figure', '.research-overview > .research-intro figure') and {'height','width','max-width'} & props.keys():
                errors.append('Conflicting portrait sizing: '+part)
    for selector in ('.research-intro img','.research-intro figure','.research-overview > .research-intro figure'):
        if declarations(selector, 'max-height') or declarations(selector, 'inline-size'):
            errors.append('Unexpected portrait size override: '+selector)
    if declarations('.research-intro img','max-width') or declarations('.research-overview > .research-intro figure','max-width'):
        errors.append('Use shared mobile portrait limit')
    exact('.research-landing #research-themes h3 a','color','var(--heading-minor)')
    exact('.research-landing #research-themes h3 a', 'font-size', 'inherit')
    exact('.research-landing #research-themes h3', 'font-size', '1.2rem')
    exact('.featured-research-studies' , 'grid-template-columns', 'minmax(0,1fr)')
    exact('.theme-postcards', 'grid-template-columns', 'minmax(0,1fr)')
    wide = (f'@containerpostcard(min-width:{POSTCARD_COLUMNS_MIN}px)',)
    responsive('.postcard-story', 'grid-template-columns',
               [((), 'minmax(0,1fr)'), (wide, 'minmax(0,3fr)minmax(0,2fr)')])
    responsive('#figure-image', 'min-width', [((), f'{FIGURE_MIN_PX}px'), (('@media(min-width:850px)',), f'{FIGURE_WIDE_MIN_PX}px')])
    exact('.media-player', 'min-height', f'{VIDEO_MIN_PX}px')
    exact('.scientific-postcard[data-postcard-story]', 'container', 'postcard/inline-size')
    for selector in ('.scientific-postcard .postcard-overview', '.postcard-story .postcard-result p'):
        exact(selector, 'font-size', f'{RESEARCH_BODY_PX/16:g}rem')
    return errors

VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
class Markup(HTMLParser):
    def __init__(self, html):
        super().__init__(); self.stack=[]; self.nodes=[]; self.feed(html)
    def handle_starttag(self, tag, attrs):
        node=(tag, dict(attrs), tuple(self.stack)); self.nodes.append(node)
        if tag not in VOID: self.stack.append(node)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag,attrs)
        if tag not in VOID: self.handle_endtag(tag)
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1,-1,-1):
            if self.stack[i][0]==tag:
                del self.stack[i:]; break

def check_html(html, theme_ids, featured_ids):
    errors=[]; nodes=Markup(html).nodes
    def within(node, ident): return any(a.get('id')==ident for _,a,_ in node[2])
    def live(node): return not any(t in ('template','dialog') or 'hidden' in a for t,a,_ in (*node[2],node))
    def classes(node, name): return name in node[1].get('class','').split()
    def require(ok, message):
        if not ok: errors.append(message)
    landing=[n for n in nodes if classes(n,'research-landing')]
    require(len(landing)==1 and classes(landing[0],'wrap') and classes(landing[0],'research-layout'), 'Research landing must use shared wrap')
    require(not any(classes(n,'research-sidebar') and live(n) for n in nodes), 'Do not duplicate the theme directory on the landing page')
    rails=[n for n in nodes if classes(n,'research-contents')]
    mains=[n for n in nodes if classes(n,'research-main')]
    require(len(rails)==len(mains)==1 and nodes.index(rails[0])<nodes.index(mains[0]) and all(live(n) and n[2][-1:]==tuple(landing) for n in rails+mains),
            'Section navigation and main content must share the landing grid')
    navs=[n for n in nodes if n[0]=='nav' and n[1].get('aria-label')=='Research sections']
    require(len(navs)==1 and navs[0][1].get('id')=='research-links' and live(navs[0])
            and any(classes(parent,'research-contents') for parent in navs[0][2]),
            'Provide one section index visible without JavaScript')
    toggles=[n for n in nodes if n[0]=='button' and n[1].get('id')=='contents-toggle']
    require(len(toggles)==1 and toggles[0][1].get('type')=='button' and toggles[0][1].get('aria-controls')=='research-links'
            and toggles[0][1].get('aria-expanded')=='false' and 'hidden' in toggles[0][1]
            and any(classes(parent,'research-contents') for parent in toggles[0][2]), 'Invalid contents disclosure')
    require([n[1].get('href') for n in nodes if n[0]=='a' and within(n,'research-links') and live(n)]
            == ['#'+i for i in RESEARCH_SECTIONS], 'Section index must link to each section in order')
    for ident in RESEARCH_SECTIONS:
        require(any(n[0]=='section' and n[1].get('id')==ident and n[1].get('aria-labelledby')==h[1].get('id')
                    for h in nodes if h[0]=='h2' and h[1].get('id') and within(h,ident) and live(h)
                    for n in h[2]), 'Missing named jump section: '+ident)
    portraits=[n for n in nodes if n[0]=='img' and n[1].get('src','').endswith('/wizard-portrait.webp')]
    require(len(portraits)==1 and live(portraits[0]) and portraits[0][1].get('alt')
            and any(classes(parent,'research-intro') for parent in portraits[0][2]), 'Missing wizard portrait or alternative text')
    sections=[n[1].get('id') for n in nodes if n[1].get('id') in RESEARCH_SECTIONS and live(n)]
    require(tuple(sections)==RESEARCH_SECTIONS, f'Research section order/count: {sections}')
    require(len(theme_ids)==RESEARCH_THEME_COUNT and len(set(theme_ids))==RESEARCH_THEME_COUNT,'Canonical theme count')
    tiles=[n for n in nodes if n[0]=='article' and within(n,'research-themes') and live(n)]
    require({n[1].get('id') for n in tiles}=={'theme-'+i for i in theme_ids} and len(tiles)==RESEARCH_THEME_COUNT,'Six canonical theme tiles required')
    for ident in theme_ids:
        links=[n for n in nodes if n[0]=='a' and within(n,'theme-'+ident) and live(n)]
        require(any(n[1].get('href')==ident+'/' for n in links),f'Missing direct theme link: {ident}')
    cards=[n for n in nodes if n[0]=='article' and within(n,'featured-research') and live(n)]
    require(len(featured_ids)==FEATURED_COUNT and len(set(featured_ids))==FEATURED_COUNT,'Canonical featured count')
    require([n[1].get('id') for n in cards]==['paper-'+i for i in featured_ids] and all(n[1].get('data-postcard-variant')=='full' for n in cards),'Featured full postcard anchors/order')
    for ident in featured_ids:
        children=[n for n in nodes if within(n,'paper-'+ident) and live(n)]
        order=[]
        for name in ('postcard-headline','postcard-title','postcard-overview','postcard-result','postcard-links'):
            found=[i for i,n in enumerate(children) if classes(n,name)]
            require(len(found)==1,f'{ident}: expected one inline {name}')
            order.extend(found[:1])
        require(order==sorted(order),f'{ident}: postcard reading order')
        require(any(classes(n,'postcard-headline') and n[0]=='h3' for n in children),f'{ident}: headline must be the card heading')
        require(not any('data-paper-detail' in n[1] for n in children),f'{ident}: dialog-first control')
    require(any(n[0]=='button' and 'data-contact' in n[1] and within(n,'research-opportunities') and live(n) for n in nodes),'Missing research contact action')
    for n in nodes:
        if live(n) and n[0]=='iframe' or n[0]!='iframe' and n[1].get('src','').startswith(('http:','https:','//')): errors.append(f'Third-party content before a reader request: {n[0]}')
    return errors

def check_postcard_media(html):
    """Cards stay compact: one ordered action bar; figures, videos and citations wait in templates, and nothing autoplays."""
    from scripts.citation import citation_details, saved_entry
    papers={p['links'].get('publication'):p for p in json.loads((ROOT/'data/publications.json').read_text())}
    listed=json.loads((ROOT/'data/papers.json').read_text(encoding='utf-8')); papers|={'https://doi.org/'+p['doi']:p for p in listed if 'doi' in p}
    # Only a preprint that no journal has published yet may lack a Journal button.
    preprints={'https://arxiv.org/abs/'+p['arxiv']:p for p in listed if p['kind']=='preprint' and 'published' not in saved_entry(p)}
    errors=[]; nodes=Markup(html).nodes
    for card in (n for n in nodes if n[0]=='article' and 'scientific-postcard' in n[1].get('class','').split()):
        inside=[n for n in nodes if any(p is card for p in n[2])]
        def stored(n): return any(p[0]=='template' and 'data-media' in p[1] for p in n[2])
        name=card[1].get('id') or card[1].get('data-postcard-variant')
        if any(n[0] in ('img','figure','iframe','video') and not stored(n) for n in inside): errors.append(f'{name}: media must open in a popup')
        buttons=[n[1]['data-media-open'] for n in inside if n[0]=='a' and n[1].get('href') and 'data-media-open' in n[1]]
        templates=[n[1]['data-media'] for n in inside if n[0]=='template' and 'data-media' in n[1]]
        if buttons!=templates or len(set(buttons))!=len(buttons) or not set(buttons)<={'figure','video','citation'}: errors.append(f'{name}: one button and one popup per figure, video or citation')
        bars=[n for n in inside if 'postcard-actions' in n[1].get('class','').split()]
        direct=[n for n in inside if n[2][-1] is card]
        if len(bars)!=1 or direct[-1] is not bars[0] or bars[0][1].get('role')!='group' or not bars[0][1].get('aria-label'): errors.append(f'{name}: one named action bar must close the card'); continue
        links=[n for n in inside if n[0]=='a' and n[2][-1] is bars[0]]
        labels=[re.split(r': | \(opens',n[1].get('aria-label',''))[0] for n in links]
        order=[POSTCARD_ACTIONS.index(label) if label in POSTCARD_ACTIONS else -1 for label in labels]
        if -1 in order or order!=sorted(set(order)): errors.append(f'{name}: action order {labels}')
        # Required for every study unless neither SciX nor the record supplies the value.
        journal=next((n[1].get('href') for n,label in zip(links,labels) if label=='Journal'),None)
        preprint=preprints.get(next((n[1].get('href') for n,label in zip(links,labels) if label=='arXiv'),None))
        known=citation_details(preprint or papers[journal]) if preprint or journal in papers else {'arxiv':True,'bibcode':True}
        required=(set() if preprint else {'Journal'})|({'arXiv'} if known['arxiv'] else set())|({'Cite'} if known['bibcode'] else set())
        if not required<=set(labels): errors.append(f'{name}: missing {sorted(required-set(labels))}')
        if any(n[1].get('target')!='_blank' for n,label in zip(links,labels) if label in ('arXiv','Journal')): errors.append(f'{name}: papers open in a new tab')
        if 'figure' in buttons and not any('postcard-credit' in n[1].get('class','') and any(p[0]=='noscript' for p in n[2]) for n in inside): errors.append(f'{name}: figure credit without scripting')
        for tag,attrs,_ in inside:
            if tag=='iframe' and (not attrs.get('src','').startswith('https://www.youtube.com/embed/') or 'autoplay' in attrs.get('src','')+attrs.get('allow','') or attrs.get('referrerpolicy')!='strict-origin-when-cross-origin' or not attrs.get('title')):
                errors.append(f'{name}: YouTube player privacy or playback')
            if tag=='video' and ('autoplay' in attrs or 'controls' not in attrs or not attrs.get('poster') or not attrs.get('aria-label') or ':' in attrs.get('src',':')):
                errors.append(f'{name}: local player must be labeled, reader-started and have a preview')
    return errors

def check_theme_page(html, study_ids):
    """Theme pages lead with readable studies, each reachable from one index and a stable address."""
    nodes=Markup(html).nodes; errors=[]
    def require(ok, message):
        if not ok: errors.append(message)
    main=html[html.index('<main'):html.index('</main>')]
    headings=re.findall(r'<h2[^>]*>(.*?)</h2>',main)
    require(headings==[h for h in THEME_SECTIONS if h in headings],f'Theme section order: {headings}')
    require(('Browse studies' in headings)==bool(study_ids),'Browse studies must match the available studies')
    cards=[n[1].get('id') for n in nodes if n[0]=='article' and 'theme-postcards' in n[2][-1][1].get('class','')]
    require(cards==['paper-'+i for i in study_ids],'Study anchors/order')
    index=[n[1].get('href') for n in nodes if n[0]=='a' and any('study-index' in p[1].get('class','').split() for p in n[2])]
    require(index==(['#paper-'+i for i in study_ids] if len(study_ids)>1 else []),'Study index must link to each study in order')
    require(('class="study-filter"' in main)==(len(study_ids)>=STUDY_FILTER_MIN),'Study filter threshold')
    return errors

# Specific retired UI strings only. Scientific terminology, source data, and
# provenance disclosures remain legitimate content.
RETIRED_COPY = (
    'optional research exploration', 'research constellation framework',
    'explicitly curated research theme associations', 'explicitly associated papers',
    'unassigned bibliography records', 'current recent-publication selection',
    'during the migration', 'not configured in this prototype', 'prototype: delivery',
    'in this source-only copy', 'latest development information',
    'record of historical textbook adoption',
)

class PublicCopy(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ignored=False
        self.parts=[]
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style'): self.ignored=True
        self.parts.extend(v for k,v in attrs if k in ('title','alt','placeholder','aria-label') and v)
    def handle_endtag(self, tag):
        if tag in ('script','style'): self.ignored=False
    def handle_data(self, data):
        if not self.ignored: self.parts.append(data)

def check_copy(source, *, javascript=False):
    if not javascript:
        parser=PublicCopy()
        parser.feed(source)
        source=' '.join(parser.parts)
    text=' '.join(source.lower().split())
    return ['Retired interface wording: '+phrase for phrase in RETIRED_COPY if phrase in text]

def local_target(page, out, path):
    """The file a local address leads to. The page for missing addresses names everything from the site's root."""
    from scripts.addresses import site_path
    from urllib.parse import unquote
    root=site_path()
    base=out/path.removeprefix(root) if path.startswith(root) else page.parent/path
    return Path(os.path.normpath(unquote(str(base))))

def check_assets(out):
    from scripts.build import version_assets
    from urllib.parse import urlsplit
    import hashlib
    errors=[]
    for path in out.rglob('*.html'):
        for tag, attrs, _ in Markup(path.read_text()).nodes:
            url=attrs.get('href' if tag=='link' else 'src','') if tag in ('link','script') else ''
            parsed=urlsplit(url)
            if parsed.scheme or parsed.netloc or not parsed.path.endswith(('.css','.js')): continue
            asset=local_target(path,out,parsed.path).resolve()
            if not asset.is_relative_to(out.resolve()) or not asset.is_file() or parsed.query!='v='+hashlib.sha256(asset.read_bytes()).hexdigest():
                errors.append(f'{path.relative_to(out)}: invalid asset fingerprint {url}')
    return errors

def image_error(path):
    """Detect a damaged or mislabeled image without a third-party decoder."""
    data=path.read_bytes()
    suffix=path.suffix.lower()
    if suffix=='.svg':
        import xml.etree.ElementTree as ET
        try: root=ET.fromstring(data)
        except ET.ParseError as exc: return f'invalid SVG ({exc})'
        if root.tag!='{http://www.w3.org/2000/svg}svg': return 'missing SVG root or namespace'
        if not root.get('viewBox') and not (root.get('width') and root.get('height')): return 'SVG has no intrinsic size'
        return None
    valid={'.webp': data[:4]==b'RIFF' and data[8:12]==b'WEBP' and len(data)==int.from_bytes(data[4:8],'little')+8,
           '.jpg': data[:3]==b'\xff\xd8\xff' and data.rstrip(b'\0')[-2:]==b'\xff\xd9',
           '.png': data[:8]==b'\x89PNG\r\n\x1a\n' and data[-8:-4]==b'IEND'}
    if suffix not in valid: return 'unsupported image type'
    return None if valid[suffix] else 'incomplete file or contents do not match extension'

def check_images(out):
    """Every local image, fallback, poster and stylesheet image must exist and be intact."""
    from urllib.parse import urlsplit
    errors=[]
    out=out.resolve()
    # Compare names exactly: the hosted server is case-sensitive even if this disk is not.
    names={p.relative_to(out).as_posix() for p in out.rglob('*') if p.is_file()}
    def reference(page, url):
        parsed=urlsplit(url)
        if parsed.scheme or parsed.netloc: return
        target=local_target(page,out,parsed.path)
        if not target.is_relative_to(out) or target.relative_to(out).as_posix() not in names:
            errors.append(f'{page.relative_to(out)}: missing image or media {url!r}')
    for page in sorted(out.rglob('*.html')):
        for tag, attrs, _ in Markup(page.read_text()).nodes:
            for key in ('src','data-fallback','poster'):
                # The project dialog image receives its source when opened.
                if tag in ('img','video','source') and key in attrs and not (tag=='img' and attrs.get('id')=='project-image'):
                    reference(page, attrs[key] or '')
    for sheet in sorted((out/'css').glob('*.css')):
        for url in re.findall(r'url\(\s*["\']?([^"\')]+)', sheet.read_text()):
            if not url.startswith('#'): reference(sheet, url)
    for path in sorted((out/'assets').rglob('*')):
        if path.suffix.lower() in ('.svg','.webp','.jpg','.jpeg','.png','.gif','.avif'):
            problem=image_error(path)
            if problem: errors.append(f'{path.relative_to(out)}: {problem}')
    return errors

def main():
    from scripts.build import load, load_content
    projects,_=load()
    themes=[r['id'] for r in load_content(projects)['research'] if 'children' not in r]
    featured=json.loads((ROOT/'data/research-featured.json').read_text())
    errors=check_css((ROOT/'css/site.css').read_text())+check_html((ROOT/'_site/research/index.html').read_text(),themes,featured)
    out=ROOT/'_site'
    papers=json.loads((ROOT/'data/publications.json').read_text())
    for theme in themes:
        errors.extend(f'research/{theme}: {error}' for error in
                      check_theme_page((out/'research'/theme/'index.html').read_text(),[p['id'] for p in papers if theme in p['themes']]))
    errors += check_assets(out)+check_images(out)
    for path in out.rglob('*.html'): errors.extend(f'{path.relative_to(out)}: {error}' for error in check_postcard_media(path.read_text()))
    for path in [*out.rglob('*.html'), *(out/'js').glob('*.js')]:
        errors.extend(f'{path.relative_to(out)}: {error}' for error in
                      check_copy(path.read_text(), javascript=path.suffix=='.js'))
    if errors:
        raise SystemExit('DESIGN FAIL:\n'+'\n'.join(errors))
    print('DESIGN PASS: CSS, Research structure, asset hashes, image references and files, and retired wording across HTML and first-party JS. Rendered acceptance is separate.')

if __name__=='__main__':
    import sys
    sys.path.insert(0,str(ROOT))
    main()
