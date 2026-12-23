from browser_support import chromium_options
from playwright.sync_api import sync_playwright
from pathlib import Path
import re
r=Path(__file__).resolve().parents[1]/'_site';html=re.sub(r'<script defer src="[^"]+"></script>','',(r/'research/index.html').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 for d3 in [False,True]:
  for w in [1440,768,390,320]:
   page=b.new_page(viewport={'width':w,'height':900});page.route('**/*',lambda route:route.abort());page.set_content(html);page.add_style_tag(content=(r/'css/site.css').read_text());
   if d3: page.add_script_tag(content=(r/'js/vendor/d3.min.js').read_text())
   page.add_script_tag(content=(r/'js/leo.js').read_text())
   for theme in ['light','dark']:
    page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
    assert page.locator('#leo-visualization text').evaluate_all('(es)=>es.filter(e=>e.textContent==="Regulus"&&getComputedStyle(e).visibility==="visible").length')==1
    page.locator('[data-mode=network]').click();page.wait_for_timeout(100)
    assert page.locator('.leo-mode-edge').count()==5
    err=page.locator('.leo-mode-edge').evaluate_all('''es=>Math.max(...es.map(e=>{let m=e.getScreenCTM(),a=document.querySelector('button[data-paper="'+e.dataset.paper+'"]' ).getBoundingClientRect(),b=document.querySelector('button[data-topic="'+e.dataset.topic+'"]' ).getBoundingClientRect();return Math.max(...[[a,'1'],[b,'2']].map(([r,i])=>{let p=new DOMPoint(+e.getAttribute('x'+i),+e.getAttribute('y'+i)).matrixTransform(m);return Math.hypot(p.x-(i==='1'?r.right:r.left),p.y-r.y-r.height/2)}))}))''')
    assert err<=4,err
    assert page.locator('.leo-mode-edge').first.evaluate('e=>parseFloat(getComputedStyle(e).strokeWidth)')==2
    page.locator('[data-mode=evolution]').click();page.locator('#leo-year').select_option(index=1)
    assert page.locator('.leo-time-years strong').evaluate_all('es=>es.every(e=>e.textContent===document.querySelector("#leo-year").value)')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.locator('#leo-year').select_option('all');page.locator('[data-mode=constellation]').click();print(d3,w,theme,round(err,3),flush=True)
   page.close()
 b.close()
