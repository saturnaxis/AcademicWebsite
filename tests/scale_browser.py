"""Long private study lists: search, filters, shared addresses, themes and speed.

    python tests/scale_browser.py [50 100 200]

Sample studies are written only to a temporary copy of the site and are never published.
"""
import json
import mimetypes
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from statistics import median
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT/'tests')]
from playwright.sync_api import expect, sync_playwright
from browser_support import chromium_options, verify_target
from postcard_fixtures import video, words

BASE = 'https://academicwebsite.test/'
SIZES = (50, 100, 200)
SEARCH_MS = 100       # longest typical wait after one typed letter
SURNAMES = ('Abadi', 'Brand', 'Castillo', 'Dvorák', 'Eriksson')

def sample_records(size):
    """The published studies followed by sample studies. Every sample is an exomoon study; every other one has a second theme."""
    records = json.loads((ROOT/'data/publications.json').read_text())
    base = next(r for r in records if r['figure'] is None and 'video' not in r and 'simulation' not in r)
    for number in range(1, size-len(records)+1):
        record = json.loads(json.dumps(base))
        record.update(id=f'sample-{number}', title=f'Sample publication {number:03d}', year=1995+number % 30,
                      authors=[f'Sample {SURNAMES[number % 5]}', 'Billy Quarles'], themes=['exomoons']+(['circumstellar-planets'] if number % 2 else []),
                      arxiv=f'9901.{number:05d}', citation=dict(base['citation'], page=str(number)),
                      links={'publication': f'https://doi.org/10.1234/sample.{number}'},
                      story=dict(headline=f'Sample study {number:03d} '+words(6), overview=words(80), finding=words(35)))
        if number % 4 == 0: record['video'] = video()
        records.append(record)
    return records

def build(size, folder):
    copy = Path(folder)/str(size)
    shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('_site', '__pycache__', 'test-results', '.git'))
    records = sample_records(size)
    (copy/'data/publications.json').write_text(json.dumps(records, ensure_ascii=False))
    subprocess.run([sys.executable, 'scripts/build.py'], cwd=copy, check=True, stdout=subprocess.DEVNULL)
    return copy/'_site', records

def serve(context, site):
    def route(r):
        parts = urlsplit(r.request.url)
        path = site/unquote(parts.path.lstrip('/'))
        if path.is_dir(): path /= 'index.html'
        if parts.netloc == urlsplit(BASE).netloc and path.is_file():
            r.fulfill(body=path.read_bytes(), content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream')
        else: r.abort()
    context.route('**/*', route)

def wait_after_typing(page, text):
    """Milliseconds from a typed letter to the next drawn frame, for each letter."""
    return page.evaluate('''async text => {
      const field = document.querySelector('#study-search'), times = [];
      for (let n = 1; n <= text.length; n++) {
        const start = performance.now();
        field.value = text.slice(0, n); field.dispatchEvent(new Event('input', {bubbles: true}));
        document.body.offsetHeight; times.push(performance.now() - start);
        await new Promise(requestAnimationFrame);
      }
      return times;
    }''', text)

def check_theme(page, records, width):
    moons = [r for r in records if 'exomoons' in r['themes']]
    address, card = BASE+'research/exomoons/', lambda r: page.locator('#paper-'+r['id'])
    page.goto(address, wait_until='load')
    loaded = page.evaluate('performance.getEntriesByType("navigation")[0].loadEventEnd')
    cards, entries, count = page.locator('.theme-postcards > article:visible'), page.locator('.study-index li:visible'), page.locator('#study-count')
    search, films = page.get_by_role('searchbox', name='Search titles and authors'), page.get_by_role('checkbox', name='Has video')
    expect(count).to_have_text(f'{len(moons)} studies'); expect(cards).to_have_count(len(moons)); expect(entries).to_have_count(len(moons))
    assert page.evaluate('new Set([...document.querySelectorAll("[id]")].map(e=>e.id)).size===document.querySelectorAll("[id]").length'), 'duplicate id'
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), 'overflow'
    verify_target(page, search, width, 'study search')
    last = moons[-1]
    wait = median(wait_after_typing(page, 'publication '+last['title'].split()[-1]))
    expect(cards).to_have_count(1); expect(entries).to_have_count(1); expect(card(last)).to_be_visible()
    assert wait < SEARCH_MS, f'{wait:.0f} ms after each letter'
    search.fill('dvorak'); expect(cards).to_have_count(sum('Dvorák' in ' '.join(r['authors']) for r in moons))
    films.check(); both = [r for r in moons if 'video' in r and 'Dvorák' in ' '.join(r['authors'])]; expect(cards).to_have_count(len(both))
    search.fill(''); expect(cards).to_have_count(sum('video' in r or 'simulation' in r for r in moons)); films.uncheck()
    # A shared address reaches the last study, also while the list is filtered.
    for prepare in (lambda: page.goto(BASE+'about/'), lambda: search.fill('zz-no-match')):
        prepare()
        if page.url.endswith('/about/'): page.goto(address+'#paper-'+last['id'], wait_until='load')
        else: page.evaluate('h=>{location.hash="";location.hash=h}', '#paper-'+last['id'])
        expect(card(last)).to_be_focused(); expect(card(last)).to_be_in_viewport()
    return loaded, wait

