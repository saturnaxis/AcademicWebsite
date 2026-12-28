"""Focused offline UNK layout and overlay state regression."""
from design_contract import MIN_TARGET_PX, VIEWPORTS as DESIGN_VIEWPORTS, THEMES, RESEARCH_BODY_PX, research_columns
from pathlib import Path
from playwright.sync_api import sync_playwright
from course_contract import course_groups
from browser_support import chromium_options, open_folds, verify_open, verify_closed, strip_local_scripts
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(**chromium_options())
    for width,height in DESIGN_VIEWPORTS:
        for theme in THEMES:
            page=browser.new_page(viewport={'width':width,'height':height},reduced_motion='reduce')  # Opening a section must not leave the page moving while it is measured.
            page.route('**/*',lambda route:route.abort())
            page.set_content(strip_local_scripts((ROOT/'_site/teaching/index.html').read_text()))
            page.add_style_tag(content=(ROOT/'css/site.css').read_text())
            page.locator(".unk-media video").evaluate("v=>{v.removeAttribute('src');v.load();Object.defineProperty(v,'error',{configurable:true,value:null})}")
            page.add_script_tag(content=(ROOT/'js/site.js').read_text())
            page.evaluate('(theme)=>document.documentElement.dataset.theme=theme',theme)
            open_folds(page,width)
            grid=page.locator('.unk-layout .course-grid'); media=page.locator('.unk-media')
            ids=course_groups()['University of Nebraska at Kearney']
            cards=grid.locator('.course-card')
            assert cards.count()==len(ids)
            assert cards.evaluate_all('cards=>cards.map(c=>c.id)')==ids
            assert cards.locator('.course-resource').count()==0
            style='e=>{const s=getComputedStyle(e);return [s.backgroundColor,s.borderTopColor,s.borderTopWidth,s.borderRadius,s.paddingTop,s.boxShadow]}'
            assert media.evaluate(style)==cards.first.evaluate(style)
            assert media.evaluate("e=>getComputedStyle(e).boxShadow")!="none"
            # The section is a band, so its tiles have the color of the page (v0.8.03).
            assert media.evaluate("e=>getComputedStyle(e).backgroundColor") == ("rgb(255, 255, 255)" if theme=="light" else "rgb(24, 40, 59)")
            a,b=grid.bounding_box(),media.bounding_box()
            if width>700:
                assert a['x']+a['width']<=b['x']+1
                assert abs(a['y']+a['height']/2-b['y']-b['height']/2)<2
            else: assert a['y']+a['height']<=b['y']+1
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            video=media.locator('video'); button=media.locator('.unk-play')
            assert video.bounding_box()['height']<=481
            assert button.is_visible()
            # Exercise event-driven overlay states without depending on network or codec.
            video.evaluate("v=>{Object.defineProperty(v,'paused',{configurable:true,value:false});v.dispatchEvent(new Event('play'))}")
            assert not button.is_visible()
            video.evaluate("v=>{Object.defineProperty(v,'paused',{configurable:true,value:true});v.dispatchEvent(new Event('pause'))}")
            assert button.is_visible()
            for opener in cards.locator('[data-course-detail]').all():
                dialog=page.locator('#course-dialog')
                verify_open(page,dialog,opener,'UNK course')
                assert dialog.locator('.course-resource').count()==0
                page.keyboard.press('Escape');verify_closed(page,dialog,opener,'UNK course')
            page.close();print('PASS',width,theme,flush=True)
    browser.close()
