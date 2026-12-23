"""Private postcard layout and media cases. Never published; approved site artwork stands in for figures."""
import copy
import json
from pathlib import Path
from playwright.sync_api import expect
from browser_support import choose_theme, verify_closed, verify_open, verify_story_postcard
from design_contract import MIN_TARGET_PX, THEMES
from scripts.content import postcard

ROOT = Path(__file__).resolve().parents[1]
PLAYER = 'https://www.youtube-nocookie.com/embed/fixture-001?rel=0&start=75'
WATCH = 'https://www.youtube.com/watch?v=fixture-001&t=75s'
CASES = (  # name, figure, video, poster
    ('text-only', None, False, None),
    ('wide-figure', 'kepler16-light.webp', False, None),
    ('tall-figure', 'wizard-portrait.webp', False, None),
    ('video-only', None, True, None),
    ('video-poster', None, True, 'kepler16-dark.webp'),
    ('figure-video', 'kepler16-light.webp', True, None),
)

def words(count):
    line = 'the layout keeps every word readable at each approved screen size without hiding or shrinking any part of the study '
    return ' '.join((line*5).split()[:count])

def video(poster=None):
    return dict(youtube_id='fixture-001', title='Fixture video '+words(12), creator='Fixture creator', kind='simulation',
                source='authors', description=words(30), start=75, captions='available',
                poster=poster and dict(path='assets/images/'+poster, credit='Fixture', permission_status='approved', review_evidence='Layout fixture only'),
                review_evidence='Layout fixture only', review_date='2026-12-23')

def records():
    base = json.loads((ROOT/'data/publications.json').read_text())[0]
    for name, image, with_video, poster in CASES:
        record = copy.deepcopy(base)
        record.update(id='fixture-'+name, title='A deliberately long publication title: '+words(35)+' near α Centauri AB', figure=None,
                      story=dict(headline='Fixture headline '+words(12), overview=words(90), finding=words(45)))
        record['links'].update(software='https://github.com/example/code', audio='https://example.org/audio')
        record.pop('video', None)
        if image:
            record['figure'] = dict(path='assets/images/'+image, alt='Fixture artwork', caption=words(50), credit='Fixture',
                                    source_url='https://example.org/paper', source_figure='Fixture', license='Fixture', license_url=None,
                                    permission_status='approved', modifications='None', review_evidence='Layout fixture only', review_date='2026-12-23')
        if with_video:
            record['video'] = video(poster)
        yield record

def insert(page, markup):
    page.locator('.featured-research-studies').evaluate('(e,html)=>e.insertAdjacentHTML("beforeend",html)', markup)

def check_layouts(page, width, inline):
    """Every case in both themes, before any player is requested."""
    for record in records():
        insert(page, inline(postcard(record, '../')))
        card = page.locator('#paper-'+record['id'])
        # Inserted after start-up, so apply the same step as the page and the details dialog.
        page.evaluate("()=>enableVideos()")
        if card.locator('img').count():
            card.scroll_into_view_if_needed()
            page.wait_for_function('id=>[...document.getElementById(id).querySelectorAll("img")].every(i=>i.complete&&i.naturalWidth>0)', arg='paper-'+record['id'])
        for theme in THEMES:
            choose_theme(page, theme)
            columns = verify_story_postcard(card, record, figure=bool(record['figure']))
            if width in (1440, 390, 320):
                assert columns == (width == 1440), (record['id'], width, 'columns')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (record['id'], width, 'overflow')

def check_enlargement(page, width):
    """The figure opens in place at a readable size and focus returns to it."""
    for name in ('wide-figure', 'tall-figure'):
        link = page.locator(f'#paper-fixture-{name} a[data-figure]')
        dialog = page.locator('#figure-dialog')
        verify_open(page, dialog, link, f'enlarge {name} {width}')
        state = page.locator('#figure-image').evaluate('i=>({shown:i.clientWidth/i.clientHeight,natural:i.naturalWidth/i.naturalHeight,width:i.clientWidth,alt:i.alt})')
        assert abs(state['shown']/state['natural']-1) < .02 and state['width'] >= 720 and state['alt'] == 'Fixture artwork', (width, state)
        box = dialog.bounding_box()
        assert box['x'] >= 0 and box['x']+box['width'] <= width and dialog.evaluate('d=>d.scrollWidth<=d.clientWidth'), (width, box)
        expect(page.locator('#figure-caption')).to_contain_text(words(50))
        expect(page.locator('#figure-caption')).to_contain_text('Credit: Fixture')
        assert page.locator('#figure-original').get_attribute('href') == link.evaluate('a=>a.href')
        assert dialog.locator('.close').bounding_box()['height'] >= MIN_TARGET_PX
        viewport = page.locator('#figure-viewport')
        viewport.focus()
        expect(viewport).to_be_focused()
        expect(page.locator('.figure-hint')).to_be_visible(visible=width < 850)
        if width < 720:
            page.keyboard.press('ArrowRight')
            page.wait_for_function('()=>document.querySelector("#figure-viewport").scrollLeft>0')
        page.keyboard.press('Escape')
        verify_closed(page, dialog, link, f'enlarge {name} {width}')

