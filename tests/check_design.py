"""Dependency-free source/HTML design preflight. Not a computed-style or browser test."""
import json
import re
from pathlib import Path
from html.parser import HTMLParser
from design_contract import (GRID_SELECTOR, TARGET_SELECTORS, MIN_TARGET_PX,
    RESEARCH_BODY_PX, RESEARCH_GRID, RESEARCH_SECTIONS, RESEARCH_THEME_COUNT, FEATURED_COUNT, SHARED_TARGETS)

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
    for selector in (*TARGET_SELECTORS, *SHARED_TARGETS):
        found = declarations(selector, 'min-height')
        if not found or not any(not ctx for ctx, _ in found) or any(not re.fullmatch(r'\d+(?:\.\d+)?px', v) or float(v[:-2]) < MIN_TARGET_PX for _, v in found):
            errors.append(f'{selector}: min-height must be at least {MIN_TARGET_PX}px; found {found}')
    for selector in ('.header #theme-toggle', '.header .nav-contact', '.postcard-links a', *SHARED_TARGETS):
        exact(selector, 'min-width', f'{MIN_TARGET_PX}px')
    expected = {(f'@media(max-width:{width}px)',) if width else ():
                f'repeat({cols},minmax(0,1fr))' if cols > 1 else 'minmax(0,1fr)' for width, cols in RESEARCH_GRID}
    found = declarations(GRID_SELECTOR, 'grid-template-columns')
    if {tuple(compact(c) for c in ctx) for ctx, _ in found} != set(expected) or any(expected.get(tuple(compact(c) for c in ctx)) != compact(v) for ctx,v in found):
        errors.append(f'{GRID_SELECTOR}: grid/breakpoint contract mismatch: {found}')
    for selector in ('.research-layout', '.research-landing.research-layout'):
        if declarations(selector, 'width') or declarations(selector, 'max-width'):
            errors.append(f'{selector}: must inherit shared wrap width')
    exact('.research-landing.research-layout', 'grid-template-columns', 'minmax(0,1fr)')
    exact('.research-landing #research-themes h3 a', 'font-size', 'inherit')
    exact('.research-landing #research-themes h3', 'font-size', '1.2rem')
    exact('.featured-research-studies' , 'grid-template-columns', 'minmax(0,1fr)')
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
    require(not any(classes(n,'research-sidebar') and live(n) for n in nodes), 'Landing must not allocate sidebar')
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
        for name in ('postcard-title','postcard-question','postcard-result','postcard-links'):
            require(any(classes(n,name) for n in children),f'{ident}: missing inline {name}')
        require(not any('data-paper-detail' in n[1] for n in children),f'{ident}: dialog-first control')
    require(any(n[0]=='button' and 'data-contact' in n[1] and within(n,'research-opportunities') and live(n) for n in nodes),'Missing research contact action')
    return errors

def check_assets(out):
    from scripts.build import version_assets
    from urllib.parse import urlsplit
    import hashlib
    errors=[]
    for path in out.rglob('index.html'):
        for tag, attrs, _ in Markup(path.read_text()).nodes:
            url=attrs.get('href' if tag=='link' else 'src','') if tag in ('link','script') else ''
            parsed=urlsplit(url)
            if parsed.scheme or parsed.netloc or not parsed.path.endswith(('.css','.js')): continue
            asset=(path.parent/parsed.path).resolve()
            if not asset.is_relative_to(out.resolve()) or not asset.is_file() or parsed.query!='v='+hashlib.sha256(asset.read_bytes()).hexdigest():
                errors.append(f'{path.relative_to(out)}: invalid asset fingerprint {url}')
    return errors

def main():
    from scripts.build import load, load_content
    projects,_=load()
    themes=[r['id'] for r in load_content(projects)['research'] if 'children' not in r]
    featured=json.loads((ROOT/'data/research-featured.json').read_text())
    errors=check_css((ROOT/'css/site.css').read_text())+check_html((ROOT/'_site/research/index.html').read_text(),themes,featured)
    errors += check_assets(ROOT/'_site')
    if errors:
        raise SystemExit('DESIGN FAIL:\n'+'\n'.join(errors))
    print('DESIGN PASS: declared CSS constraints and generated Research structure (not rendered acceptance)')

if __name__=='__main__':
    import sys
    sys.path.insert(0,str(ROOT))
    main()
