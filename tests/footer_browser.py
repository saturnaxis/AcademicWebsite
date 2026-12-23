"""Verify theme behavior on every page, using offline browser fixtures."""
from design_contract import MIN_TARGET_PX, VIEWPORTS as DESIGN_VIEWPORTS, THEMES, RESEARCH_BODY_PX, research_columns
from pathlib import Path
import re
from playwright.sync_api import sync_playwright, expect
from browser_support import choose_theme, chromium_options, verify_closed
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 for name in ('home','teaching','research','games','publications','about','teaching/dashboard'):
  path=ROOT/'_site'/('index.html' if name=='home' else name+'/index.html')
  html=re.sub(r'<script defer src="[^\"]+"></script>','',path.read_text())
  for width,height in DESIGN_VIEWPORTS:
   page=b.new_page(viewport={'width':width,'height':height},color_scheme='dark')
   page.route('**/*',lambda route:route.abort())
   page.set_content(html);page.add_style_tag(content=(ROOT/'css/site.css').read_text());page.add_script_tag(content=(ROOT/'js/site.js').read_text())
   select=page.locator('#theme-toggle');expect(select).to_have_attribute('data-preference','system')
   for theme in ('dark','light'):
    choose_theme(page,theme);expect(page.locator('html')).to_have_attribute('data-theme',theme)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(name,width,theme)
    footer=page.locator('footer');expect(footer.get_by_role('link',name='GitHub')).to_have_attribute('href','https://github.com/saturnaxis')
    assert footer.locator('.footer-social a').count()==1
    if width>900:
     utilities=footer.locator('.footer-utilities').bounding_box();social=footer.locator('.footer-social').bounding_box();inner=footer.locator('.footer-inner').bounding_box()
     assert abs(utilities['y']-social['y'])<1 and abs(social['x']+social['width']-inner['x']-inner['width'])<1,(name,width,theme)
     assert abs(utilities['x']+utilities['width']/2-inner['x']-inner['width']/2)<1,(name,width,theme)
     assert len({round(t.bounding_box()['y']) for t in footer.locator('.footer-utilities a,.footer-utilities button').all()})==1
    for target in footer.locator('a:visible,button:visible').all():
     r=target.bounding_box();assert r['width']>=MIN_TARGET_PX and r['height']>=MIN_TARGET_PX and r['x']>=0 and r['x']+r['width']<=width+.5,(name,width,theme,r)
    credits=footer.locator('#artwork-credits'); summary=credits.locator('summary'); summary.focus(); page.keyboard.press('Enter'); expect(credits).to_have_attribute('open',''); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'); page.keyboard.press('Enter'); assert credits.get_attribute('open') is None
    for key in ('contact','privacy'):
     opener=footer.locator('[data-'+key+']');dialog=page.locator('#'+key+'-dialog');opener.focus();expect(opener).to_be_focused();page.keyboard.press('Enter');expect(dialog).to_be_visible();page.keyboard.press('Escape');verify_closed(page,dialog,opener,name)
   choose_theme(page,'system');page.emulate_media(color_scheme='light');expect(page.locator('html')).to_have_attribute('data-theme','light');page.emulate_media(color_scheme='dark');expect(page.locator('html')).to_have_attribute('data-theme','dark');page.close()
  print('PASS',name,'both themes, four viewports',flush=True)
 b.close()