def check_second_theme(page, records):
    """A study with two themes has its own complete card on both pages."""
    stars = [r for r in records if 'circumstellar-planets' in r['themes']]
    page.goto(BASE+'research/circumstellar-planets/', wait_until='load')
    expect(page.locator('.theme-postcards > article')).to_have_count(len(stars))
    assert page.locator('.theme-postcards > article').evaluate_all('a=>a.map(e=>e.id)') == ['paper-'+r['id'] for r in sorted_as_shown(page, stars)]

def sorted_as_shown(page, records):
    order = page.locator('.study-index a').evaluate_all('a=>a.map(e=>e.hash.slice(7))')
    return sorted(records, key=lambda r: order.index(r['id']))

def check_constellation(page, records):
    page.goto(BASE+'research/', wait_until='load')
    loaded = page.evaluate('performance.getEntriesByType("navigation")[0].loadEventEnd')
    explorer = page.locator('#research-explorer'); explorer.locator('summary').click()
    topic, status = page.get_by_role('combobox', name='Research topic', exact=True), page.locator('#explorer-status')
    moons = sum('exomoons' in r['themes'] for r in records)
    for name in ('Research through time', 'Connected research'):
        for choice, count in (('exomoons', moons), ('all', len(records))):
            page.get_by_role('button', name=name, exact=True).click(); topic.select_option(choice)
            expect(status).to_have_text(f'Showing {count} of {len(records)} selected papers.')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), (name, choice, 'overflow')
    return loaded

def main(sizes):
    with tempfile.TemporaryDirectory() as folder, sync_playwright() as p:
        browser = p.chromium.launch(**chromium_options())
        for size in sizes:
            site, records = build(size, folder)
            kilobytes = (site/'research/exomoons/index.html').stat().st_size/1024
            for width, height in ((1440, 900), (390, 844)):
                context = browser.new_context(viewport={'width': width, 'height': height}, reduced_motion='reduce'); serve(context, site)
                page = context.new_page(); errors = []; page.on('pageerror', lambda e: errors.append(str(e)))
                loaded, wait = check_theme(page, records, width)
                check_second_theme(page, records); research = check_constellation(page, records)
                assert not errors, errors
                print(f'PASS {size} studies at {width}px: theme page {kilobytes:.0f} KB, loaded in {loaded:.0f} ms, {wait:.1f} ms per typed letter; Research loaded in {research:.0f} ms', flush=True)
                context.close()
        browser.close()

if __name__ == '__main__':
    main([int(v) for v in sys.argv[1:]] or SIZES)
