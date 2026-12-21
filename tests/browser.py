"""Optional local browser smoke test; requires playwright and Chromium."""
import os, json
from pathlib import Path
projects=json.loads((Path(__file__).resolve().parents[1]/"data/projects.json").read_text())
from playwright.sync_api import sync_playwright
from browser_support import chromium_options
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options());page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 base=os.getenv('TEST_URL','http://127.0.0.1:8089/')
 for width in (1440,768,390):
  page.set_viewport_size({'width':width,'height':900});page.goto(base)
  for cat in ('teaching','research','games'):
   count=sum(p['category']==('education' if cat=='teaching' else cat) for p in projects)
   page.goto(base);page.locator('.category.'+('education' if cat=='teaching' else cat)).click();assert page.locator('.project-card:visible').count()==count
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   opener=page.locator('.project-card h3 button').first;opener.click();assert page.locator('#project-dialog').evaluate('(x)=>x.open');assert page.locator('#project-launch').get_attribute('target')=='_blank';assert page.locator('#project-image').is_visible();assert page.locator('#project-category-link').get_attribute('href')=='../'+cat+'/';page.keyboard.press('Escape');assert opener.evaluate('(x)=>x===document.activeElement')
   page.locator('#search').fill('zz-no-results');assert page.locator('#empty').is_visible()
  for route in ('','about/','publications/'):
   page.goto(base+route);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.locator('nav [data-contact]').click();assert page.locator('#contact-dialog').evaluate('(x)=>x.open');page.keyboard.press('Escape')
 page.goto(base+'contact-me/');page.wait_for_url('**/#contact');assert page.locator('#contact-dialog').evaluate('(x)=>x.open')
 assert not errors,errors
 b.close();print('PASS: six pages, three viewport widths, category links, search, dialogs, external target, legacy contact, no JS errors')
