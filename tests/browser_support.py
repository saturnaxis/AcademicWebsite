"""Use Playwright-managed Chromium by default; optional explicit local override."""
import json
import os
import re
from design_contract import HEADER_PHONE_PX, MENU_BREAKPOINT, MIN_TARGET_PX

def chromium_options():
    path = os.environ.get('CHROMIUM_PATH')
    return {'executable_path': path} if path else {}


def launch(playwright, engine='chromium'):
    """Chromium runs every suite. Firefox and WebKit, the engine of Safari, run some of them again."""
    return getattr(playwright, engine).launch(**chromium_options() if engine == 'chromium' else {})


def chosen_viewports():
    """Every screen size, or the one named by --width when ci_browser.py runs a suite in parts."""
    import argparse
    from design_contract import VIEWPORTS
    parser = argparse.ArgumentParser(); parser.add_argument('--width', type=int, choices=[w for w, _ in VIEWPORTS])
    width = parser.parse_args().width
    return tuple(v for v in VIEWPORTS if width in (None, v[0]))


def strip_local_scripts(html):
    """Remove external script tags, versioned or not, so a fixture can inject its own copy.
    Fails when nothing matches, so changed markup cannot silently leave a fixture stale.
    """
    result, count = re.subn(r'<script\b[^>]*\bsrc="[^"]*"[^>]*></script>', '', html)
    assert count and not re.search(r'<script\b[^>]*\bsrc=', result), 'Unexpected script markup in injected fixture'
    return result


IMAGE_STATE = """i => { const r = i.getBoundingClientRect(); return {
    url: i.currentSrc || i.src, source: i.getAttribute('src'),
    complete: i.complete, loading: i.loading, decoding: i.decoding,
    intrinsic: [i.naturalWidth, i.naturalHeight],
    rendered: [r.x, r.y, r.width, r.height].map(Math.round),
    fallback: i.dataset.fallbackUsed ? 'in use' : i.dataset.fallback ? 'available' : 'none',
    viewport: [innerWidth, innerHeight], theme: document.documentElement.dataset.theme,
    element: i.outerHTML.slice(0, 500)}; }"""


def verify_image(page, image, context):
    """Require the intended image to load and decode, and report its state otherwise.

    decode() rejects if a lazy image's deferred request starts while it is pending
    (seen in Chromium 143), so observe load completion first. This waits on image
    state, not time. The decode is attempted once and every failure is fatal.
    """
    from playwright.sync_api import Error, expect
    image.scroll_into_view_if_needed()
    expect(image, context).to_be_visible()
    handle = image.element_handle()
    problem = None
    try:
        page.wait_for_function('i => i.complete && !!i.currentSrc', arg=handle, timeout=10000)
        handle.evaluate('i => i.decode()')
    except Error as exc:
        problem = str(exc).splitlines()[0]
    state = handle.evaluate(IMAGE_STATE)
    if not problem and not (state['complete'] and all(state['intrinsic'])):
        problem = 'no intrinsic dimensions'
    if not problem and state['fallback'] == 'in use':
        problem = 'intended artwork failed and its fallback is displayed'
    if problem:
        raise AssertionError(f'Image failed in {context}: {problem}\n{json.dumps(state, indent=2)}')


def verify_closed(page, dialog, opener, context):
    """Wait for native dialog close and queued focus restoration, not a fixed sleep."""
    from playwright.sync_api import expect
    try:
        expect(dialog, context).not_to_be_visible(timeout=3000)
        expect(opener, context).to_be_focused(timeout=3000)
    except AssertionError as exc:
        active = page.evaluate("() => document.activeElement?.outerHTML.slice(0, 400)")
        raise AssertionError(f"{context}: active={active}; open dialogs={page.locator('dialog[open]').count()}") from exc


def verify_open(page, dialog, opener, context):
    from playwright.sync_api import expect
    opener.focus()
    expect(opener, context).to_be_focused()
    page.keyboard.press('Enter')
    expect(dialog, context).to_be_visible()
    expect(dialog.locator('[data-close]'), context).to_be_focused()


def start_trace(page):
    page.context.tracing.start(screenshots=True, snapshots=True, sources=True)


def finish_trace(page, label, failed=False):
    from pathlib import Path
    folder = Path('test-results')
    if failed:
        folder.mkdir(exist_ok=True)
        name = re.sub(r'[^a-zA-Z0-9_-]', '-', label)
        try:
            page.screenshot(path=str(folder / (name + '.png')), full_page=True)
            print('FAIL', label, page.evaluate('document.activeElement?.outerHTML'), flush=True)
            states = page.locator('img').evaluate_all(f'images => images.map({IMAGE_STATE})')
            (folder / (name + '-images.json')).write_text(json.dumps(states, indent=2))
        finally:
            page.context.tracing.stop(path=str(folder / (name + '.zip')))
    else:
        page.context.tracing.stop()