def check_video_request(page, requests, width):
    """No contact before the request, one player after it, and a usable link when it is blocked."""
    external = lambda: [u for u in requests if 'youtube' in u or 'ytimg' in u or 'google' in u]
    assert not external(), external()
    for name in ('video-only', 'video-poster', 'figure-video'):
        card = page.locator(f'#paper-fixture-{name}')
        button = card.locator('.video-load')
        expect(card.locator('iframe')).to_have_count(0)
        before = len(external())
        with page.expect_request(PLAYER):
            button.focus()
            button.press('Enter')
        player = card.locator('iframe')
        expect(player).to_have_count(1)
        expect(player).to_have_attribute('src', PLAYER)
        expect(player).to_have_attribute('referrerpolicy', 'strict-origin-when-cross-origin')
        assert 'autoplay' not in player.get_attribute('allow') + player.get_attribute('src')
        expect(player).to_have_attribute('title', 'YouTube video: Fixture video '+words(12))
        expect(button).not_to_be_visible()
        assert player.evaluate('e=>e===document.activeElement')
        box = player.bounding_box()
        assert box['width'] >= 200 and box['height'] >= 199.9, (name, width, box)
        # Requests are blocked here, so the explanation and ordinary link must remain.
        expect(card.locator('.video-status')).to_contain_text('use the YouTube link')
        expect(card.locator('.video-link a')).to_be_visible()
        assert external()[before:] == [PLAYER], external()

def check_dialog_video(page, requests):
    """A video opened from a details dialog stops when the dialog closes."""
    record = next(r for r in records() if r['id'] == 'fixture-video-only')
    insert(page, f'<template id="paper-detail-fixture-dialog">{postcard(record, "../", anchor=False)}</template><button type="button" data-paper-detail="fixture-dialog">Fixture details</button>')
    opener = page.locator('[data-paper-detail="fixture-dialog"]')
    dialog = page.locator('#paper-dialog')
    verify_open(page, dialog, opener, 'video details')
    expect(dialog.locator('iframe')).to_have_count(0)
    with page.expect_request(PLAYER):
        dialog.locator('.video-load').click()
    expect(dialog.locator('iframe')).to_have_count(1)
    dialog.locator('[data-close]').click()
    verify_closed(page, dialog, opener, 'video details')
    expect(page.locator('#paper-dialog iframe')).to_have_count(0)

def check_without_script(browser, html, css, inline):
    """Ordinary links carry the figure and video; no inactive control or empty frame is shown."""
    page = browser.new_page(viewport={'width': 390, 'height': 844}, java_script_enabled=False)
    try:
        # Serve the document directly: injecting it would itself need scripting.
        address = 'https://academicwebsite.test/'
        cards = inline(''.join(postcard(r, '../') for r in records()))
        document = html.replace('</main>', cards+'</main>', 1).replace('</head>', f'<style>{css}</style></head>', 1)
        page.route('**/*', lambda route: route.fulfill(content_type='text/html', body=document) if route.request.url == address else route.abort())
        page.goto(address, wait_until='domcontentloaded')
        for record in records():
            card = page.locator('#paper-'+record['id'])
            expect(card.locator('.video-frame:visible, .video-note:visible, iframe')).to_have_count(0)
            if record.get('video'):
                expect(card.locator('.video-link a')).to_be_visible()
                expect(card.locator('.video-link a')).to_have_attribute('href', WATCH)
            if record['figure']:
                expect(card.locator('a[data-figure]')).to_have_attribute('target', '_blank')
    finally:
        page.close()

def study_records():
    """Eight private studies, enough to need the search and video filter."""
    base = json.loads((ROOT/'data/publications.json').read_text())[0]
    result = []
    for number, name in enumerate(('one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight'), 1):
        record = copy.deepcopy(base)
        record.update(id=f'fixture-study-{number}', title=f'Fixture publication {name}', figure=None,
                      story=dict(headline=f'Fixture study {name} '+words(6), overview=words(75), finding=words(35)))
        if number % 3 == 0 or number == 8:
            record['video'] = video()
        result.append(record)
    return result

def theme_document():
    """The generated Exomoons page with its studies replaced by the private list."""
    from scripts.content import browse_studies
    source = (ROOT/'_site/research/exomoons/index.html').read_text()
    start = source.index('<h2 id="studies">')
    return source[:start]+browse_studies(study_records())+source[source.index('<h2>', start):]
