"""Verify theme behavior on every page, using offline browser fixtures."""
from pathlib import Path
import re
from playwright.sync_api import sync_playwright, expect
from browser_support import choose_theme, chromium_options
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 for name in ('home','teaching','research','games','publications','about','teaching/dashboard'):
  path=ROOT/'_site'/('index.html' if name=='home' else name+'/index.html')
  html=re.sub(r'<script defer src="[^\"]+"></script>','',path.read_text())
  for width,height in ((1440,900),(768,1024),(390,844),(320,568)):
   page=b.new_page(viewport={'width':width,'height':height},color_scheme='dark')
   page.route('**/*',lambda route:route.abort())
   page.set_content(html);page.add_style_tag(content=(ROOT/'css/site.css').read_text());page.add_script_tag(content=(ROOT/'js/site.js').read_text())
   select=page.locator('#theme-toggle');expect(select).to_have_attribute('data-preference','system')
   for theme in ('dark','light'):
    choose_theme(page,theme);expect(page.locator('html')).to_have_attribute('data-theme',theme)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(name,width,theme)
    assert select.bounding_box()['height']>=44
    if name=='home':
     expect(page.locator('[data-art-'+theme+']')).to_be_visible()
     expect(page.locator('[data-art-'+('light' if theme=='dark' else 'dark')+']')).not_to_be_visible()
    page.locator('[data-contact]').first.click();expect(page.locator('#contact-dialog')).to_be_visible();page.keyboard.press('Escape');expect(page.locator('#contact-dialog')).not_to_be_visible()
   choose_theme(page,'system');page.emulate_media(color_scheme='light');expect(page.locator('html')).to_have_attribute('data-theme','light');page.emulate_media(color_scheme='dark');expect(page.locator('html')).to_have_attribute('data-theme','dark');page.close()
  print('PASS',name,'both themes, four viewports',flush=True)
 b.close()