def choose_theme(page, theme):
    from playwright.sync_api import expect
    button=page.locator('#theme-toggle')
    for _ in range(3):
        if button.get_attribute('data-preference')==theme: break
        button.click()
    expect(button).to_have_attribute('data-preference',theme)
    expect(button).to_have_accessible_name(__import__('re').compile('Color theme: '+theme.capitalize()))


def verify_home_artwork(page, theme, *, embedded=False):
    """Check actual artwork selection and the replacement attribution contract."""
    import base64
    from pathlib import Path
    from playwright.sync_api import expect
    root = Path(__file__).resolve().parents[1]
    def asset(mode):
        path = root / 'assets/images' / f'kepler16-{mode}.webp'
        assert path.is_file()
        return ('data:image/webp;base64,' + base64.b64encode(path.read_bytes()).decode()
                if embedded else path.name)
    background = page.locator('.hero').evaluate('e => getComputedStyle(e).backgroundImage')
    assert asset(theme) in background, f'Wrong hero artwork for {theme}'
    assert asset('dark' if theme == 'light' else 'light') not in background
    credits = page.locator('footer #artwork-credits')
    summary = credits.locator('summary')
    expect(summary).to_be_visible()
    expect(summary).to_have_text('Image credits')
    expect(credits.locator('ul')).not_to_be_visible()
    summary.focus()
    page.keyboard.press('Enter')
    expect(credits).to_have_attribute('open', '')
    expect(credits.locator('ul')).to_be_visible()
    for text in ('NASA/JPL-Caltech (PIA14724)', 'AI-generated hypothetical rocky circumbinary landscape'):
        expect(credits).to_contain_text(text)
    for text in ('wizard-inspired', 'Tatooine-inspired'):
        assert text.lower() not in credits.inner_text().lower()
    expect(credits.locator('a[href="https://science.nasa.gov/photojournal/where-the-sun-sets-twice-artist-concept/"]')).to_be_visible()
    page.keyboard.press('Enter')
    expect(credits.locator('ul')).not_to_be_visible()
    info = page.locator('.hero > .artwork-info')
    panel = page.locator('.hero > .artwork-overlay')
    info.focus()
    page.keyboard.press('Enter')
    expect(panel).to_be_visible()
    expect(info).to_have_attribute('aria-expanded','true')
    active = panel.locator(f'[data-credit-theme="{theme}"]')
    inactive = panel.locator(f'[data-credit-theme="{"light" if theme == "dark" else "dark"}"]')
    expect(active).to_be_visible()
    expect(inactive).not_to_be_visible()
    expect(active.locator('a')).to_have_attribute('href', 'https://science.nasa.gov/photojournal/where-the-sun-sets-twice-artist-concept/' if theme == 'dark' else 'https://scixplorer.org/abs/2020MNRAS.499.1506Y/abstract')
    expect(active.locator('a')).to_be_visible()
    width = page.viewport_size['width']
    verify_target(page, info, width, 'hero information')
    verify_target(page, panel.locator('.artwork-dismiss'), width, 'hero dismissal')
    rect = panel.bounding_box(); hero = page.locator('.hero').bounding_box()
    assert rect['width'] <= 360.5 and rect['x'] >= 0 and rect['x']+rect['width'] <= width+.5, rect
    assert rect['height'] < hero['height'], (rect, hero)
    expect(panel.locator('.artwork-dismiss')).to_be_focused()
    page.keyboard.press('Escape')
    expect(panel).not_to_be_visible()
    expect(info).to_be_focused()
    info.click()
    panel.locator('.artwork-dismiss').click()
    expect(panel).not_to_be_visible()
    info.click()
    panel.locator('p:visible').click(position={'x': 2, 'y': 2})
    expect(panel).not_to_be_visible()
    info.click()
    page.locator('.hero-copy h1').click()
    expect(panel).not_to_be_visible()
    expect(credits.locator('ul')).not_to_be_visible()


def open_menu(page):
    """On phones the main menu is behind one button; elsewhere it is always there. Returns whether it had to be opened."""
    from playwright.sync_api import expect
    toggle = page.locator('#menu-toggle'); menu = page.locator('.header nav')
    if page.viewport_size['width'] > MENU_BREAKPOINT:
        expect(toggle).not_to_be_visible(); expect(menu).to_be_visible()
        return False
    if toggle.get_attribute('aria-expanded') == 'false':
        expect(menu).not_to_be_visible()
        toggle.focus(); page.keyboard.press('Enter')
    expect(toggle).to_have_attribute('aria-expanded', 'true'); expect(menu).to_be_visible()
    return True


