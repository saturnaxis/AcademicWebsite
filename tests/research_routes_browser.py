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
 b=p.chromium.launch(**chromium_options())
 for route in ['research']+['research/'+i for i in RESEARCH]:
  page=b.new_page(viewport={'width':1440,'height':900});page.route('**/*',lambda r:r.abort());load(page,route)
  for w in [1440,768,390,320]:
   page.set_viewport_size({'width':w,'height':900})
   for t in ['light','dark']:
    page.evaluate('t=>document.documentElement.dataset.theme=t',t);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert page.locator('.scientific-postcard img').count()==0;print('ROUTE PASS',route,w,t,flush=True)
  page.close()
 b.close()
