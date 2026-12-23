"""Offline generated-page checks for the wider Research architecture."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tests'))
from browser_support import chromium_options, verify_research_navigation
from playwright.sync_api import sync_playwright,expect
from bs4 import BeautifulSoup
import json
THEMES=[(r['id'],r['title']) for r in json.loads((ROOT/'data/research.json').read_text()) if 'children' not in r]

def load(page,route):
    soup=BeautifulSoup((ROOT/'_site'/route/'index.html').read_text(),'html.parser')
    for s in soup.select('script[src]'): s.decompose()
    page.set_content(str(soup));page.add_style_tag(content=(ROOT/'css/site.css').read_text())
    page.add_script_tag(content=(ROOT/'js/site.js').read_text())
    if route=='research': page.add_script_tag(content=(ROOT/'js/leo.js').read_text())

with sync_playwright() as p:
    b=p.chromium.launch(**chromium_options())
    for w in (1440,768,390,320):
        page=b.new_page(viewport={'width':w,'height':900});page.route('**/*',lambda r:r.abort());load(page,'research')
        for theme in ('light','dark'):
            page.evaluate('window.scrollTo({top:0,behavior:"instant"})')
            page.evaluate('t=>document.documentElement.dataset.theme=t',theme)
            nav=page.locator('#research-themes');main=page.locator('.research-main');assert nav.locator('nav[aria-label="Research themes"] a').count()==7;assert nav.locator('nav[aria-label="Research sections"] a').count()==2
            assert nav.bounding_box()['y']<=page.locator('#leo-visualization').bounding_box()['y']
            assert page.locator('.research-layout').bounding_box()['width']>=w*.89
            assert float(main.evaluate('e=>parseFloat(getComputedStyle(e).fontSize)'))>=18
            verify_research_navigation(page,w,THEMES)
            if w==1440:
                assert nav.bounding_box()['x']<main.bounding_box()['x'];assert main.bounding_box()['width']>900
                assert nav.evaluate('e=>getComputedStyle(e).position')=='sticky'
            data=page.locator('#leo-data').evaluate('e=>JSON.parse(e.textContent)');star=next(s for s in data['stars'] if s['theme']=='exomoons');page.locator('[data-leo-select="'+star['id']+'"]').click()
            cards=page.locator('#leo-topic-content .scientific-postcard');expect(cards).to_have_count(3)
            for c in cards.all():
                h=c.locator('.postcard-result :is(h4,h5,h6)').bounding_box();t=c.locator('.postcard-result p').bounding_box();assert 0<=t['y']-h['y']-h['height']<=8
            if w==1440:
                assert abs(cards.nth(0).bounding_box()['y']-cards.nth(1).bounding_box()['y'])<2
                assert page.locator('.research-context').bounding_box()['x']>cards.first.bounding_box()['x']
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            print('LAYOUT PASS',w,theme,flush=True)
        page.close()
    b.close()