def verify_menu(page, width):
    """The menu button opens and closes the same six links by keyboard and pointer, and Escape returns to it."""
    from playwright.sync_api import expect
    toggle = page.locator('#menu-toggle'); menu = page.locator('.header nav')
    if not open_menu(page): return
    expect(toggle).to_have_accessible_name('Menu'); verify_target(page, toggle, width, 'menu button')
    expect(menu.get_by_role('link')).to_have_count(6)
    menu.get_by_role('link').last.focus(); page.keyboard.press('Escape')
    expect(menu).not_to_be_visible(); expect(toggle).to_be_focused()
    height = page.locator('.header').bounding_box()['height']; assert height <= HEADER_PHONE_PX, height
    toggle.click(); expect(menu).to_be_visible(); toggle.click(); expect(menu).not_to_be_visible()


def open_folds(page, width):
    """Sections under their own title start closed on phones only, and open by keyboard."""
    from playwright.sync_api import expect
    folds = page.locator('details.fold')
    for fold in folds.all():
        summary = fold.locator(':scope > summary'); note = summary.locator('.fold-note')
        expect(fold).to_have_js_property('open', width > MENU_BREAKPOINT); expect(note).to_be_visible(visible=width <= MENU_BREAKPOINT)
        verify_target(page, summary, width, 'section title')
        if width <= MENU_BREAKPOINT:
            summary.focus(); page.keyboard.press('Enter'); expect(fold).to_have_js_property('open', True); expect(note).not_to_be_visible()
    return folds.count()


def verify_target(page, target, width, state):
    """Measure a control only in its intended active state, with useful diagnostics."""
    rect = target.bounding_box()
    # Firefox reports 44px as 43.99999809: its positions are stored as binary fractions.
    rect = rect and {side: round(value, 3) for side, value in rect.items()}
    assert rect and rect['width'] >= MIN_TARGET_PX and rect['height'] >= MIN_TARGET_PX and rect['x'] >= 0 and rect['x'] + rect['width'] <= width + .5, (
        f'{state}: viewport={page.viewport_size}; selector={target}; visible={target.is_visible()}; '
        f'box={rect}; element={target.evaluate("e=>e.outerHTML.slice(0,500)")}')


def verify_artwork_states(page, scope, width):
    from playwright.sync_api import expect
    for info in scope.locator('.artwork-info').all():
        panel = info.locator('xpath=following-sibling::*[1]')
        expect(panel).not_to_be_visible()
        if info.get_attribute('data-unavailable') == 'true':
            expect(info).not_to_be_visible()
            continue  # Failed image has no displayed artwork to credit.
        expect(info).to_be_visible()
        if page.evaluate("matchMedia('(hover:hover) and (pointer:fine)').matches"):
            info.locator('..').hover()
            expect(info).to_have_css('opacity', '1')
            verify_target(page, info, width, 'artwork hover')
        if page.evaluate("matchMedia('(pointer:coarse)').matches"):
            expect(info).to_have_css('opacity', '1')
            verify_target(page, info, width, 'artwork touch')
        info.focus()
        expect(info).to_have_css('opacity', '1')
        verify_target(page, info, width, 'artwork focus/touch')
        info.press('Enter')
        expect(panel).to_be_visible()
        dismiss = panel.locator('.artwork-dismiss')
        verify_target(page, dismiss, width, 'open artwork overlay')
        expect(dismiss).to_be_focused()
        page.keyboard.press('Escape')
        expect(panel).not_to_be_visible()
        expect(info).to_be_focused()
        info.click()
        dismiss.click()
        expect(panel).not_to_be_visible()


def verify_research_layout(page, width):
    from design_contract import (CONTENTS_BREAKPOINT, CONTENTS_WIDTH, WIZARD_WIDTH,
                                 WIZARD_MOBILE_WIDTH, WIZARD_BREAKPOINT, research_columns)
    outer, header, inner, rail, intro, image = [
        page.locator(s).bounding_box() for s in (
            '.research-landing', '.header-inner', '.research-main', '.research-contents',
            '.research-intro > div', '.research-intro img')]
    assert all((outer, header, inner, rail, intro, image)), (width, outer, header, inner, rail, intro, image)
    assert abs(outer['x']-header['x'])<=1 and abs(outer['width']-header['width'])<=1, (outer,header)
    assert abs(inner['x']-outer['x'])<=1, (outer,inner)
    if width > CONTENTS_BREAKPOINT:
        assert abs(rail['width']-CONTENTS_WIDTH)<=1 and rail['x']>inner['x']+inner['width'], (rail,inner)
        gap=page.locator('.research-landing').evaluate('e=>parseFloat(getComputedStyle(e).columnGap)')
        assert abs(inner['width']+gap+rail['width']-outer['width'])<=1, (outer,inner,rail,gap)
    else:
        assert all(abs(box['width']-outer['width'])<=1 for box in (inner,rail)), (inner,rail,outer)
    assert abs(rail['x']+rail['width']-outer['x']-outer['width'])<=1, (outer,rail)
    expected = WIZARD_WIDTH if width > WIZARD_BREAKPOINT else min(WIZARD_MOBILE_WIDTH,inner['width'])
    assert abs(image['width']-expected)<=1 and abs(image['height']-expected*1.5)<=1, (width,image)
    if width > WIZARD_BREAKPOINT:
        assert image['x']>=intro['x']+intro['width'], (intro,image)
        assert abs(intro['y']+intro['height']/2-image['y']-image['height']/2)<=1, (intro,image)
    else:
        assert image['y']>=intro['y']+intro['height'], (intro,image)
        assert abs(image['x']+image['width']/2-inner['x']-inner['width']/2)<=1, (inner,image)
    tiles = page.locator('#research-themes')
    assert tiles.locator('h3 a').first.evaluate('e=>parseFloat(getComputedStyle(e).fontSize)')>tiles.locator('article p').first.evaluate('e=>parseFloat(getComputedStyle(e).fontSize)')
    assert tiles.locator('.research-grid').evaluate("e=>getComputedStyle(e).gridTemplateColumns.split(' ').length")==research_columns(width)


