"""Exercise actual generated homepage postcards in both themes."""
from pathlib import Path
import re
from playwright.sync_api import sync_playwright, expect
from browser_support import chromium_options
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 for width,height in ((1440,900),(768,1024),(390,844),(320,568)):
  page=b.new_page(viewport={'width':width,'height':height})
  page.route('**/*',lambda route:route.abort())
  page.set_content(re.sub(r'<script defer src="[^"]+"></script>','',(ROOT/'_site/index.html').read_text()))
  page.add_style_tag(content=(ROOT/'css/site.css').read_text());page.add_script_tag(content=(ROOT/'js/site.js').read_text())
  for theme in ('light','dark'):
   page.locator('#theme-select').select_option(theme)
   expect(page.locator('html')).to_have_attribute('data-theme',theme)
   cards=page.locator('#recent-activity article');expect(cards).to_have_count(6)
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for card in cards.all():
    r=card.bounding_box();assert r['x']>=0 and r['x']+r['width']<=width+.5
    for a in card.locator('a').all():
     assert a.bounding_box()['height']>=44
     a.focus();expect(a).to_be_focused()
   assert page.locator('#recent-activity [id^=paper-]').count()==4
   assert page.locator('#recent-activity img').count()==0
   print('PASS',width,theme,flush=True)
  page.close()
 b.close()
