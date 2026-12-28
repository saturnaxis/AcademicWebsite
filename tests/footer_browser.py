"""Verify theme behavior on every page, using offline browser fixtures."""
from design_contract import MIN_TARGET_PX, VIEWPORTS as DESIGN_VIEWPORTS, THEMES, RESEARCH_BODY_PX, research_columns
from pathlib import Path
import json
from playwright.sync_api import sync_playwright, expect
from browser_support import chosen_viewports, choose_theme, chromium_options, verify_closed, strip_local_scripts
ROOT=Path(__file__).resolve().parents[1]
VIEWPORTS_HERE=chosen_viewports()
SOCIAL=json.loads((ROOT/'data/profile.json').read_text())['social']
PROFILES=[label for key,label in (('github','GitHub'),('x','X'),('linkedin','LinkedIn')) if SOCIAL[key]]
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 for name in ('home','teaching','research','games','publications','about','teaching/dashboard'):
  path=ROOT/'_site'/('index.html' if name=='home' else name+'/index.html')
  html=strip_local_scripts(path.read_text())
  for width,height in VIEWPORTS_HERE:
   page=b.new_page(viewport={'width':width,'height':height},color_scheme='dark')
   page.route('**/*',lambda route:route.abort())
   page.set_content(html);page.add_style_tag(content=(ROOT/'css/site.css').read_text());page.add_script_tag(content=(ROOT/'js/site.js').read_text())
   select=page.locator('#theme-toggle');expect(select).to_have_attribute('data-preference','system')
   for theme in ('dark','light'):
    choose_theme(page,theme);expect(page.locator('html')).to_have_attribute('data-theme',theme)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(name,width,theme)
    footer=page.locator('footer');expect(footer.get_by_role('link',name='GitHub')).to_have_attribute('href','https://github.com/saturnaxis')
    expect(footer.locator('.footer-scholarly a')).to_have_text(['ORCID','Google Scholar','SciX library']); expect(footer.locator('.footer-social a')).to_have_text(PROFILES); expect(footer.locator('.footer-pages a')).to_have_text(['Teaching','Research','Publications','Games','About','CV'])
    if width>1000:
     pages,utilities,scholarly,social,inner=(footer.locator('.footer-'+name).bounding_box() for name in ('pages','utilities','scholarly','social','inner'))
     # Two rows: links at the left, profiles at the right; the text of the outer links ends with the column.
     for left,right in ((pages,scholarly),(utilities,social)): assert abs(left['y']-right['y'])<1 and abs(right['x']+right['width']-8-inner['x']-inner['width'])<1 and abs(left['x']+8-inner['x'])<1,(name,width,theme)
     assert abs(utilities['x']-pages['x'])<1 and utilities['y']>=pages['y']+pages['height'],(name,width,theme)
     for group in ('.footer-pages a','.footer-scholarly a','.footer-social a','.footer-utilities :is(a,button)'): assert len({round(t.bounding_box()['y']) for t in footer.locator(group).all()})==1,(name,width,group)
    for target in footer.locator('a:visible,button:visible').all():
     r=target.bounding_box();assert r['width']>=MIN_TARGET_PX and r['height']>=MIN_TARGET_PX and r['x']>=0 and r['x']+r['width']<=width+.5,(name,width,theme,r)
    credits=footer.locator('#artwork-credits'); summary=credits.locator('summary'); summary.focus(); page.keyboard.press('Enter'); expect(credits).to_have_attribute('open',''); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'); page.keyboard.press('Enter'); assert credits.get_attribute('open') is None
    for key in ('contact','privacy'):
     opener=footer.locator('[data-'+key+']');dialog=page.locator('#'+key+'-dialog');opener.focus();expect(opener).to_be_focused();page.keyboard.press('Enter');expect(dialog).to_be_visible();page.keyboard.press('Escape');verify_closed(page,dialog,opener,name)
   choose_theme(page,'system');page.emulate_media(color_scheme='light');expect(page.locator('html')).to_have_attribute('data-theme','light');page.emulate_media(color_scheme='dark');expect(page.locator('html')).to_have_attribute('data-theme','dark');page.close()
  print('PASS',name,'both themes',*(w for w,_ in VIEWPORTS_HERE),flush=True)
 b.close()