def verify_research_contents(page, width):
    from design_contract import RESEARCH_SECTIONS, SECTION_LABELS
    verify_contents(page, width, 'Research sections', RESEARCH_SECTIONS, SECTION_LABELS, RESEARCH_SECTIONS[1])


def verify_contents(page, width, name, sections, labels, chosen):
    """"On this page": a list beside the content, or a menu button that stays at the top of tablets and phones."""
    from design_contract import CONTENTS_BREAKPOINT
    from playwright.sync_api import expect
    page.evaluate('window.scrollTo({top:0,behavior:"instant"})')
    rail=page.locator('.research-contents')
    expect(rail).to_have_css('position','sticky')
    toggle=rail.locator('#contents-toggle')
    nav=rail.get_by_role('navigation',name=name,exact=True)
    mobile=width<=CONTENTS_BREAKPOINT
    if mobile:
        expect(toggle).to_have_accessible_name('On this page')
        expect(toggle).to_contain_text('☰')
        expect(toggle).to_have_attribute('aria-expanded','false')
        expect(nav).to_have_count(0)
        verify_target(page,toggle,width,'Collapsed section menu')
        toggle.focus()
        page.keyboard.press('Enter')
        expect(toggle).to_have_attribute('aria-expanded','true')
    else:
        expect(toggle).to_be_hidden()
    links=nav.get_by_role('link')
    expect(links).to_have_text(list(labels))
    for link,ident in zip(links.all(),sections):
        expect(link).to_have_attribute('href','#'+ident)
        verify_target(page,link,width,'Open section menu')
    touch=page.evaluate('navigator.maxTouchPoints>0')
    if mobile:
        page.keyboard.press('Tab')
        expect(links.first).to_be_focused()
        page.keyboard.press('Escape')
        expect(toggle).to_be_focused()
        expect(nav).to_have_count(0)
        toggle.tap() if touch else toggle.click()
    link=links.nth(list(sections).index(chosen))
    if touch:
        link.tap()
    else:
        # Focus scrolls a link below the fold into view, smoothly. Scroll there at once first, so that no movement is left
        # to compete with the jump to the section: a person would not press Enter within the same instant.
        link.evaluate("e => e.scrollIntoView({block:'nearest', behavior:'instant'})")
        expect(link).to_be_in_viewport(ratio=1)
        link.focus()
        page.keyboard.press('Enter')
    target=page.locator('#'+chosen)
    expect(target).to_be_focused()
    if mobile:
        # The button now names the section in view, on one line and without growing.
        place=dict(zip(sections,labels))[chosen]; place=f'Papers from {place}' if chosen.startswith('year-') else place
        expect(toggle).to_have_accessible_name('On this page '+place)
        expect(toggle.locator('.contents-place')).to_have_text(place); expect(toggle.locator('.contents-place')).to_be_visible()
        assert abs(toggle.bounding_box()['height']-44)<=1, toggle.bounding_box()
        expect(toggle).to_have_attribute('aria-expanded','false')
        expect(nav).to_have_count(0)
    page.wait_for_function("""id => location.hash === '#'+id &&
        document.querySelector('.research-contents [aria-current=location]')?.hash === location.hash &&
        document.getElementById(id).getBoundingClientRect().top < innerHeight""",arg=chosen)
    box=rail.bounding_box()
    assert 0<=box['y']<=17, box
    assert target.bounding_box()['y'] >= (box['y']+box['height'] if mobile else 0), (target.bounding_box(),box)


