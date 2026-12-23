import sys,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tests'))
from playwright.sync_api import sync_playwright,expect
from browser_support import choose_theme,chromium_options, strip_local_scripts, embed_images, verify_story_postcard
from http_browser import RESEARCH,PAPERS,check_research
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 for width in (1440,390,320):
  page=b.new_page(viewport={'width':width,'height':900})
  page.route('**/*',lambda r:r.abort())
  def load(route):
   page.set_content(embed_images(strip_local_scripts(((ROOT/'_site')/route/'index.html').read_text()),(ROOT/'_site')/route/'index.html'));page.add_style_tag(content=(ROOT/'css/site.css').read_text());page.add_script_tag(content=(ROOT/'js/site.js').read_text())
  load('research');page.add_script_tag(content=(ROOT/'js/leo.js').read_text())
  for theme in ('light','dark'):
   choose_theme(page,theme)
   page.locator('[data-mode="constellation"]').click()
   data=page.locator('#leo-data').evaluate('e=>JSON.parse(e.textContent)')
   star=next(s for s in data['stars'] if s['theme']=='exomoons');page.locator('[data-leo-select="'+star['id']+'"]').click()
   expect(page.locator('#leo-topic-content .scientific-postcard')).to_have_count(sum('exomoons' in p['themes'] for p in PAPERS))
   for mode in ('constellation','network','evolution'):
    page.locator('[data-mode="'+mode+'"]').click()
    if mode!='constellation':
     page.locator('#leo-year').select_option('all');page.locator('#leo-mode-graph [data-paper]:visible').first.click();opener=page.locator('#leo-publication-details [data-paper-detail]')
    else: opener=page.locator('#leo-topic-content [data-paper-detail]').first
    opener.click();expect(page.locator('#paper-dialog')).to_be_visible();record=next(r for r in PAPERS if r['id']==opener.get_attribute('data-paper-detail'));verify_story_postcard(page.locator('#paper-dialog .scientific-postcard'),record);page.keyboard.press('Escape');expect(opener).to_be_focused();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   print('PASS research modes',width,theme,flush=True)
  for ident in RESEARCH:
   page.close();page=b.new_page(viewport={'width':width,'height':900});page.route('**/*',lambda r:r.abort())
   load('research/'+ident)
   for theme in ('light','dark'):
    choose_theme(page,theme);check_research(page,'https://academicwebsite.test/AcademicWebsite/','research/'+ident+'/',theme)
   print('PASS theme',width,ident,flush=True)
  page.close()
 b.close()
