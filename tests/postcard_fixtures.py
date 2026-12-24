"""Private postcard layout and media cases. Never published; approved site artwork stands in for figures."""
import copy
import json
from pathlib import Path
from playwright.sync_api import expect
from browser_support import choose_theme, verify_citation_popup, verify_closed, verify_media_popups, verify_open, verify_story_postcard
from design_contract import THEMES
from scripts.content import postcard

ROOT = Path(__file__).resolve().parents[1]
PLAYER = 'https://www.youtube.com/embed/fixture-001?rel=0&start=75'
WATCH = 'https://www.youtube.com/watch?v=fixture-001&t=75s'
CASES = (  # name, figure, video
    ('text-only', None, False),
    ('wide-figure', 'kepler16-light.webp', False),
    ('tall-figure', 'wizard-portrait.webp', False),
    ('several-figures', 'kepler16-light.webp', False),
    ('video-only', None, True),
    ('figure-video', 'kepler16-light.webp', True),
)

def words(count):
    line = 'the layout keeps every word readable at each approved screen size without hiding or shrinking any part of the study '
    return ' '.join((line*5).split()[:count])

def video():
    return dict(youtube_id='fixture-001', title='Fixture video '+words(12), creator='Fixture creator', kind='simulation',
                source='authors', description=words(30), start=75, captions='available',
                review_evidence='Layout fixture only', review_date='2026-12-23')

def records():
    base = json.loads((ROOT/'data/publications.json').read_text())[0]
    for name, image, with_video in CASES:
        record = copy.deepcopy(base)
        record.update(id='fixture-'+name, title='A deliberately long publication title: '+words(35)+' near α Centauri AB', figure=None,
                      story=dict(headline='Fixture headline '+words(12), overview=words(90), finding=words(45)))
        record['links'].update(software='https://github.com/example/code', audio='https://example.org/audio')
        record.pop('video', None)
        record.pop('simulation', None)
        record.pop('gallery', None)
        if image:
            record['figure'] = dict(path='assets/images/'+image, alt='Fixture artwork', caption=words(50), credit='Fixture',
                                    source_url='https://example.org/paper', source_figure='Fixture', license='Fixture', license_url=None,
                                    permission_status='approved', modifications='None', review_evidence='Layout fixture only', review_date='2026-12-23')
        if name == 'several-figures':
            record['gallery'] = [dict(record['figure'], path='assets/images/'+path, alt='Fixture '+path, caption=words(count)) for path, count in (('wizard-portrait.webp', 30), ('kepler16-dark.webp', 40))]
        if with_video:
            record['video'] = video()
        yield record

def insert(page, markup):
    page.locator('.featured-research-studies').evaluate('(e,html)=>e.insertAdjacentHTML("beforeend",html)', markup)

def check_layouts(page, width, inline):
    """Every case in both themes, before any popup is opened."""
    for record in records():
        insert(page, inline(postcard(record, '../')))
        card = page.locator('#paper-'+record['id'])
        for theme in THEMES:
            choose_theme(page, theme)
            columns = verify_story_postcard(card, record)
            if width in (1440, 390, 320):
                assert columns == (width == 1440), (record['id'], width, 'columns')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (record['id'], width, 'overflow')

def check_popups(page, requests, width):
    """No contact before a video is opened, one request with no second click after it, and a usable link when it is blocked."""
    external = lambda: [u for u in requests if 'youtube' in u or 'ytimg' in u or 'google' in u]
    assert not external(), external()
    verify_citation_popup(page, page.locator('#paper-fixture-text-only'), next(records()))
    for record in records():
        card = page.locator('#paper-'+record['id'])
        before = len(external())
        verify_media_popups(page, card, record, youtube=True)
        assert external()[before:] == ([PLAYER] if 'video' in record else []), external()

def check_nested_popups(page):
    """Popups also open from the details dialog and return to it."""
    record = next(r for r in records() if r['id'] == 'fixture-video-only')
    insert(page, f'<template id="paper-detail-fixture-dialog">{postcard(record, "../", anchor=False)}</template><button type="button" data-paper-detail="fixture-dialog">Fixture details</button>')
    opener = page.locator('[data-paper-detail="fixture-dialog"]')
    details = page.locator('#paper-dialog')
    verify_open(page, details, opener, 'details')
    verify_media_popups(page, details.locator('.scientific-postcard'), record, youtube=True)
    expect(details).to_be_visible()
    watch, popup = details.locator('a[data-media-open=video]'), page.locator('#video-dialog')
    verify_open(page, popup, watch, 'nested video')
    popup.locator('[data-close]').click()
    verify_closed(page, popup, watch, 'nested video')
    page.keyboard.press('Escape')
    verify_closed(page, details, opener, 'details')

def check_without_script(browser, html, css):
    """Ordinary links carry the figure and video, and the credit stays on the page."""
    page = browser.new_page(viewport={'width': 390, 'height': 844}, java_script_enabled=False)
    try:
        # Serve the document directly: injecting it would itself need scripting.
        address = 'https://academicwebsite.test/research/'
        cards = ''.join(postcard(r, '../') for r in records())
        document = html.replace('</main>', cards+'</main>', 1).replace('</head>', f'<style>{css}</style></head>', 1)
        page.route('**/*', lambda route: route.fulfill(content_type='text/html', body=document) if route.request.url == address else route.abort())
        page.goto(address, wait_until='domcontentloaded')
        for record in records():
            card = page.locator('#paper-'+record['id'])
            expect(card.locator('iframe,img,video')).to_have_count(0)
            expect(card.get_by_role('link', name='Cite')).to_have_attribute('href', 'https://scixplorer.org/abs/2026ApJ..1007..136B/abstract')
            if record.get('video'):
                expect(card.get_by_role('link', name='YouTube')).to_have_attribute('href', WATCH)
            if record['figure']:
                several = record.get('gallery')
                expect(card.get_by_role('link', name='Figures:' if several else 'Main figure')).to_have_attribute('href', '../'+record['figure']['path'])
                expect(card.locator('.postcard-credit')).to_contain_text('Credit: Fixture')
                for number, figure in enumerate([record['figure'], *several] if several else [], 1):
                    expect(card.locator('.postcard-credit').get_by_role('link', name=f'Figure {number} ')).to_have_attribute('href', '../'+figure['path'])
                expect(card.locator('.postcard-credit')).to_be_visible()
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