def verify_research_navigation(page, width, themes, *, prefix=''):
    """Exercise the landing section menu or a theme page’s native disclosure."""
    from playwright.sync_api import expect
    sidebar = page.locator('#research-themes')
    if not prefix:
        expect(sidebar.locator('details')).to_have_count(0)
        links=sidebar.get_by_role('navigation',name='Research themes',exact=True).get_by_role('link')
        expect(links).to_have_text([title for _,title in themes])
        for link,(ident,title) in zip(links.all(),themes):
            expect(link).to_have_attribute('href',ident+'/')
            verify_target(page,link,width,'Direct research theme')
        verify_research_contents(page,width)
        return
    disclosure = sidebar.locator('details')
    summary = disclosure.locator('summary')
    expect(disclosure).to_have_count(1)
    expect(summary).to_have_text('Research themes')
    expect(summary).to_be_visible()
    verify_target(page, summary, width, 'Research disclosure summary')
    expected = (
        ('Research themes', [('Research overview', prefix or './')] +
         [(title, prefix + ident + '/') for ident, title in themes]),
        ('Research sections', [('Students', prefix + 'students/'), ('Talks', prefix + 'talks/'), ('Grants', prefix + 'grants/'),
                               ('Heart of the Lion', prefix + '#research-constellation'),
                               ('Software and resources', prefix + '#research-resources')]),
    )

    def assert_state(opened):
        expect(disclosure).to_have_js_property('open', opened)
        for label, entries in expected:
            # DOM lookup works even when inaccessible; verify both inventory and
            # accessibility-tree exposure rather than confusing the two.
            dom = disclosure.locator(f'nav[aria-label="{label}"]')
            expect(dom).to_have_count(1)
            links = dom.locator('a')
            expect(links).to_have_count(len(entries))
            assert links.evaluate_all('es=>es.map(e=>[e.textContent.trim(),e.getAttribute("href")])') == [list(e) for e in entries], label
            accessible = sidebar.get_by_role('navigation', name=label, exact=True)
            expect(accessible).to_have_count(int(opened))
            if opened:
                expect(dom).to_be_visible()
                expect(accessible.get_by_role('link')).to_have_text([title for title, _ in entries])
                for link in links.all():
                    expect(link).to_be_visible()
                    verify_target(page, link, width, label + ' expanded')
            else:
                expect(dom).not_to_be_visible()
                for link in links.all():
                    expect(link).not_to_be_visible()

    initial = width > 900
    assert_state(initial)
    summary.focus()
    expect(summary).to_be_focused()
    summary.press('Enter')
    assert_state(not initial)
    expect(summary).to_be_focused()
    # A real pointer action also has to toggle the native control.
    summary.click()
    assert_state(initial)


def embed_images(html, page_path):
    """Inline local images so fixtures without a server still render them."""
    import base64, mimetypes
    def inline(match):
        path=(page_path.parent/match[2]).resolve()
        return f'{match[1]}="data:{mimetypes.guess_type(path)[0]};base64,{base64.b64encode(path.read_bytes()).decode()}"'
    return re.sub(r'\b(src)="([^":]+/figure-[^":]+\.(?:webp|jpg|png))"',inline,html)

def verify_action_bar(card):
    """Every action is one kind of button: same fill, edge, shape and type, without an underline.
    From tablets up the whole bar is one line; phones may wrap. The site uses the reader's own
    system font, so the bar must also fit in a wide one, as on the hosted runner."""
    # The pointer still rests where the last check clicked. A button under it would show its hover color.
    card.page.mouse.move(0,0)
    styles=card.locator('.postcard-links a').evaluate_all("""links=>links.map(a=>{const s=getComputedStyle(a);
      return [s.backgroundColor,s.color,s.borderTopColor,s.borderTopWidth,s.borderRadius,s.boxShadow,s.fontSize,s.fontWeight,s.textDecorationLine,s.paddingLeft,a.getBoundingClientRect().height].join('|')})""")
    assert styles and len(set(styles))==1, styles
    fill,_,_,_,_,_,_,_,line=styles[0].split('|')[:9]
    lines=card.locator('.postcard-links').evaluate('''bar=>{const count=()=>new Set([...bar.querySelectorAll('a')].map(a=>Math.round(a.getBoundingClientRect().top))).size;
      const system=count(); bar.style.fontFamily='"DejaVu Sans",Verdana,sans-serif'; const wide=count(); bar.style.fontFamily=''; return {system,wide}}''')
    assert lines=={'system':1,'wide':1} or card.page.viewport_size['width']<=700, (lines,'action bar lines')
    assert line=='none' and fill!='rgba(0, 0, 0, 0)' and fill!=card.locator('.postcard-links').evaluate('e=>getComputedStyle(e).backgroundColor'), styles[0]

