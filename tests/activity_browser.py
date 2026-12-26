"""Exercise actual generated homepage postcards in both themes."""
from design_contract import MIN_TARGET_PX, VIEWPORTS as DESIGN_VIEWPORTS, THEMES, RESEARCH_BODY_PX, research_columns
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from browser_support import choose_theme, chromium_options, strip_local_scripts, embed_images, verify_action_bar, verify_citation_popup, verify_story_postcard
import json, sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
RECORDS=json.loads((ROOT/'data/publications.json').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options())
 for width,height in DESIGN_VIEWPORTS:
  page=b.new_page(viewport={'width':width,'height':height})
  page.route('**/*',lambda route:route.abort())
  page.set_content(embed_images(strip_local_scripts((ROOT/'_site/index.html').read_text()),ROOT/'_site/index.html'))
  page.add_style_tag(content=(ROOT/'css/site.css').read_text());page.add_script_tag(content=(ROOT/'js/site.js').read_text())
  for theme in THEMES:
   choose_theme(page,theme)
   expect(page.locator('html')).to_have_attribute('data-theme',theme)
   cards=page.locator('#recent-activity article');expect(cards).to_have_count(6)
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for card in cards.all():
    r=card.bounding_box();assert r['x']>=0 and r['x']+r['width']<=width+.5
    for a in card.locator('a').all():
     assert a.bounding_box()['height']>=MIN_TARGET_PX
     a.focus();expect(a).to_be_focused()
   papers=page.locator('#recent-activity .scientific-postcard')
   expect(papers).to_have_count(4)
   expect(page.locator('#recent-activity .activity-resource')).to_have_count(2)
   for paper in papers.all():
    expect(paper.locator('.postcard-result')).to_be_visible()
    assert paper.evaluate("e=>getComputedStyle(e).boxShadow!=='none' && parseFloat(getComputedStyle(e).borderTopWidth)>=4")
    assert paper.evaluate("e=>getComputedStyle(e).backgroundColor!==getComputedStyle(document.body).backgroundColor")
    assert paper.evaluate("e=>getComputedStyle(e.querySelector('h3')).color!==getComputedStyle(e.querySelector('h4')).color")
    for node in paper.locator('h3,h4,p,a').all():
     ratio=node.evaluate(r"""e=>{const rgb=s=>s.match(/[\d.]+/g).slice(0,3).map(Number); const lum=c=>rgb(c).map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0); let b=e; while(getComputedStyle(b).backgroundColor==='rgba(0, 0, 0, 0)') b=b.parentElement; const x=lum(getComputedStyle(e).color),y=lum(getComputedStyle(b).backgroundColor); return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)}""")
     assert ratio>=4.5,(theme,node.text_content(),ratio)
    for link in paper.locator('a').all():
     page.keyboard.press('Tab')
     link.focus()
     assert link.evaluate("e=>getComputedStyle(e).outlineStyle==='solid' && parseFloat(getComputedStyle(e).outlineWidth)>=3")
   for paper in papers.all():
    expect(paper).to_have_attribute('data-postcard-variant','condensed')
    expect(paper.locator('.postcard-question')).to_have_count(1)
    for place,label in enumerate(('View','arXiv')): expect(paper.locator('.postcard-actions a').nth(place)).to_have_text(label)
    verify_action_bar(paper)
    record=next(r for r in RECORDS if r['id']==paper.locator('[data-paper-detail]').get_attribute('data-paper-detail'))
    verify_citation_popup(page,paper,record)
    opener=paper.locator('[data-paper-detail]'); opener.focus(); opener.press('Enter')
    dialog=page.locator('#paper-dialog'); expect(dialog).to_be_visible()
    verify_story_postcard(dialog.locator('.scientific-postcard'),record)
    expect(dialog.locator('[data-close]')).to_be_focused()
    page.keyboard.press('Escape'); expect(dialog).not_to_be_visible(); expect(opener).to_be_focused()
   assert page.locator('#recent-activity [id^=paper-]').count()==4
   assert page.locator('#recent-activity img').count()==0
   assert page.locator('.home-dashboard .cat-mark').count()==0
   assert page.locator('.home-dashboard .category').count()==4
   authors=page.locator('#recent-activity .postcard-authors').all_text_contents()
   assert len(authors)==4 and sum(a.endswith('et al.') for a in authors)==2
   assert 'Wagner, K., Douglas, E., Ertel, S., Grattan, K., et al.' in authors
   if width>=1200:
    bottoms=cards.evaluate_all("cards=>cards.map(c=>c.querySelector('.postcard-links').getBoundingClientRect().bottom)")
    for i in range(0,6,2):
     assert abs(bottoms[i]-bottoms[i+1])<2, bottoms


   print('PASS',width,theme,flush=True)
  page.close()
 b.close()
