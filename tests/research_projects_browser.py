import sys,re,json,base64,mimetypes
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path[:0]=[str(R),str(R/'tests')]
from browser_support import chromium_options,choose_theme
from http_browser import RESEARCH,check_research
from playwright.sync_api import sync_playwright,expect
from bs4 import BeautifulSoup
from urllib.parse import urljoin
S=R/'_site'
def load(page,route,d3=False):
 f=S/route/'index.html'; soup=BeautifulSoup(f.read_text(),'html.parser')
 for s in soup.select('script[src]'):s.decompose()
 for im in soup.select('img[src]'):
  path=(f.parent/im['src']).resolve()
  if path.is_file():im['src']='data:'+mimetypes.guess_type(path)[0]+';base64,'+base64.b64encode(path.read_bytes()).decode()
 page.set_content(str(soup));page.add_style_tag(content=(R/'css/site.css').read_text());page.add_script_tag(content=(R/'js/site.js').read_text())
 if route=='research':
  if d3:page.add_script_tag(content=(R/'js/vendor/d3.min.js').read_text())
  page.add_script_tag(content=(R/'js/leo.js').read_text())
errjs='''es=>Math.max(0,...es.map(e=>{let m=e.getScreenCTM(),a=document.querySelector('button[data-paper="'+e.dataset.paper+'"]' ).getBoundingClientRect(),b=document.querySelector('button[data-topic="'+e.dataset.topic+'"]' ).getBoundingClientRect();return Math.max(...[[a,'1'],[b,'2']].map(([r,i])=>{let p=new DOMPoint(+e.getAttribute('x'+i),+e.getAttribute('y'+i)).matrixTransform(m);return Math.hypot(p.x-r.x-r.width/2,p.y-r.y-r.height/2)}))}))'''
contrast='''es=>es.map(e=>{let s=getComputedStyle(e),bg=e.parentElement;while(bg&&getComputedStyle(bg).backgroundColor==='rgba(0, 0, 0, 0)')bg=bg.parentElement;let lum=c=>{let v=c.match(/[\\d.]+/g).slice(0,3).map(x=>+x/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]};let a=lum(s.stroke),b=lum(getComputedStyle(bg).backgroundColor);return [(Math.max(a,b)+.05)/(Math.min(a,b)+.05),parseFloat(s.strokeWidth),s.strokeOpacity]})'''
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options());page=b.new_page(viewport={'width':390,'height':900});page.route('**/*',lambda r:r.abort());load(page,'research',True)
 for t in ['light','dark']:
  choose_theme(page,t)
  for op in page.locator('.project-card h3 [data-project-detail]').all():
   op.focus();page.keyboard.press('Enter');expect(page.locator('#project-dialog')).to_be_visible();page.keyboard.press('Escape');expect(op).to_be_focused();print('PROJECT PASS',t,op.get_attribute('data-project-detail'),flush=True)
  data=page.locator('#leo-data').evaluate('e=>JSON.parse(e.textContent)');star=next(s for s in data['stars'] if s['theme']=='exomoons');page.locator('[data-leo-select="'+star['id']+'"]').click();expect(page.locator('#leo-topic-content .scientific-postcard')).to_have_count(3);op=page.locator('#leo-topic-content [data-paper-detail]').first;op.focus();page.keyboard.press('Enter');expect(page.locator('#paper-dialog')).to_be_visible();page.keyboard.press('Escape');expect(op).to_be_focused();print('CONSTELLATION PASS',t,flush=True)
 b.close()