def verify_story_postcard(card, record):
    """Check one rendered in-depth postcard: complete text, reading order, columns, legibility and media buttons."""
    from playwright.sync_api import expect
    from design_contract import POSTCARD_COLUMNS_MIN, RESEARCH_BODY_PX
    context=record['id']
    story=record['story']
    expect(card.locator('.postcard-headline')).to_have_text(story['headline'])
    expect(card.locator('.postcard-title')).to_have_text(record['title'])
    expect(card.locator('.postcard-overview')).to_have_text(story['overview'])
    expect(card.locator('.postcard-result p')).to_have_text(story['finding'])
    for name in ('headline','title','overview','result','links'):
        expect(card.locator('.postcard-'+name)).to_be_visible()
    verify_action_bar(card)
    # Media stay out of the card: one button each, and nothing embedded.
    expect(card.locator('img,figure,iframe,video')).to_have_count(0)
    labels=[label for label,present in (('Main figure',record['figure'] and not record.get('gallery')),('Figures',record.get('gallery')),('YouTube',record.get('video')),('Simulation',record.get('simulation')),('Cite',record.get('citation'))) if present]
    expect(card.locator('a[data-media-open]')).to_have_text(labels)
    state=card.evaluate("""card=>{
      const box=e=>{const r=e.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom}}, one=s=>card.querySelector(s), style=getComputedStyle(card);
      return {inner:card.clientWidth-parseFloat(style.paddingLeft)-parseFloat(style.paddingRight),
        headline:box(one('.postcard-headline')), title:box(one('.postcard-title')), overview:box(one('.postcard-overview')),
        card:box(card), finding:box(one('.postcard-result')), links:box(one('.postcard-links')),
        overflow:[...card.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().right>card.getBoundingClientRect().right+1||e.scrollWidth>e.clientWidth+1&&!['inline','none'].includes(getComputedStyle(e).display)).map(e=>e.className||e.tagName),
        fonts:['.postcard-overview','.postcard-result p'].map(s=>parseFloat(getComputedStyle(one(s)).fontSize)),
        targets:[...card.querySelectorAll('.postcard-links a')].map(e=>e.getBoundingClientRect().height)}}""")
    assert not state['overflow'],(context,state)
    assert all(size>=RESEARCH_BODY_PX for size in state['fonts']),(context,state)
    assert state['targets'] and all(height>=MIN_TARGET_PX-.01 for height in state['targets']),(context,state)
    assert state['headline']['b']<=state['title']['t']+1 and state['title']['b']<=state['overview']['t']+1,(context,state)
    assert abs(state['links']['b']-state['card']['b'])<=2 and state['links']['r']-state['links']['l']>=state['card']['r']-state['card']['l']-3,(context,'bar closes the card',state)
    if state['inner']>=POSTCARD_COLUMNS_MIN:
        assert state['finding']['l']>=state['overview']['r'] and abs(state['finding']['t']-state['overview']['t'])<=1,(context,'columns',state)
    else:
        assert state['finding']['t']>=state['overview']['b']-1 and abs(state['finding']['l']-state['overview']['l'])<=1,(context,'stack',state)
    assert state['links']['t']>=max(state['finding']['b'],state['overview']['b'])-1,(context,'links last',state)
    return state['inner']>=POSTCARD_COLUMNS_MIN

def verify_figure_steps(page, dialog, count, shown):
    """Several figures: labeled buttons and arrow keys reach every one in both directions, and the controls stay put."""
    from playwright.sync_api import expect
    steps=dialog.locator('#figure-steps'); expect(steps).to_be_visible(visible=count>1)
    if count==1: return
    position=steps.get_by_role('status'); previous=steps.get_by_role('button',name='Previous',exact=True); following=steps.get_by_role('button',name='Next',exact=True)
    expect(position).to_have_text(f'Figure 1 of {count}')
    for button in (previous,following):
        box=button.bounding_box(); assert box['height']>=MIN_TARGET_PX-.01 and box['width']>=MIN_TARGET_PX,box
        verify_readable(button)
    verify_readable(position)
    dialog.evaluate('d=>d.scrollTo(0,0)'); place=following.bounding_box()
    for number in range(1,count):
        following.click(); expect(position).to_have_text(f'Figure {number+1} of {count}'); shown(number); expect(following).to_be_focused()
        assert page.locator('#figure-viewport').evaluate('v=>v.scrollLeft')==0
        now=following.bounding_box(); assert abs(now['x']-place['x'])<=1 and abs(now['y']-place['y'])<=1,(number,place,now)
    following.press('Enter'); expect(position).to_have_text(f'Figure 1 of {count}'); shown(0)
    previous.press('Enter'); expect(position).to_have_text(f'Figure {count} of {count}'); shown(count-1); expect(previous).to_be_focused()
    page.keyboard.press('ArrowRight'); expect(position).to_have_text(f'Figure 1 of {count}')
    page.keyboard.press('ArrowLeft'); expect(position).to_have_text(f'Figure {count} of {count}')
    page.locator('#figure-viewport').focus(); page.keyboard.press('ArrowRight')  # Scrolls the figure instead.
    expect(position).to_have_text(f'Figure {count} of {count}')

