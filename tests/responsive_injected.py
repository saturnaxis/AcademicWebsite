"""Offline Chromium layout and interaction checks with local artwork embedded."""
from design_contract import MIN_TARGET_PX, VIEWPORTS as DESIGN_VIEWPORTS, THEMES, RESEARCH_BODY_PX, research_columns
from pathlib import Path
import base64,re,mimetypes,sys
from playwright.sync_api import sync_playwright, expect
from browser_support import chosen_viewports, open_folds, chromium_options, verify_closed, verify_open, start_trace, finish_trace, strip_local_scripts
ROOT=Path(__file__).resolve().parents[1]
VIEWPORTS_HERE=chosen_viewports()
SITE=ROOT/'_site'
sys.path.insert(0,str(ROOT))
from scripts.addresses import load_site
from postcard_fixtures import check_layouts, check_nested_popups, check_popups, check_without_script
def inline(markup):
 return re.sub(r'(src|href)="\.\./(assets/[^"]+)"',lambda m:m[1]+'="'+uri(ROOT/m[2])+'"',markup)
def uri(path):
 return 'data:'+mimetypes.guess_type(path)[0]+';base64,'+base64.b64encode(path.read_bytes()).decode()
def contrast(a,b):
 def lum(h):
  c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
  return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip((.2126,.7152,.0722),c))
 x,y=sorted((lum(a),lum(b)));return (y+.05)/(x+.05)
for color in ('285d91','17695e','65458b','245b8d','4b5d6c','43566c','182c40','665027'):
 assert contrast(color,'ffffff')>=4.5,color
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 descriptions=set()
 for name in ('home','teaching','research','games','publications','about','teaching/dashboard'):
  path=SITE/'index.html' if name=='home' else SITE/name/'index.html'
  html=strip_local_scripts(path.read_text())
  html=re.sub(r'(src|data-fallback)="([^" ]+\.(?:svg|jpg|png|webp))"',lambda m:m[1]+'="'+uri((path.parent/m[2]).resolve())+'"',html)
  css=re.sub(r'\.\./assets/images/[A-Za-z0-9_.-]+',lambda m:uri(ROOT/m[0][3:]),(ROOT/'css/site.css').read_text())
  for width,height in VIEWPORTS_HERE:
   page=b.new_page(viewport={'width':width,'height':height},reduced_motion='reduce');errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   start_trace(page)
   try:
    page.route('**/*',lambda route:route.abort());page.set_content(html);page.add_style_tag(content=css);page.add_script_tag(content=(ROOT/'js/site.js').read_text())
    description=page.locator('meta[name=description]').get_attribute('content');assert description
    if width==1440: assert description not in descriptions;descriptions.add(description)
    # Hidden from search engines exactly while data/site.json says so.
    assert page.locator('meta[name=robots]').evaluate_all('es=>es.map(e=>e.content)')==([] if load_site()['searchable'] else ['noindex, follow'])
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(name,width,'overflow')
    page.keyboard.press('Tab');assert page.locator('.skip').evaluate('(x)=>x===document.activeElement')
    page.keyboard.press('Enter');assert page.locator('#main').evaluate('(x)=>x===document.activeElement')
    open_folds(page,width)
    for order in (("[data-contact]",), ("[data-privacy]",), ("[data-project-detail]",), ("[data-course-detail]",), ("[data-contact]","[data-privacy]","[data-project-detail]"), ("[data-project-detail]","[data-privacy]","[data-contact]")):
     for selector in order:
      opener=page.locator(selector).first
      if not opener.count():continue
      d=page.locator({"[data-contact]":"#contact-dialog","[data-privacy]":"#privacy-dialog","[data-project-detail]":"#project-dialog","[data-course-detail]":"#course-dialog"}[selector]);verify_open(page,d,opener,f"{name} {width}x{height} {selector}");r=d.bounding_box();assert r['width']<=width and r['height']<=height,(name,width,selector,r)
      assert d.locator('.close').bounding_box()['height']>=MIN_TARGET_PX
      for key in ("Tab", "Shift+Tab"):
       for _ in range(8):
        page.keyboard.press(key);assert d.evaluate("x=>x.contains(document.activeElement)"),(name,width,selector,key)
      page.keyboard.press('Escape')
      verify_closed(page, d, opener, f"{name} {width}x{height} {selector}")
    if name in ('research','games','teaching/dashboard'):
     links=page.locator('.card-actions a');names=links.evaluate_all('(xs)=>xs.map(x=>x.getAttribute("aria-label"))');assert all(names) and len(set(names))==len(names)
     assert all(x['height']>=MIN_TARGET_PX for x in [link.bounding_box() for link in links.all()])
     assert page.locator('.catalog-group h2').count()>0
     if name=='games':
      assert page.locator('#search').count()==0
     else:
      page.locator('#search').fill('zz-no-results');assert page.locator('#empty').is_visible();assert page.locator('.catalog-group:visible').count()==0
      page.locator('#search').fill('');assert page.locator('.catalog-group:visible').count()>0
     img=page.locator('img[data-fallback]').first
     img.evaluate("x=>{x.src='data:image/png;base64,broken';}")
     page.wait_for_function("()=>!document.querySelector('.project-art img').hasAttribute('data-fallback') && document.querySelector('.project-art img').naturalWidth>0")
    if name=='research':
     requests=[];page.on('request',lambda r:requests.append(r.url))
     check_layouts(page,width,inline);check_popups(page,requests,width);check_nested_popups(page)
     if width==390: check_without_script(b,html,css)
    assert not errors,errors
   except BaseException:
    finish_trace(page,f"responsive-{name}-{width}-{height}",True);raise
   else:
    finish_trace(page,f"responsive-{name}-{width}-{height}")
   page.close()
  print('PASS',name,*(w for w,_ in VIEWPORTS_HERE),flush=True)
 b.close()
