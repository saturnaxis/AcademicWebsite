"""Offline dialog smoke test; no network navigation or asset loading required."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for cat in ('education','research','games'):
  page=b.new_page(viewport={'width':390,'height':800});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content((ROOT/f'_site/{cat}/index.html').read_text().replace('<script defer src="../js/site.js"></script>',''))
  page.add_style_tag(content=(ROOT/'css/site.css').read_text());page.add_script_tag(content=(ROOT/'js/site.js').read_text())
  for proj in [x for x in json.loads((ROOT/'data/projects.json').read_text()) if x['category']==cat]:
   opener=page.locator(f'button[data-project-detail="{proj["id"]}"]').first;opener.click()
   assert page.locator('#project-dialog').evaluate('(x)=>x.open'),proj['id']
   assert page.locator('#project-title').inner_text()==proj['title'],proj['id']
   assert page.locator('#project-launch').get_attribute('href')==(proj['homepage'] or proj['repo']),proj['id']
   assert page.locator('#project-repo').is_visible()==bool(proj['homepage']),proj['id']
   assert page.locator('#project-category-link').get_attribute('href')=='../'+cat+'/',proj['id']
   page.keyboard.press('Escape');assert opener.evaluate('(x)=>x===document.activeElement'),proj['id']
  assert not errors,errors
  page.close()
 b.close();print('PASS: all 22 dialogs, launch URLs, repository visibility, category links, Escape and focus restoration')
