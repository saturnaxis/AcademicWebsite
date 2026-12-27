"""Verify theme behavior on every page, using offline browser fixtures."""
from design_contract import MIN_TARGET_PX, VIEWPORTS as DESIGN_VIEWPORTS, THEMES, RESEARCH_BODY_PX, research_columns
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from browser_support import choose_theme, chromium_options, verify_closed, verify_home_artwork, strip_local_scripts, open_menu
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 for name in ('home','teaching','research','games','publications','about','teaching/dashboard'):
  path=ROOT/'_site'/('index.html' if name=='home' else name+'/index.html')
  html=strip_local_scripts(path.read_text())
  for width,height in DESIGN_VIEWPORTS:
   page=b.new_page(viewport={'width':width,'height':height},color_scheme='dark')
   page.route('**/*',lambda route:route.abort())
   page.set_content(html);page.add_style_tag(content=(ROOT/'css/site.css').read_text());page.add_script_tag(content=(ROOT/'js/site.js').read_text())
   select=page.locator('#theme-toggle');expect(select).to_have_attribute('data-preference','system')
   for theme in ('dark','light'):
    choose_theme(page,theme);expect(page.locator('html')).to_have_attribute('data-theme',theme)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(name,width,theme)
    links=page.locator('.header nav a');assert links.count()==6; phone=open_menu(page); menu=page.locator('#menu-toggle')
    contact=page.locator('.header [data-contact]');brand=page.locator('.brand')
    rects=[x.bounding_box() for x in [brand,contact,select,*links.all()]]
    assert all(r['width']>=MIN_TARGET_PX and r['height']>=MIN_TARGET_PX and r['x']>=0 and r['x']+r['width']<=width+.5 for r in rects),rects
    assert (max(r['y'] for r in rects)<min(r['y']+r['height'] for r in rects) if width>1100 else max(r['y']+r['height'] for r in rects[:3])<=min(r['y'] for r in rects[3:])),rects
    assert abs(rects[1]['y']-rects[2]['y'])<1
    assert len(set(round(r['y']) for r in rects[3:]))==(2 if width<=600 else 1)
    if width>1100: assert max(r["x"]+r["width"] for r in rects[3:])<=rects[1]["x"] and rects[1]["x"]<rects[2]["x"]
    expect(page.locator(".category-nav")).to_have_count(0)
    brand.focus()
    for target in ([*links.all(),contact,select] if width>1100 else [*[menu]*phone,contact,select,*links.all()]):
     page.keyboard.press('Tab');expect(target).to_be_focused()
    contact.focus();page.keyboard.press('Enter');expect(page.locator('#contact-dialog')).to_be_visible();expect(page.locator('#contact-dialog [data-close]')).to_be_focused();page.keyboard.press('Escape');verify_closed(page,page.locator('#contact-dialog'),contact,f'{name} {width} {theme}')
    if name=='home':
     verify_home_artwork(page, theme)
    page.locator('[data-contact]').first.click();expect(page.locator('#contact-dialog')).to_be_visible();page.keyboard.press('Escape');expect(page.locator('#contact-dialog')).not_to_be_visible()
   choose_theme(page,'system');page.emulate_media(color_scheme='light');expect(page.locator('html')).to_have_attribute('data-theme','light');page.emulate_media(color_scheme='dark');expect(page.locator('html')).to_have_attribute('data-theme','dark');page.close()
  print('PASS',name,'both themes, four viewports',flush=True)
 b.close()
