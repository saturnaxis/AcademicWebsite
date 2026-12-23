"""Offline Chromium layout and interaction checks with local artwork embedded."""
from design_contract import MIN_TARGET_PX, VIEWPORTS as DESIGN_VIEWPORTS, THEMES, RESEARCH_BODY_PX, research_columns
from pathlib import Path
import base64,copy,json,re,mimetypes,sys
from playwright.sync_api import sync_playwright, expect
from browser_support import chromium_options, verify_closed, verify_open, start_trace, finish_trace, strip_local_scripts, choose_theme, verify_story_postcard
ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'_site'
sys.path.insert(0,str(ROOT))
from scripts.content import postcard
def postcard_fixtures():
 """Private layout cases, never published: approved site artwork stands in for a figure."""
 base=json.loads((ROOT/'data/publications.json').read_text())[0]
 words='the layout keeps every word readable at each approved screen size without hiding or shrinking any part of the study '.split()
 text=lambda n:' '.join((words*5)[:n])
 for ident,image in (('text-only',None),('wide-figure','kepler16-light.webp'),('tall-figure','wizard-portrait.webp')):
  record=copy.deepcopy(base)
  record.update(id='fixture-'+ident,title='A deliberately long publication title: '+text(35)+' near α Centauri AB',story=dict(headline='Fixture headline '+text(12),overview=text(90),finding=text(45)))
  record['links'].update(software='https://github.com/example/code',audio='https://example.org/audio',video='https://example.org/video')
  if image: record['figure']=dict(path='assets/images/'+image,alt='Fixture artwork',caption=text(50),credit='Fixture',source_url='https://example.org/paper',source_figure='Fixture',license='Fixture',license_url=None,permission_status='approved',modifications='None',review_evidence='Layout fixture only',review_date='2026-12-23')
  yield record,re.sub(r'(src|href)="\.\./(assets/[^"]+)"',lambda m:m[1]+'="'+uri(ROOT/m[2])+'"',postcard(record,'../'))
def check_postcard_fixtures(page,width):
 studies=page.locator('.featured-research-studies')
 for record,markup in postcard_fixtures():
  studies.evaluate('(e,html)=>e.insertAdjacentHTML("beforeend",html)',markup)
  card=page.locator('#paper-'+record['id'])
  if record['figure']:
   card.scroll_into_view_if_needed()
   page.wait_for_function('id=>{const i=document.getElementById(id).querySelector("img");return i.complete&&i.naturalWidth>0}',arg='paper-'+record['id'])
  for theme in THEMES:
   choose_theme(page,theme)
   columns=verify_story_postcard(card,record,figure=bool(record['figure']))
   if width in (1440,390,320): assert columns==(width==1440),(record['id'],width,'columns')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(record['id'],width,'overflow')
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
  for width,height in DESIGN_VIEWPORTS:
   page=b.new_page(viewport={'width':width,'height':height},reduced_motion='reduce');errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   start_trace(page)
   try:
    page.route('**/*',lambda route:route.abort());page.set_content(html);page.add_style_tag(content=css);page.add_script_tag(content=(ROOT/'js/site.js').read_text())
    description=page.locator('meta[name=description]').get_attribute('content');assert description
    if width==1440: assert description not in descriptions;descriptions.add(description)
    assert page.locator('meta[name=robots]').get_attribute('content')=='noindex, follow'
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(name,width,'overflow')
    page.keyboard.press('Tab');assert page.locator('.skip').evaluate('(x)=>x===document.activeElement')
    page.keyboard.press('Enter');assert page.locator('#main').evaluate('(x)=>x===document.activeElement')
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
     page.locator('#search').fill('zz-no-results');assert page.locator('#empty').is_visible();assert page.locator('.catalog-group:visible').count()==0
     page.locator('#search').fill('');assert page.locator('.catalog-group:visible').count()>0
     img=page.locator('img[data-fallback]').first
     img.evaluate("x=>{x.src='data:image/png;base64,broken';}")
     page.wait_for_function("()=>!document.querySelector('.project-art img').hasAttribute('data-fallback') && document.querySelector('.project-art img').naturalWidth>0")
    if name=='research': check_postcard_fixtures(page,width)
    assert not errors,errors
   except BaseException:
    finish_trace(page,f"responsive-{name}-{width}-{height}",True);raise
   else:
    finish_trace(page,f"responsive-{name}-{width}-{height}")
   page.close()
  print('PASS',name,'4 viewports',flush=True)
 b.close()
