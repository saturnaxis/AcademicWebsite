"""Offline dialog smoke test; no network navigation or asset loading required."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
from browser_support import open_folds, chromium_options, verify_closed, start_trace, finish_trace, strip_local_scripts
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 for cat in ('teaching/dashboard','research','games'):
  page=b.new_page(viewport={'width':390,'height':800});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  start_trace(page)
  try:
   page.set_content(strip_local_scripts((ROOT/f'_site/{cat}/index.html').read_text()))
   page.add_style_tag(content=(ROOT/'css/site.css').read_text());page.add_script_tag(content=(ROOT/'js/site.js').read_text())
   open_folds(page,390)
   for proj in [x for x in json.loads((ROOT/'data/projects.json').read_text()) if x['category'] in (('education','games') if cat=='teaching/dashboard' else (cat,))]:
    opener=page.locator(f'button[data-project-detail="{proj["id"]}"]').first;opener.click()
    assert page.locator('#project-dialog').evaluate('(x)=>x.open'),proj['id']
    assert page.locator('#project-title').inner_text()==proj['title'],proj['id']
    assert page.locator('#project-launch').get_attribute('href')==(proj['homepage'] or proj['repo']),proj['id']
    assert proj['title'] in page.locator('#project-launch').get_attribute('aria-label')
    assert page.locator('#project-launch').get_attribute('aria-label')!=page.locator('#project-repo').get_attribute('aria-label')
    assert page.locator('#project-repo').is_visible()==bool(proj['homepage']),proj['id']
    assert page.locator('#project-category-link').get_attribute('href')==(('../../teaching/' if proj['category']=='education' else '../../games/') if cat=='teaching/dashboard' else '../'+cat+'/'),proj['id']
    page.keyboard.press('Escape')
    verify_closed(page, page.locator("#project-dialog"), opener, f"{cat} {proj['id']}")
   assert not errors,errors
  except BaseException:
   finish_trace(page,f"catalog-{cat}",True);raise
  else:
   finish_trace(page,f"catalog-{cat}")
  page.close()
 b.close();print('PASS: all catalog dialogs, launch URLs, repository visibility, category links, Escape and focus restoration')
