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
errjs='''es=>Math.max(0,...es.map(e=>{let m=e.getScreenCTM(),a=document.querySelector('button[data-paper="'+e.dataset.paper+'"]' ).getBoundingClientRect(),b=document.querySelector('button[data-topic="'+e.dataset.topic+'"]' ).getBoundingClientRect();return Math.max(...[[a,'1'],[b,'2']].map(([r,i])=>{let p=new DOMPoint(+e.getAttribute('x'+i),+e.getAttribute('y'+i)).matrixTransform(m);return Math.hypot(p.x-(i==='1'?r.right:r.left),p.y-r.y-r.height/2)}))}))'''
contrast='''es=>es.map(e=>{let s=getComputedStyle(e),bg=e.parentElement;while(bg&&getComputedStyle(bg).backgroundColor==='rgba(0, 0, 0, 0)')bg=bg.parentElement;let lum=c=>{let v=c.match(/[\\d.]+/g).slice(0,3).map(x=>+x/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]};let a=lum(s.stroke),b=lum(getComputedStyle(bg).backgroundColor);return [(Math.max(a,b)+.05)/(Math.min(a,b)+.05),parseFloat(s.strokeWidth),s.strokeOpacity]})'''
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options());page=b.new_page(viewport={'width':1440,'height':900});page.route('**/*',lambda r:r.abort());page.set_default_timeout(3000)
 for w in [1440,768,390,320]:
  page.set_viewport_size({'width':w,'height':900})
  for d3 in [False,True]:
   page.close();page=b.new_page(viewport={'width':w,'height':900});page.route('**/*',lambda r:r.abort());load(page,'research',d3)
   for t in ['light','dark']:
    choose_theme(page,t);page.locator('[data-mode=constellation]').click();data=page.locator('#leo-data').evaluate('e=>JSON.parse(e.textContent)');center=next(s for s in data['stars'] if s['role']=='center');sel=page.locator('[data-leo-select="'+center['id']+'"]');sel.focus();sel.hover();sel.click();assert page.locator('#leo-visualization text').evaluate_all('es=>es.filter(e=>e.textContent==="Regulus"&&getComputedStyle(e).visibility==="visible").length')==1
    assert page.locator('.project-card[data-category=research]').count()==8
    assert page.locator('.research-intro img').evaluate('e=>e.complete&&e.naturalWidth>0')
    for mode in ['network','evolution']:
     page.locator('[data-mode='+mode+']').click();page.locator('#leo-year').select_option('all');page.locator('#leo-mode-graph [data-paper]').first.click();op=page.locator('#leo-publication-details [data-paper-detail]');op.focus();page.keyboard.press('Enter');expect(page.locator('#paper-dialog')).to_be_visible();page.keyboard.press('Escape');expect(op).to_be_focused()
     if mode=='network':
      edges=page.locator('.leo-mode-edge');cs=edges.evaluate_all(contrast);assert all(c[0]>=3 and c[2]=='1' for c in cs),cs;assert page.locator('.leo-mode-edge.leo-related').first.evaluate('e=>parseFloat(getComputedStyle(e).strokeWidth)')==3
      page.set_viewport_size({'width':w+20,'height':900});page.wait_for_timeout(100);assert edges.evaluate_all(errjs)<=4;page.set_viewport_size({'width':w,'height':900})
     page.locator('#leo-year').select_option(index=1);page.wait_for_timeout(100)
     if mode=='network':assert edges.evaluate_all(errjs)<=4
     else:assert page.locator('.leo-time-years strong').evaluate_all('es=>es.every(e=>e.textContent===document.querySelector("#leo-year").value)')
     assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    print('MODE PASS',w,d3,t,cs,flush=True)
  for ident in RESEARCH:
   page.close();page=b.new_page(viewport={'width':w,'height':900});page.route('**/*',lambda r:r.abort());load(page,'research/'+ident)
   for t in ['light','dark']:
    choose_theme(page,t);check_research(page,'https://academicwebsite.test/AcademicWebsite/','research/'+ident+'/',t);print('LEAF PASS',w,ident,t,flush=True)
 b.close()
