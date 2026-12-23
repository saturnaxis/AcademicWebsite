"""Offline generated-page checks for the wider Research architecture."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tests'))
from browser_support import chromium_options, verify_research_navigation
from design_contract import RESEARCH_SECTIONS, RESEARCH_THEME_COUNT, RESEARCH_BODY_PX, VIEWPORT_WIDTHS, THEMES as DESIGN_THEMES, research_columns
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
    for w in VIEWPORT_WIDTHS:
        page=b.new_page(viewport={'width':w,'height':900});page.route('**/*',lambda r:r.abort());load(page,'research')
        for theme in DESIGN_THEMES:
            page.evaluate('window.scrollTo({top:0,behavior:"instant"})')
            page.evaluate('t=>document.documentElement.dataset.theme=t',theme)
            nav=page.locator('#research-themes');main=page.locator('.research-main');assert nav.locator('nav[aria-label="Research themes"] a').count()==RESEARCH_THEME_COUNT;assert nav.locator('nav[aria-label="Research sections"] a').count()==4
            positions=[page.locator('#'+ident).bounding_box()['y'] for ident in RESEARCH_SECTIONS]
            assert all(a<b for a,b in zip(positions,positions[1:])),positions
            outer=page.locator('.research-layout').bounding_box(); header=page.locator('.header-inner').bounding_box(); inner=main.bounding_box()
            assert abs(outer['x']-header['x'])<=1 and abs(outer['width']-header['width'])<=1, (outer,header)
            assert abs(inner['width']-outer['width'])<=1, (inner,outer)
            assert nav.locator('h3 a').first.evaluate('e=>parseFloat(getComputedStyle(e).fontSize)')>nav.locator('article p').first.evaluate('e=>parseFloat(getComputedStyle(e).fontSize)')
            assert float(main.evaluate('e=>parseFloat(getComputedStyle(e).fontSize)'))>=RESEARCH_BODY_PX
            verify_research_navigation(page,w,THEMES)
            opportunity=page.locator("#research-opportunities")
            assert opportunity.bounding_box()["y"]<page.locator("#research-constellation").bounding_box()["y"]
            from browser_support import verify_target
            for action in opportunity.locator("a,button").all(): verify_target(page,action,w,"Research opportunity")
            opener=opportunity.locator("[data-contact]");opener.click();expect(page.locator("#contact-dialog")).to_be_visible();page.keyboard.press("Escape");expect(opener).to_be_focused()
            assert len(nav.locator('.research-grid').evaluate('e=>getComputedStyle(e).gridTemplateColumns.split(" ")'))==research_columns(w)
            if w==1440:
                assert main.bounding_box()['width']>900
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