def verify_media_popups(page, card, record, *, youtube=False):
    """Each button opens its own popup, complete and readable; closing it returns to the button and stops the player.
    youtube=True opens YouTube players too, so the caller must answer or block those requests."""
    from playwright.sync_api import expect
    from design_contract import FIGURE_MIN_PX, FIGURE_WIDE_MIN_PX, VIDEO_MIN_PX
    width=page.viewport_size['width']; least=FIGURE_WIDE_MIN_PX if width>=850 else FIGURE_MIN_PX
    def finish(dialog, opener, context):
        box=dialog.bounding_box()
        assert box['x']>=0 and box['x']+box['width']<=width and dialog.evaluate('d=>d.scrollWidth<=d.clientWidth'),(context,box)
        assert dialog.locator('.close').bounding_box()['height']>=MIN_TARGET_PX,context
        page.keyboard.press('Escape'); verify_closed(page,dialog,opener,context)
    figures=[record['figure'],*record.get('gallery',[])] if record['figure'] else []
    if figures:
        context=record['id']+' figure '+str(width)
        opener=card.locator('a[data-media-open=figure]'); dialog=page.locator('#figure-dialog')
        verify_open(page,dialog,opener,context)
        expect(dialog.get_by_role('heading',level=2)).to_have_text(('Figures: ' if len(figures)>1 else 'Figure: ')+record['story']['headline'])
        def shown(number):
            """The whole figure and only its own caption, credit, source and file."""
            figure=figures[number]; at=(context,number+1)
            image=page.locator('#figure-image'); expect(image).to_have_count(1); expect(image).to_have_attribute('alt',figure['alt'])
            page.wait_for_function('()=>{const i=document.querySelector("#figure-image");return i.complete&&i.naturalWidth>0}')
            state=image.evaluate('i=>({shown:i.clientWidth/i.clientHeight,natural:i.naturalWidth/i.naturalHeight,width:i.clientWidth,height:i.clientHeight,src:i.src})')
            assert abs(state['shown']/state['natural']-1)<.02 and state['width']>=least-.01,(at,state)
            file=page.locator('#figure-original').evaluate('a=>a.href')
            assert file.endswith('/'+figure['path']) and state['src']==file or state['src']==file and file.startswith('data:'),at  # Injected pages embed the image.
            if number==0 and not file.startswith('data:'): assert file==opener.evaluate('a=>a.href'),at
            assert state['height']<=.7*page.viewport_size['height']+1 or state['width']<=least+1,(at,'whole figure visible',state)
            caption=page.locator('#figure-caption')
            for value in (figure['caption'],'Credit: '+figure['credit'],'Changes: '+figure['modifications']): expect(caption).to_contain_text(value)
            expect(caption.locator('span',has_text='Source:')).to_have_count(1)
            expect(caption.get_by_role('link',name=figure['source_figure'])).to_have_attribute('href',figure['source_url'])
            assert dialog.evaluate('d=>d.scrollWidth<=d.clientWidth'),at
        shown(0)
        expect(page.locator('.figure-hint')).to_be_visible(visible=width<850)
        if width<FIGURE_MIN_PX:
            view=page.locator('#figure-viewport'); view.focus()
            # The browser animates this scroll. Let it end, so that it cannot carry over to the next figure.
            view.evaluate('v=>{window.scrolled=new Promise(done=>v.addEventListener("scrollend",()=>done(v.scrollLeft),{once:true}))}')
            page.keyboard.press('ArrowRight'); assert page.evaluate('()=>window.scrolled')>0,context
        verify_figure_steps(page,dialog,len(figures),shown)
        finish(dialog,opener,context)
    media=record.get('simulation') or youtube and record.get('video')
    if media:
        context=record['id']+' video '+str(width)
        opener=card.locator('a[data-media-open=video]'); dialog=page.locator('#video-dialog')
        verify_open(page,dialog,opener,context)
        expect(dialog.get_by_role('heading',level=2)).to_contain_text(media['title'])
        player=dialog.locator('.media-player'); expect(player).to_be_visible(); box=player.bounding_box()
        assert box['width']>=VIDEO_MIN_PX and box['height']>=VIDEO_MIN_PX-.1 and box['x']+box['width']<=width,(context,box)
        expect(page.locator('#video-dialog-body')).to_contain_text(media['description'])
        if 'youtube_id' in media:
            start=media['start']
            # The player is already requested: no second button, and no automatic playback.
            expect(player).to_have_attribute('src',f'https://www.youtube.com/embed/{media["youtube_id"]}?rel=0'+(f'&start={start}' if start else ''))
            expect(player).to_have_attribute('referrerpolicy','strict-origin-when-cross-origin')
            assert 'autoplay' not in player.get_attribute('allow'),context
            expect(page.locator('#video-dialog-body')).to_contain_text(media['creator'])
            expect(dialog.locator('button')).to_have_count(1)
            assert dialog.get_by_role('link',name='watch on YouTube').get_attribute('href')==opener.get_attribute('href'),context
        else:
            state=player.evaluate('v=>({controls:v.controls,autoplay:v.autoplay,paused:v.paused,src:v.src,label:v.getAttribute("aria-label")})')
            assert state['controls'] and state['paused'] and not state['autoplay'] and state['src']==opener.evaluate('a=>a.href') and state['label']=='Simulation: '+media['title'],(context,state)
            for value in (media['credit'],'No sound'): expect(page.locator('#video-dialog-body')).to_contain_text(value)
        finish(dialog,opener,context)
        expect(page.locator('#video-dialog-body > *')).to_have_count(0)

def verify_citation_popup(page, card, record):
    """Both entries are complete, selectable and copied exactly, or selected when the browser refuses."""
    from playwright.sync_api import expect
    from scripts.citation import citation_details
    entries=citation_details(record)
    context=record['id']+' citation '+str(page.viewport_size['width'])
    opener=card.locator('a[data-media-open=citation]'); dialog=page.locator('#citation-dialog')
    verify_open(page,dialog,opener,context)
    expect(dialog.get_by_role('heading',level=2)).to_have_text('Export citation')
    expect(dialog.locator('#citation-dialog-body > p').first).to_have_text(record['title'])
    page.evaluate('()=>{Object.defineProperty(navigator,"clipboard",{configurable:true,value:{writeText:async t=>{if(window.refuseCopy)throw new Error("refused");window.copied=t}}})}')
    for label,entry in (('BibTeX',entries['bibtex']),('AASTeX',entries['aastex'])):
        block=dialog.get_by_role('region',name=label,exact=True); button=dialog.get_by_role('button',name='Copy '+label,exact=True)
        assert block.text_content()==entry,(context,label)
        assert button.bounding_box()['height']>=MIN_TARGET_PX,context
        verify_readable(button); verify_readable(block)
        page.evaluate('()=>{window.refuseCopy=false;window.copied=null}'); button.click()
        expect(dialog.get_by_role('status')).to_have_text(label+' entry copied.'); expect(dialog.get_by_role('status')).to_be_in_viewport()
        assert page.evaluate('window.copied')==entry,(context,label)
        page.evaluate('()=>{window.refuseCopy=true}'); button.click()
        expect(dialog.get_by_role('status')).to_contain_text(label+' entry selected.')
        assert page.evaluate('getSelection().toString()').strip()==entry,(context,label,'selection')
    assert dialog.evaluate('d=>d.scrollWidth<=d.clientWidth') and dialog.bounding_box()['x']>=0,context
    page.keyboard.press('Escape'); verify_closed(page,dialog,opener,context)

def verify_readable(locator, minimum=4.5):
    """Text contrast against the nearest painted background, which can be the tint of a band."""
    ratio=locator.evaluate("""e=>{const rgb=c=>c.match(/[\\d.]+/g).map(Number),lum=c=>{const v=c.slice(0,3).map(x=>(x/=255)<=.04045?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]};
        const paint=p=>getComputedStyle(p).borderImageSource.match(/rgb\\([^)]*\\)/)?.[0]??getComputedStyle(p).backgroundColor;
        let p=e;while(p&&rgb(paint(p))[3]===0)p=p.parentElement;
        const a=lum(rgb(getComputedStyle(e).color)),b=p?lum(rgb(paint(p))):1;return (Math.max(a,b)+.05)/(Math.min(a,b)+.05)}""")
    assert ratio>=minimum,(locator.inner_text(),ratio)

def verify_study_index(page, papers):
    """Each index entry reaches its study by keyboard in one step, and Back returns to the index."""
    from playwright.sync_api import expect
    index=page.get_by_role('navigation',name='Studies on this page',exact=True)
    expect(index).to_have_count(int(len(papers)>1))
    if len(papers)<2: return
    links=index.get_by_role('link')
    expect(links).to_have_text([p['story']['headline'] if 'story' in p else p['title'] for p in papers])
    # Without the animation each position is final when it is read; Back may otherwise interrupt a moving page.
    page.emulate_media(reduced_motion='reduce')
    for link,paper in zip(links.all(),papers):
        verify_target(page,link,page.viewport_size['width'],'study index'); verify_readable(link)
        link.focus(); link.press('Enter')
        card=page.locator('#paper-'+paper['id'])
        page.wait_for_function('id=>location.hash==="#"+id&&document.activeElement?.id===id',arg='paper-'+paper['id'])
        expect(card).to_be_in_viewport()
        assert card.bounding_box()['y']>=-1,(paper['id'],card.bounding_box())
        page.go_back(); page.wait_for_function('()=>!location.hash')
        expect(link).to_be_in_viewport()
    page.emulate_media(reduced_motion='no-preference')
