"""Real HTTP regression checks using shared assertions."""
from design_contract import BAND, BANDS, CONTENTS_BREAKPOINT, CONTENTS_WIDTH, GAME_FACTS, GAME_TILE, GAME_TILE_HEIGHT, GAME_POPUP, GAME_TEXT_PX, GROUP_TITLE_PX, HOME_SECTIONS, LEAST_TEXT_PX, MAIN_BUTTON, MEDIA_IN_VIEW, NEWEST_MEDIA, MIN_TARGET_PX, PAGE_TITLE, SECTION_TITLE, STUDY_FILTER_MIN, VIEWPORTS as DESIGN_VIEWPORTS, THEMES, RESEARCH_BODY_PX, research_columns
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.parse import urljoin
import argparse
import re
import time
import json
from playwright.sync_api import sync_playwright, expect
from course_contract import course_groups, course_columns
from browser_support import open_folds, open_menu, verify_menu, verify_action_bar, choose_theme, launch, verify_open, verify_closed, start_trace, finish_trace, verify_home_artwork, verify_target, verify_artwork_states, verify_research_navigation, verify_contents, verify_research_layout, verify_image, verify_story_postcard, verify_media_popups, verify_citation_popup, verify_study_index, verify_readable
ROOT=Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT))
from scripts.addresses import site_path
from preflight_contract import PAGES, RECORD_ROUTES, VIEWPORTS, focused_viewports, focused_routes
NAV=(('Home','index.html'),('Teaching','teaching/'),('Research','research/'),('Publications','publications/'),('Games','games/'),('About','about/'))
# Six leaf routes, checked once per theme at complementary viewport sizes.
# Every page in PAGES is checked in both themes at every size. Research leaf pages do not repeat
# the shared header, footer and dialog tests.
RESEARCH = {r['id']:r for r in json.loads((ROOT/'data/research.json').read_text()) if 'children' not in r}
PROJECTS = {r['id']:r for r in json.loads((ROOT/'data/projects.json').read_text())}
PAPERS = json.loads((ROOT/'data/publications.json').read_text())
LISTED_PAPERS = json.loads((ROOT/'data/papers.json').read_text(encoding='utf-8'))
MENTIONS = json.loads((ROOT/'data/media-mentions.json').read_text())
RECORDS = {name.split('/')[1]:json.loads((ROOT/'data'/(name.split('/')[1]+'.json')).read_text()) for name in RECORD_ROUTES}

def research_cases(width, theme):
    return tuple('research/'+ident+'/' for i,ident in enumerate(RESEARCH)
                 if width == ((1440,390)[(i+(theme=='dark'))%2]))

def check_research(page, base, name, theme):
    ident=name.split('/')[1]; record=RESEARCH[ident]
    expect(page.locator('html')).to_have_attribute('data-theme',theme)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    open_menu(page); nav=page.get_by_role('navigation',name='Main navigation',exact=True)
    expect(nav.get_by_role('link',name='Research',exact=True)).to_have_attribute('aria-current','page')
    assert urljoin(base+name,nav.get_by_role('link',name='Research',exact=True).get_attribute('href'))==base+'research/'
    verify_research_navigation(page,page.viewport_size['width'],[(i,r['title']) for i,r in RESEARCH.items()],prefix='../')
    main=page.locator('main'); expect(main.get_by_role('heading',level=1)).to_have_text(record['title'])
    from scripts.content import related_themes
    from scripts.citation import citation_details
    from scripts.publication_merge import scholarly_links, scix_url
    papers=[p for p in PAPERS if ident in p['themes']]
    data=dict(research=json.loads((ROOT/'data/research.json').read_text()),publications=PAPERS)
    related=[(r['title'],'../'+r['id']+'/') for r in related_themes(data,ident)]
    # Reading order: studies first, then software, guides and related themes. Empty groups are omitted.
    expect(main.get_by_role('heading',level=2)).to_have_text((['Browse studies'] if papers else [])+[title for key,title in [('projects','Software and projects'),('references','Research guides and methods')] if record.get(key)]+(['Related themes'] if related else []))
    expected=[]
    for p in papers:
        expected.extend((('arXiv','https://arxiv.org/abs/'+citation_details(p)['arxiv']),('Journal',p['links']['publication'])))
        for label,present in (('Figures' if p.get('gallery') else 'Main figure',p['figure'] and p['figure']['path']),('YouTube','video' in p and 'https://www.youtube.com/watch?v='+p['video']['youtube_id']),('Simulation','simulation' in p and p['simulation']['path'])):
            if present: expected.append((label,present if present.startswith('https:') else '../../'+present))
        expected.extend((label,scholarly_links(p)[key]) for key,label in [('video','Video'),('scix','SciX'),('software','GitHub'),('audio','Audio overview')] if key in scholarly_links(p))
        expected.append(('Cite',scix_url(citation_details(p)['bibcode'])))
    for key in ('projects','references'):
        expected.extend((PROJECTS[i]['title'],PROJECTS[i]['homepage'] or PROJECTS[i]['repo']) for i in record.get(key,[]))
    actual=[(a.inner_text(),a.get_attribute('href')) for a in main.locator('.research-resource-grid h3 a, .theme-postcards .postcard-title a, .theme-postcards .postcard-links a').all()]
    assert actual==expected,(ident,actual,expected)
    links=main.locator('.related-themes a')
    assert [(a.inner_text(),a.get_attribute('href')) for a in links.all()]==related,(ident,related)
    for link in links.all(): verify_target(page,link,page.viewport_size['width'],'related theme'); verify_readable(link)
    if len(papers)>=STUDY_FILTER_MIN:
        expect(main.locator('.study-filter')).to_be_visible(); expect(main.locator('#study-count')).to_have_text(f'{len(papers)} studies')
        verify_target(page,main.locator('#study-search'),page.viewport_size['width'],'study search')
    else: expect(main.locator('.study-filter')).to_have_count(0)
    verify_study_index(page,papers)
    verify_control_sizes(page)
    expect(main.locator('.scientific-postcard[data-postcard-variant="full"]')).to_have_count(len(papers))
    if papers:
        grid=main.locator('.theme-postcards')
        assert len(grid.evaluate('e=>getComputedStyle(e).gridTemplateColumns.split(" ")'))==1
        for paper in papers:
            card=main.locator('#paper-'+paper['id'])
            assert abs(card.bounding_box()['width']-grid.bounding_box()['width'])<=1,(ident,paper['id'],'full width')
            verify_story_postcard(card,paper); verify_media_popups(page,card,paper); verify_citation_popup(page,card,paper)
    topic=next(r for r in json.loads((ROOT/'data/research.json').read_text(encoding='utf-8')) if r['id']==ident)
    expect(main.locator('.lead').first).to_have_text(topic['overview']); keywords=main.locator('.topic-keywords'); expect(keywords).to_have_text('Keywords: '+', '.join(topic['keywords'])); verify_readable(keywords)
    expect(main.get_by_text('No dedicated resources in the current catalog.',exact=True)).to_have_count(0)
    expect(main.get_by_text('For more work on this topic, browse my publications.',exact=True)).to_have_count(int(not papers))
    for label,target in [('← Research overview','research/'),('View publications','publications/')]:
        link=main.get_by_role('link',name=label,exact=True)
        assert urljoin(base+name,link.get_attribute('href'))==base+target
        link.focus();expect(link).to_be_focused()
    expect(page.locator('#contact-dialog')).not_to_be_visible()
    expect(page.locator('footer')).to_contain_text('v'+(ROOT/'VERSION').read_text().strip())

def check_records(page, base, name, width, theme):
    """Students, talks or grants: complete, readable and in order, with one player popup for each recording."""
    ident=name.split('/')[1]; rows=RECORDS[ident]; main=page.locator('main')
    expect(page.locator('html')).to_have_attribute('data-theme',theme); assert page.evaluate('window.initialTheme')==theme
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    expect(page.locator('footer')).to_contain_text('v'+(ROOT/'VERSION').read_text().strip())
    open_menu(page); nav=page.get_by_role('navigation',name='Main navigation',exact=True)
    expect(nav.get_by_role('link',name='Research',exact=True)).to_have_attribute('aria-current','page')
    verify_research_navigation(page,width,[(i,r['title']) for i,r in RESEARCH.items()],prefix='../')
    expect(page.locator('#research-themes a[aria-current=page]')).to_have_attribute('href','../'+ident+'/')
    expect(main.get_by_role('heading',level=1)).to_have_text(ident.title())
    entries=main.locator('.record-list>li'); expect(entries).to_have_count(len(rows))
    title='name' if ident=='students' else 'title'
    assert sorted(entries.locator('h3').all_inner_texts())==sorted(r[title] for r in rows),ident
    # The date is beside the entry from 700px wide and above it on phones.
    for box in entries.evaluate_all('''es=>es.map(e=>{const [d,t]=[...e.children].map(c=>c.getBoundingClientRect());return [d.right<=t.left,d.bottom<=t.top+1,e.scrollWidth<=e.clientWidth]})'''):
        assert box==[width>=700,width<700,True],(ident,width,box)
    for sample in ('.record-date','.record-list h3','.record-list p:not(.record-date)'): verify_readable(main.locator(sample).first)
    index=main.locator('.record-index a'); expect(index).to_have_count({'students':3,'talks':2,'grants':0}[ident])
    # Firefox sometimes reports the last position once more after the end of a scroll.
    page.evaluate("()=>{addEventListener('scroll',()=>{if(scrollY!==window.scrollRest)window.scrollMoving=true});addEventListener('scrollend',()=>{window.scrollMoving=false;window.scrollRest=scrollY})}")
    for link in index.all():
        # The reader sees the link before using it; a scroll still on its way to the link would replace the jump.
        target=main.locator(link.get_attribute('href')); link.evaluate("e=>{e.scrollIntoView({behavior:'instant'});e.focus({preventScroll:true})}"); page.keyboard.press('Enter')
        # The group comes to rest at the top of the window, or as near as the end of the page allows. The last pixels of
        # a smooth scroll could otherwise cancel the next jump.
        page.wait_for_function('''s=>{const top=document.querySelector(s).getBoundingClientRect().top,page=document.documentElement;
            return !window.scrollMoving&&top>=0&&(top<=41||scrollY+innerHeight>=page.scrollHeight-1)}''',arg=link.get_attribute('href'))
        expect(target.get_by_role('heading',level=2)).to_have_text(link.inner_text())
    # Papers with a study open it here; the others open on arXiv, or in the journal without an arXiv version.
    assert all(h.startswith(('https://arxiv.org/abs/','https://doi.org/','../')) for h in main.locator('.record-papers a').evaluate_all("es=>es.map(e=>e.getAttribute('href'))"))
    papers=main.locator('.record-papers a'); expect(papers).to_have_count(sum(len(r.get('papers',[])) for r in rows))
    for link in papers.all(): verify_target(page,link,width,'student paper'); verify_readable(link)
    recorded=[r for r in rows if 'youtube_id' in r]
    openers=main.locator('a[data-media-open=video]'); expect(openers).to_have_count(len(recorded)); expect(page.locator('iframe')).to_have_count(0)
    for opener,r in zip(openers.all(),recorded):
        expect(opener).to_have_accessible_name('YouTube: '+r['title']); expect(opener).to_have_attribute('href','https://www.youtube.com/watch?v='+r['youtube_id'])
        verify_target(page,opener,width,'talk recording'); verify_readable(opener)
    verify_control_sizes(page)
    if ident=='students':
        contact=main.locator('[data-contact]'); dialog=page.locator('#contact-dialog')
        verify_open(page,dialog,contact,'student contact'); page.keyboard.press('Escape'); verify_closed(page,dialog,contact,'student contact')

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def send_error(self,code,*args,**options):
        # GitHub Pages answers a missing address with the site's 404.html.
        if code!=404: super().send_error(code,*args,**options); return
        body=(ROOT/'_site/404.html').read_bytes()
        self.send_response(404); self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.end_headers()
        if self.command!='HEAD': self.wfile.write(body)
    def copyfile(self,source,outputfile):
        # Closing a popup stops the simulation download part way; that is the expected behavior.
        try: super().copyfile(source,outputfile)
        except (ConnectionResetError,BrokenPipeError):
            if not self.path.endswith('.mp4'): raise

RESEARCH_FIRST=next(iter(RESEARCH))

def verify_leo_selection(controls, ident, data):
    button=controls.locator(f'[data-leo-select="{ident}"]')
    expect(button).to_have_attribute('aria-pressed','true')
    expect(controls.locator('#leo-selectors button[aria-pressed=true]')).to_have_count(1)
    star=next(s for s in data['stars'] if s['id']==ident)
    theme=star.get('theme')
    expect(controls.locator('.leo-hint-text')).to_have_text(star['name']+' · '+button.inner_text())
    expect(controls.page.locator('.leo-shared[visibility=visible]')).to_have_count(sum(bool(theme) and theme in (e['source'],e['target']) for e in data['shared']))
    if theme:
        expect(controls.locator('#leo-detail-title')).to_have_text(button.inner_text())
        expect(controls.locator('#leo-topic-content')).to_be_visible()
    else:  # The section already shows the central question.
        expect(controls.locator('#leo-details')).not_to_be_visible()


def verify_leo_transitions(controls, data):
    selectors=controls.locator('#leo-selectors button')
    geometry=lambda: selectors.evaluate_all("es=>es.map(e=>[e.offsetLeft,e.offsetTop,e.offsetWidth,e.offsetHeight])")
    baseline=geometry()
    ids=selectors.evaluate_all('es=>es.map(e=>e.dataset.leoSelect)')
    for ident in ids+list(reversed(ids)):
        button=controls.locator(f'[data-leo-select="{ident}"]')
        button.focus()
        assert geometry()==baseline, ('focus shifted selector geometry',ident)
        button.evaluate("e=>e.blur()")
        button.click()
        verify_leo_selection(controls,ident,data)
        assert geometry()==baseline, ('selection shifted selector geometry',ident)


def verify_connections(page, papers):
    """Every line joins the edges of its paper and its topic."""
    expect(page.locator('#explorer-connected line')).to_have_count(sum(len(leaf_topics(p)) for p in papers))
    # Wait on actual endpoint geometry rather than sleeping or forcing an action.
    page.wait_for_function('''() => {
            const view=document.querySelector('#explorer-connected');
            const lines=[...view.querySelectorAll('line')];
            return lines.length>0 && lines.every(e=>{
                const m=e.getScreenCTM();
                const a=view.querySelector('a[data-paper="'+e.dataset.paper+'"]').getBoundingClientRect();
                const b=view.querySelector('a[data-topic="'+e.dataset.topic+'"]').getBoundingClientRect();
                const p1=new DOMPoint(+e.getAttribute('x1'),+e.getAttribute('y1')).matrixTransform(m);
                const p2=new DOMPoint(+e.getAttribute('x2'),+e.getAttribute('y2')).matrixTransform(m);
                return Math.hypot(p1.x-a.right,p1.y-a.top-a.height/2)<=4 &&
                       Math.hypot(p2.x-b.left,p2.y-b.top-b.height/2)<=4;
            });
        }''')


def leaf_topics(paper):
    """The six topics with a page; an umbrella theme has none."""
    return [t for t in paper['themes'] if t in RESEARCH]


def expected_links(papers, topic='all', year='all'):
    """Study addresses the explorer offers, from the canonical records."""
    return {f'../research/{leaf_topics(p)[0]}/#paper-{p["id"]}' for p in papers
            if topic in ('all',*p['themes']) and year in ('all',str(p['year']))}


def explorer_links(scope):
    return scope.locator('a[data-paper]:visible').evaluate_all("es=>es.map(e=>e.getAttribute('href'))")


def title_target(paper):
    """Where a paper's title leads on the CV and Students, which have no buttons beside it: arXiv, or the journal when there is no arXiv version."""
    from scripts.citation import citation_details
    arxiv=citation_details(paper)['arxiv'] if 'links' in paper else paper.get('arxiv')
    return 'https://arxiv.org/abs/'+arxiv if arxiv else paper['links']['publication'] if 'links' in paper else 'https://doi.org/'+paper['doi']

def verify_control_sizes(page):
    """Every visible control is at least 44px both ways. Links inside a sentence, and boxes inside a large label, are exempt."""
    small=page.evaluate('''m=>[...document.querySelectorAll('main :is(a[href],button,select,input,summary)')].filter(e=>e.checkVisibility({visibilityProperty:true})).map(e=>{
        const target=e.closest('label')||e, r=target.getBoundingClientRect(), p=e.parentElement;
        const sentence=getComputedStyle(e).display==='inline'&&p.textContent.trim()!==e.textContent.trim();
        return [e.outerHTML.slice(0,120),r.width,r.height,sentence];
    }).filter(([,w,h,sentence])=>!sentence&&w>1&&(w<m-.5||h<m-.5))''',MIN_TARGET_PX)
    assert not small,small


def verify_landing_tasks(page, width):
    """Contact and guide buttons, the portrait credit and every software card."""
    records=page.locator('#research-opportunities .record-links a'); expect(records).to_have_text(['Students','Talks','Grants'])
    for link,route in zip(records.all(),RECORD_ROUTES):
        assert urljoin(page.url,link.get_attribute('href')).endswith('/'+route); verify_target(page,link,width,'research record page'); verify_readable(link)
    # Each is a tile with its own cover, and all of it opens the page.
    tiles=page.locator('#research-opportunities .record-links>li'); expect(tiles).to_have_count(3)
    for tile in tiles.all():
        tile.scroll_into_view_if_needed(); verify_image(page,tile.locator('img'),'record tile')
        assert tile.evaluate("e=>{const r=e.getBoundingClientRect();return [[.5,.5],[.9,.9],[.15,.8]].every(([x,y])=>document.elementFromPoint(r.x+r.width*x,r.y+r.height*y)===e.querySelector('a[href$=\"/\"]'))}"),tile.inner_text()
    for name in ('Students','Grants'): expect(page.locator('#artwork-credits li strong').filter(has_text=name)).to_have_count(1)
    actions=page.locator('.research-opportunity-actions :is(a,button)'); expect(actions).to_have_count(2)
    look=lambda e: e.evaluate("e=>{const s=getComputedStyle(e);return [s.backgroundColor,s.color,s.borderTopColor,s.textDecorationLine,s.fontWeight]}")
    for action in actions.all():
        verify_target(page,action,width,'research opportunity'); verify_readable(action)
        assert look(action)==look(page.locator('.postcard-actions a').first),'research opportunity buttons differ from the other buttons'
    contact=page.locator('.research-opportunity-actions [data-contact]'); dialog=page.locator('#contact-dialog')
    verify_open(page,dialog,contact,'research contact'); page.keyboard.press('Escape'); verify_closed(page,dialog,contact,'research contact')
    verify_artwork_states(page,page.locator('.research-intro'),width)
    dialog=page.locator('#project-dialog')
    for opener in page.locator('.project-card h3 [data-project-detail]').all():
        opener.focus(); page.keyboard.press('Enter'); expect(dialog).to_be_visible()
        expect(dialog.locator('#project-launch')).to_have_attribute('data-launch',opener.get_attribute('data-project-detail'))
        page.keyboard.press('Escape'); expect(dialog).not_to_be_visible(); expect(opener).to_be_focused()


def verify_explorer(page, width, data):
    """Optional, short at first, and the same studies with and without the lines."""
    explorer=page.locator('#research-explorer'); summary=explorer.locator('summary')
    topic=page.get_by_role('combobox',name='Research topic',exact=True); year=page.get_by_role('combobox',name='Publication year',exact=True); status=page.locator('#explorer-status')
    time,connected=(page.get_by_role('button',name=n,exact=True) for n in ('Research through time','Connected research'))
    listed,drawn=page.locator('#explorer-time'),page.locator('#explorer-connected')
    assert explorer.get_attribute('open') is None
    expect(status).not_to_be_visible(); expect(listed).not_to_be_visible()
    verify_target(page,summary,width,'explorer summary')
    summary.focus(); page.keyboard.press('Enter'); expect(explorer).to_have_attribute('open','')
    for control in (time,connected,topic,year): verify_target(page,control,width,'explorer control')
    time.click(); year.select_option('all')
    # Choosing a star or topic in Leo carries over; the default is one topic, not the full list.
    star=next(s for s in data['stars'] if s['theme']=='exomoons')
    page.locator(f'[data-leo-select="{star["id"]}"]').click(); expect(topic).to_have_value('exomoons')
    page.locator('[data-leo-select="regulus"]').click(); expect(topic).to_have_value('exomoons')
    total=len(PAPERS); first=str(min(p['year'] for p in PAPERS))
    for chosen,when in ((RESEARCH_FIRST,'all'),('exomoons','all'),('all',first),('all','all')):
        topic.select_option(chosen); year.select_option(when)
        links=expected_links(PAPERS,chosen,when); shown=[p for p in PAPERS if (chosen=='all' or chosen in p['themes']) and when in ('all',str(p['year']))]
        expect(status).to_have_text(f'Showing {len(links)} of {total} selected papers.')
        time.click(); expect(time).to_have_attribute('aria-pressed','true'); expect(drawn).not_to_be_visible()
        rows=explorer_links(listed); assert set(rows)==links,(chosen,when)
        topics={t for p in shown for t in leaf_topics(p)}
        assert set(listed.locator('.explorer-lane:visible').evaluate_all('es=>es.map(e=>e.dataset.topic)'))==({chosen} if chosen!='all' else topics)
        if when!='all': assert set(listed.locator('.explorer-years strong:visible').all_inner_texts())=={when}
        connected.click(); expect(connected).to_have_attribute('aria-pressed','true'); expect(listed).not_to_be_visible()
        lines=explorer_links(drawn); assert len(lines)==len(links) and set(lines)==links,(chosen,when)
        assert set(drawn.locator('a[data-topic]').evaluate_all('es=>es.map(e=>e.dataset.topic)'))==topics
        verify_connections(page,shown)
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(chosen,when,'overflow')
    for link in (drawn.locator('a[data-paper]').first,drawn.locator('a[data-topic]').first): verify_target(page,link,width,'connected view link'); verify_readable(link)
    # Keyboard focus picks out exactly that paper's connections. A resting pointer would add its own.
    page.mouse.move(1,1)
    paper=drawn.locator('a[data-paper]').first; paper.focus(); ident=paper.get_attribute('data-paper')
    assert drawn.locator('line.is-related').evaluate_all('es=>es.map(e=>e.dataset.paper)')==[ident]*len(leaf_topics(next(p for p in PAPERS if p['id']==ident)))
    summary.focus(); expect(drawn.locator('.is-related')).to_have_count(0)
    topic.select_option('solar-system-dynamics'); year.select_option(str(max(p['year'] for p in PAPERS)))
    expect(status).to_have_text('No papers here match this topic and year.'); expect(drawn.locator('a')).to_have_count(0)
    time.click(); assert explorer_links(listed)==[]
    topic.select_option('exomoons'); year.select_option('all')
    link=listed.locator('a[data-paper]:visible').first; verify_target(page,link,width,'timeline link')
    for text in (link,summary,status): verify_readable(text)


def of_site(address,base):
    """Whether an address belongs to the site. WebKit draws the icons of its video controls from blob: addresses of the page."""
    return address.startswith((base,'blob:'+base))

def verify_game_gallery(page,gallery,shots,width):
    """One screenshot in view with its caption; the buttons and arrow keys go through all of them and around the end."""
    expect(gallery.locator('img')).to_have_count(len(shots)); expect(page.locator('#project-dialog .dialog-art')).to_be_hidden()
    status=gallery.get_by_role('status'); following,previous=(gallery.get_by_role('button',name=n,exact=True) for n in ('Next','Previous'))
    def settled(number):
        expect(status).to_have_text(f'{number+1} of {len(shots)}')
        shown=gallery.locator('li:not([inert])'); expect(shown).to_have_count(1)
        expect(shown.locator('figcaption')).to_have_text(shots[number]['caption']); expect(shown.locator('img')).to_have_attribute('alt',shots[number]['alt'])
        page.wait_for_function("e=>Math.abs(e.getBoundingClientRect().left-e.closest('ul').getBoundingClientRect().left)<=2",arg=shown.element_handle())
        verify_image(page,shown.locator('img'),'game screenshot')
    settled(0)
    for button in (following,previous):
        verify_target(page,button,width,'screenshot button')
        assert button.evaluate("e=>{const r=document.createRange();r.selectNodeContents(e);return r.getClientRects().length}")==1,(width,'button label wraps')
    for number in range(1,len(shots)): following.click(); settled(number)
    following.press('ArrowRight'); settled(0)
    previous.click(); settled(len(shots)-1)

def verify_games(page,grid,width):
    """Each tile stays compact: kind, title, one sentence and two buttons. Its popup holds the screenshots, a synopsis and the facts, and nothing more."""
    requested=[]; page.on('request',lambda r: requested.append(r.url))
    games=json.loads((ROOT/'data/games.json').read_text())
    dialog=page.locator('#project-dialog')
    for ident,game in games.items():
        card=grid.locator('.project-card').filter(has=page.locator(f'a[data-launch="{ident}"]'))
        labels=list(GAME_FACTS)+(['First visit'] if game['download'] else [])
        expect(card.locator('.summary')).to_have_text(PROJECTS[ident]['description'])
        expect(card.locator('.game-facts,.project-group')).to_have_count(0)
        assert card.bounding_box()['height']<=GAME_TILE_HEIGHT[width>600],(ident,width,card.bounding_box())
        play=card.locator('a[data-launch]');expect(play).to_have_text('Play ↗');expect(play).to_have_attribute('href',PROJECTS[ident]['homepage'])
        expect(play).to_have_attribute('target','_blank')
        opener=card.locator('.card-actions [data-project-detail]')
        assert not [u for u in requested if any(u.endswith(s['path']) for s in game['screenshots'])],ident
        verify_open(page,dialog,opener,f'{ident} details')
        verify_game_gallery(page,dialog.locator('.game-gallery'),game['screenshots'],width)
        expect(dialog.locator('#project-description')).to_have_text(game['synopsis'])
        expect(dialog.locator('.game-facts dt')).to_have_text(labels)
        expect(dialog.locator('h3')).to_have_count(0);expect(dialog.locator('#project-more>*')).to_have_count(1)
        if width>=GAME_POPUP[0]:
            box=dialog.bounding_box();assert abs(box['width']-min(width*GAME_POPUP[1],GAME_POPUP[2]))<=2,(ident,width,box)
            sizes=dialog.locator('#project-description,.game-facts dd').evaluate_all('es=>es.map(e=>parseFloat(getComputedStyle(e).fontSize))')
            assert min(sizes)>=GAME_TEXT_PX,(ident,width,min(sizes))
        story,shots=(dialog.locator(s).bounding_box() for s in ('#project-description','#project-gallery'))
        assert (story['x']>=shots['x']+shots['width'])==(width>1000),(ident,width,'columns')
        expect(dialog.locator('#project-more')).to_contain_text('separate website')
        actions=dialog.locator('#project-actions a');expect(actions).to_have_text(['Play ↗','GitHub'])
        for action in actions.all(): verify_target(page,action,width,f'{ident} popup action')
        assert len(set(actions.evaluate_all("es=>es.map(e=>{const s=getComputedStyle(e);return [s.backgroundColor,s.color,s.borderRadius,s.fontSize].join()})")))==1,ident
        assert dialog.evaluate('e=>e.scrollWidth<=e.clientWidth'),(ident,width)
        page.keyboard.press('Escape');verify_closed(page,dialog,opener,f'{ident} details')

def verify_guides(page,base,width):
    """The event guides: one link down to each, its advice and a Play button."""
    guides=json.loads((ROOT/'data/game-guides.json').read_text())
    links=page.locator('.guide-links a');expect(links).to_have_text([g['title'] for g in guides])
    for link,guide in zip(links.all(),guides):
        section=page.locator('#'+guide['id']);verify_target(page,link,width,'guide link')
        link.click();expect(section).to_be_in_viewport();expect(page).to_have_url(base+'games/#'+guide['id'])
        expect(section.locator('h2')).to_have_text(guide['title'])
        expect(section.locator('.guide-tips dt')).to_have_text([t['name'] for t in guide['tips']])
        play=section.locator('.guide-actions a');expect(play).to_have_attribute('href',PROJECTS[guide['game']]['homepage']);verify_target(page,play,width,'guide play button')
        assert play.evaluate('e=>getComputedStyle(e).backgroundColor')==page.locator('.games-catalog [data-launch]').first.evaluate('e=>getComputedStyle(e).backgroundColor'),'guide button color'
    page.evaluate('window.scrollTo(0,0)')

def verify_publications(page,width):
    """Every paper once, newest first, with working filters and one line of buttons."""
    main=page.locator('main'); rows=main.locator('#paper-years .paper-list>li'); shown=main.locator('#paper-years .paper-list>li:visible')
    count=page.locator('#paper-count'); search=page.get_by_role('searchbox',name='Search titles and authors'); reset=page.get_by_role('button',name='Show all',exact=True)
    topic=page.get_by_role('combobox',name='Topic',exact=True); year=page.get_by_role('combobox',name='Year',exact=True); led=page.get_by_role('checkbox',name='Papers I led'); story=page.get_by_role('checkbox',name='Has a research story')
    listed=[p for p in LISTED_PAPERS if p['kind']!='book']; total=len(PAPERS)+len(listed)
    expect(rows).to_have_count(total); expect(count).to_have_text(f'{total} papers'); expect(reset).not_to_be_visible()
    assert sorted(rows.locator('h3').all_inner_texts())==sorted(p['title'] for p in (*PAPERS,*listed))
    headings=[int(t) for t in main.locator('#paper-years h2').all_inner_texts()]; assert headings==sorted(set(headings),reverse=True)
    for book in (p for p in LISTED_PAPERS if p['kind']=='book'): expect(main.locator('#paper-'+book['id']).get_by_role('heading',name=book['title'],exact=True)).to_be_visible()
    # Buttons sit beside the text from 1100px and below it on smaller screens, always on one line.
    for box in rows.evaluate_all('''es=>es.map(e=>{const [t,b]=[...e.children].map(c=>c.getBoundingClientRect()),y=[...e.lastElementChild.children].map(a=>a.getBoundingClientRect().top);return [t.right<=b.left,t.bottom<=b.top+1,new Set(y).size===1]})'''):
        assert box==[width>=1100,width<1100,True],(width,box)
    titles=main.locator('.paper-list h3').evaluate_all("es=>Object.fromEntries(es.map(e=>[e.closest('li').id.slice(6),e.textContent]))")
    assert titles=={p['id']:p['title'] for p in (*PAPERS,*LISTED_PAPERS)},titles
    for link in rows.first.locator('a').all(): verify_target(page,link,width,'paper link'); verify_readable(link)
    for control in (search,topic,year): verify_target(page,control,width,'paper filter')
    for sample in ('.paper-list h3','.paper-authors','.paper-source','#paper-count','.paper-metrics'): verify_readable(main.locator(sample).first)
    from scripts.citation import citation_details
    expect(main.locator('.paper-metrics')).to_have_text(f'{total} papers and book chapters')
    verify_raised(main.locator('.raised-panel'))
    notes=main.locator('.paper-notes'); summary=notes.locator('summary'); expect(notes.locator('p')).not_to_be_visible(); verify_target(page,summary,width,'about the numbers')
    summary.focus(); page.keyboard.press('Enter'); expect(notes.locator('p')).to_contain_text('h-index'); verify_readable(notes.locator('p')); page.keyboard.press('Enter'); expect(notes.locator('p')).not_to_be_visible()
    # The search comes first, before the book, and finds or hides the book too.
    book=main.locator('#books'); assert search.bounding_box()['y']<book.bounding_box()['y']
    search.fill('three body dynamics exoplanets'); expect(book).to_be_visible(); search.fill('MALIN cygni'); expect(book).not_to_be_visible(); reset.click(); expect(book).to_be_visible()
    topic.select_option('exomoons'); expect(book).not_to_be_visible(); reset.click(); expect(book).to_be_visible(); page.evaluate('window.scrollTo(0,0)')
    expect(main.locator('.raised-panel').locator('.lead,.paper-metrics,.paper-counts,.paper-profiles')).to_have_count(4)
    scholar=json.loads((ROOT/'data/scholar-metrics.json').read_text(encoding='utf-8')); counts=main.locator('.paper-counts>li')
    expect(counts.last).to_have_text(f'Google Scholar {scholar["citations"]:,} citations · h-index {scholar["h"]}'); verify_readable(counts.last)
    # The numbers of both sources start at the same place and never break: beside the source, or below it on phones.
    for box in counts.evaluate_all('es=>es.map(e=>{const [s,n]=[...e.children].map(c=>c.getBoundingClientRect());return [Math.round(n.left-e.getBoundingClientRect().left),n.top>=s.bottom-1,n.height<40,n.right<=innerWidth]})'):
        assert box==[0 if width<=480 else 176,width<=480,True,True],(width,box)
    # Cite opens the same popup as on a study, for a study and for the paper with the longest entry.
    cited=[p for p in LISTED_PAPERS if citation_details(p)['bibtex']]
    expect(main.locator('.paper-list a[data-media-open=citation]')).to_have_count(len(PAPERS)+len(cited))
    for record in (PAPERS[0],*sorted(cited,key=lambda p:-len(citation_details(p)['bibtex']))[:1]): verify_citation_popup(page,main.locator('#paper-'+record['id']),record)
    # Choices combine, and an author behind "et al." is found without accents or capitals.
    search.scroll_into_view_if_needed(); box=main.locator('.paper-filter').bounding_box(); height=box['height']
    search.fill('MALIN cygni'); expect(shown).to_have_count(1); expect(count).to_have_text(f'1 of {total} papers'); expect(reset).to_be_visible(); verify_target(page,reset,width,'show all papers')
    assert abs(main.locator('.paper-filter').bounding_box()['height']-height)<=1  # The list stays in place.
    search.fill('zz-no-match'); expect(shown).to_have_count(0); expect(count).to_have_text('No papers match.')
    # Nor does the page become so short that the search moves while someone types or presses a button in it.
    assert abs(main.locator('.paper-filter').bounding_box()['y']-box['y'])<=1,(width,'the search moved')
    expect(main.locator('#paper-years h2:visible')).to_have_count(0)
    reset.click(); expect(shown).to_have_count(total); expect(search).to_be_focused(); expect(search).to_have_value('')
    leads=lambda p: p['authors'][0].split()[-1]=='Quarles'; everything=[*PAPERS,*listed]
    topic.select_option('exomoons'); expect(shown).to_have_count(sum('exomoons' in p['themes'] for p in everything))
    story.check(); expect(shown).to_have_count(sum('exomoons' in p['themes'] for p in PAPERS)); story.uncheck()
    led.check(); expect(shown).to_have_count(sum('exomoons' in p['themes'] and leads(p) for p in everything))
    year.select_option('2021'); expect(shown).to_have_count(sum('exomoons' in p['themes'] and leads(p) and p['year']==2021 for p in everything))
    reset.click(); topic.select_option(label='Exoplanet observations'); expect(shown).to_have_count(sum('exoplanet-observations' in p['themes'] for p in everything)); reset.click()
    # Every paper with a story, and no other, has a View button; the book has none.
    story.check(); expect(shown).to_have_count(len(PAPERS)); expect(shown.get_by_role('link',name=re.compile('^View: '))).to_have_count(len(PAPERS)); expect(count).to_have_text(f'{len(PAPERS)} of {total} papers'); expect(book).not_to_be_visible()
    assert abs(main.locator('.paper-filter').bounding_box()['height']-height)<=1; reset.click(); expect(story).not_to_be_checked(); expect(shown).to_have_count(total)
    verify_control_sizes(page); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')

def check_publications_elsewhere(browser,base):
    """A shared address reveals its paper, Back keeps the choices, and the list is complete without scripting."""
    address=base+'publications/'; last=LISTED_PAPERS[-2]; total=len(PAPERS)+sum(p['kind']!='book' for p in LISTED_PAPERS)
    context=browser.new_context(viewport={'width':390,'height':844},reduced_motion='reduce'); page=context.new_page()
    context.route('**/*',lambda r:r.continue_() if of_site(r.request.url,base) else r.abort())
    shown=page.locator('#paper-years .paper-list>li:visible')
    try:
        page.goto(address+'#paper-'+last['id'],wait_until='load'); row=page.locator('#paper-'+last['id'])
        expect(row).to_be_focused(); expect(row).to_be_in_viewport()
        page.get_by_role('combobox',name='Topic',exact=True).select_option('exomoons'); expect(row).not_to_be_visible()
        page.evaluate('h=>{location.hash=""; location.hash=h}','#paper-'+last['id']); expect(shown).to_have_count(total); expect(row).to_be_focused(); expect(row).to_be_in_viewport()
        page.get_by_role('combobox',name='Topic',exact=True).select_option('exomoons'); chosen=shown.count(); assert 0<chosen<total
        view=shown.get_by_role('link',name=re.compile('^View: ')).first; target=view.evaluate('a=>a.href'); view.click(); page.wait_for_url(target)
        expect(page.locator(target[target.index('#'):])).to_be_in_viewport()
        page.go_back(wait_until='load'); expect(page.get_by_role('combobox',name='Topic',exact=True)).to_have_value('exomoons'); expect(shown).to_have_count(chosen)
    finally: context.close()
    context=browser.new_context(viewport={'width':390,'height':844},java_script_enabled=False); page=context.new_page()
    try:
        page.goto(address,wait_until='load'); expect(page.locator('.paper-filter')).not_to_be_visible(); expect(page.locator('#paper-years .paper-list>li:visible')).to_have_count(total)
    finally: context.close()
    print('PASS publications elsewhere',flush=True)

COURSES=json.loads((ROOT/'data/courses.json').read_text(encoding='utf-8'))
CAREER=json.loads((ROOT/'data/career.json').read_text(encoding='utf-8'))

def verify_dated_rows(rows,width):
    """The date is beside its line from 700px wide and above it on phones, and nothing sticks out."""
    for box in rows.evaluate_all("""es=>es.map(e=>{const [d,t]=[...e.children].map(c=>c.getBoundingClientRect());return [d.right<=t.left,d.bottom<=t.top+1,e.scrollWidth<=e.clientWidth]})"""):
        assert box==[width>=700,width<700,True],(width,box)

def verify_page_contents(page,width,name):
    """The section list of Teaching, Publications and About, from the first choice to the last."""
    if name=='teaching/':
        label='Teaching sections'; first={}
        for ident,institution in ((ids[0],i) for i,ids in course_groups().items()): first['institution-'+ident]=institution
        entries={'teaching-featured-title':'Featured projects',**first}
    elif name=='publications/':
        label='Publications sections'; years=sorted({p['year'] for p in (*PAPERS,*LISTED_PAPERS) if p.get('kind')!='book'},reverse=True)
        entries={'paper-search':'Search papers','books':'Book',**{f'year-{y}':str(y) for y in years}}
    else:
        label='About sections'; entries={'about':'Biography','positions':'Positions','honors':'Honors','collaborations':'Research collaborations','service':'Service','reviewing':'Reviewing','in-the-media':'In the media'}
    # Measure in the same step as the scroll: closing a course popup just before may still be returning the page to its button.
    outer,main,rail=page.evaluate("""()=>{scrollTo({top:0,behavior:'instant'});return ['.contents-layout','.contents-main','.research-contents'].map(s=>{const {x,y,width,height}=document.querySelector(s).getBoundingClientRect();return {x,y,width,height}})}""")
    if width>CONTENTS_BREAKPOINT: assert abs(rail['width']-CONTENTS_WIDTH)<=1 and abs(main['width']+20+rail['width']-outer['width'])<=1 and rail['x']>main['x']+main['width'],(outer,main,rail)
    else: assert abs(main['width']-outer['width'])<=1 and rail['y']+rail['height']<=main['y'],(outer,main,rail)
    for chosen in (list(entries)[1],list(entries)[-1]): verify_contents(page,width,label,list(entries),list(entries.values()),chosen)
    if name=='publications/':  # A search hides the book and the years without a match, and their links.
        page.get_by_role('searchbox',name='Search titles and authors').fill('TRAPPIST'); menu=page.locator('#page-links a:not([hidden])')
        expect(menu).to_have_text(['Search papers',*page.locator('#paper-years .paper-year:visible h2').all_inner_texts()]); assert menu.count()<len(entries)
        page.get_by_role('button',name='Show all',exact=True).click(); expect(menu).to_have_count(len(entries))
    page.evaluate("()=>{history.replaceState(null,'',location.pathname);document.activeElement.blur();scrollTo({top:0,behavior:'instant'})}")

DECLINED="try{localStorage.getItem('bq-analytics')||localStorage.setItem('bq-analytics','deny')}catch{}"
def as_answered(browser):
    """Every check but one plays a visitor who has turned analytics off, so no check is counted as a visit. Returns the plain way to open a context."""
    context,page=browser.new_context,browser.new_page
    def new_context(**options): c=context(**options); c.add_init_script(DECLINED); return c
    def new_page(**options): p=page(**options); p.add_init_script(DECLINED); return p
    browser.new_context,browser.new_page=new_context,new_page
    return context

def verify_analytics(new_context,base,width,height):
    """Visits are counted by default, without cookies where those need agreement, and not after a visitor turns it off. A stand-in answers for Google."""
    ident='G-TESTONLY1'; sent=[]
    def visitor(script=None):
        context=new_context(viewport={'width':width,'height':height},reduced_motion='reduce')
        if script: context.add_init_script(script)
        def route(r):
            if not of_site(r.request.url,base): sent.append(r.request.url); r.fulfill(content_type='text/javascript',body=''); return
            if r.request.resource_type!='document': r.continue_(); return
            answer=r.fetch(); r.fulfill(response=answer,body=re.sub(r'"analyticsMeasurementId": ?"[^"]*"',f'"analyticsMeasurementId":"{ident}"',answer.text()))
        context.route('**/*',route); return context,context.new_page()
    layer=lambda page: page.evaluate("()=>(window.dataLayer||[]).map(a=>JSON.parse(JSON.stringify([...a])))")
    google='https://www.googletagmanager.com/gtag/js?id='+ident; adverts={'ad_storage':'denied','ad_user_data':'denied','ad_personalization':'denied'}
    context,page=visitor()
    try:
        # Google gets the page, without what followed its address.
        page.goto(base+'publications/?from=private#year-2020',wait_until='load')
        page.wait_for_function('document.querySelector("script[src*=googletagmanager]")!==null'); page.wait_for_timeout(100); assert sent==[google],sent
        first=layer(page); assert first[0]==['consent','default',{'analytics_storage':'granted',**adverts}],first
        regional=first[1][2]; regions=regional.pop('region'); assert first[1][:2]==['consent','default'] and regional=={'analytics_storage':'denied',**adverts},first
        assert len(regions)==len(set(regions))==32 and {'DE','FR','IE','IS','LI','NO','GB','CH'}<=set(regions) and 'US' not in regions,regions
        setup=first[3]; assert setup[:2]==['config',ident] and setup[2]['page_location']==base+'publications/' and setup[2]['allow_google_signals'] is False and setup[2]['allow_ad_personalization_signals'] is False,setup
        # Opening a paper names the paper and the button; a search leaves no trace.
        page.get_by_role('searchbox',name='Search titles and authors').fill('TRAPPIST')
        link=page.locator('.paper-list>li:visible .postcard-links a').filter(has_text='arXiv').first; paper=link.evaluate("e=>e.closest('li').id.slice(6)")
        link.evaluate("e=>{e.addEventListener('click',x=>x.preventDefault());e.click()}")
        assert layer(page)[len(first):]==[['event','select_content',{'content_type':'paper: arXiv','content_id':paper}]],layer(page)
        assert 'TRAPPIST' not in json.dumps(layer(page)) and 'private' not in json.dumps(layer(page))
        # Privacy turns it off, here and in other tabs, and expires Google's cookies.
        other=context.new_page(); other.goto(base+'about/',wait_until='load'); assert other.evaluate(f"window['ga-disable-{ident}']") is False
        page.bring_to_front(); page.evaluate("()=>{document.cookie='_ga=1;path=/';document.cookie='_ga_TESTONLY1=1;path=/';document.cookie='other=1;path=/'}")
        page.locator('footer [data-privacy]').click(); dialog=page.get_by_role('dialog',name='Privacy & analytics'); status=dialog.locator('#analytics-status'); expect(status).to_have_text('Your visits are counted.')
        on=dialog.get_by_role('button',name='Count my visits',exact=True); off=dialog.get_by_role('button',name='Don’t count my visits',exact=True)
        for button in (on,off): verify_target(page,button,width,'analytics choice')
        off.click(); expect(status).to_have_text('Your visits are not counted.')
        assert page.evaluate('document.cookie')=='other=1' and page.evaluate(f"window['ga-disable-{ident}']") is True
        other.wait_for_function(f"window['ga-disable-{ident}']===true"); other.close()
        page.keyboard.press('Escape'); count=len(layer(page)); link.evaluate('e=>e.click()'); assert len(layer(page))==count
        sent.clear(); page.reload(wait_until='load'); assert not sent and layer(page)==[],sent
        # Choosing it again counts at once, and agrees to the cookies wherever the visitor is.
        page.locator('footer [data-privacy]').click(); on.click(); expect(status).to_have_text('Your visits are counted.')
        assert [x for x in layer(page) if x[0]=='consent']==[['consent','default',{'analytics_storage':'granted',**adverts}]],layer(page)
    finally: context.close()
    # A visitor who agrees while already counted without cookies.
    context,page=visitor()
    try:
        page.goto(base,wait_until='load'); page.locator('footer [data-privacy]').click(); page.get_by_role('button',name='Count my visits',exact=True).click()
        assert layer(page)[-1]==['consent','update',{'analytics_storage':'granted'}],layer(page)
    finally: context.close()
    # A browser that asks not to be tracked, or cannot keep the answer, is not counted.
    for script in ("Object.defineProperty(navigator,'globalPrivacyControl',{get:()=>true})","Object.defineProperty(navigator,'doNotTrack',{get:()=>'1'})","Object.defineProperty(window,'localStorage',{get:()=>{throw new Error('blocked')}})"):
        sent.clear(); context,page=visitor(script)
        try: page.goto(base,wait_until='load'); assert not sent and layer(page)==[],(script,sent)
        finally: context.close()
    print('PASS analytics, with a stand-in for Google',width,flush=True)

def verify_contact_delivery(browser,base,width,height):
    """Every answer of the delivery service, from a stand-in: no message ever leaves this computer."""
    endpoint=json.loads((ROOT/'data/config.json').read_text())['contactEndpoint']
    origin=urljoin(base,'/')
    context=browser.new_context(viewport={'width':width,'height':height},reduced_motion='reduce'); page=context.new_page()
    sent=[]; answer={}
    def route(r):
        if of_site(r.request.url,base): r.continue_(); return
        sent.append((r.request.method,r.request.url,r.request.all_headers().get('referer'),r.request.post_data or ''))
        if answer.get('drop'): r.abort(); return
        r.fulfill(status=answer['status'],headers={'Access-Control-Allow-Origin':'*'},content_type='application/json',body=json.dumps(answer['body']))
    context.route('**/*',route)
    values={'name':'Test Visitor','email':'visitor@example.edu','message':'A test message.'}
    try:
        page.goto(base+'about/',wait_until='load'); page.locator('.about-actions [data-contact]').click()
        dialog=page.get_by_role('dialog',name='Contact Billy Quarles'); form=dialog.locator('form'); send=dialog.get_by_role('button',name='Send message',exact=True); status=dialog.get_by_role('status')
        expect(dialog.locator('#contact-note')).to_contain_text('Formspree delivers your message to me.')
        send.click(); assert not sent,sent  # Empty fields stop the message.
        def fill():
            for key,value in values.items(): form.locator(f'[name={key}]').fill(value)
            form.locator('[name=subject]').select_option('Research collaboration')
        fill()
        for change,text in (({'status':422,'body':{'errors':[{'code':'TYPE_EMAIL','field':'email','message':'should be an email'}]}},'Please check your email address'),
                            ({'status':429,'body':{'error':'Too many requests'}},'Please try again in a few minutes'),
                            ({'status':503,'body':{}},'Please try again later'),
                            ({'status':403,'body':{'errors':[{'code':'INACTIVE','message':'Form not active'}]}},'Please try again another day'),
                            ({'status':200,'body':{'error':'Blocked'}},'Please try again another day'),
                            ({'drop':True},'Please check your connection')):
            answer.clear(); answer.update(change); before=len(sent); send.click()
            expect(status).to_contain_text(text); expect(status).to_contain_text('Your message is still in the form.'); assert len(sent)==before+1,sent
            assert {k:form.locator(f'[name={k}]').input_value() for k in values}==values
            expect(status).to_be_in_viewport(ratio=1); verify_readable(status)
            assert dialog.evaluate('e=>e.scrollWidth<=e.clientWidth')
            form.locator('[name=name]').press('End'); form.locator('[name=name]').press('Space'); expect(status).to_have_text(''); form.locator('[name=name]').fill(values['name'])
        answer.clear(); answer.update(status=200,body={'next':'/thanks'}); send.focus(); page.keyboard.press('Enter')
        expect(status).to_have_text('Thank you. Your message was sent.'); expect(send).to_be_focused(); expect(form.locator('[name=message]')).to_have_value('')
        method,url,referrer,body=sent[-1]
        # The domain restriction needs the origin; the page's path stays private.
        assert (method,url,referrer)==('POST',endpoint,origin),(method,url,referrer)
        for value in (*values.values(),'Research collaboration'): assert value in body,(value,body)
        count=len(sent); fill(); form.locator('[name=_gotcha]').evaluate("e=>{e.value='spam'}"); send.click(); expect(status).to_contain_text('could not be sent'); assert len(sent)==count
        page.keyboard.press('Escape'); page.locator('footer [data-privacy]').click()
        expect(page.get_by_role('dialog',name='Privacy & analytics')).to_contain_text('Formspree receives your name, email address, subject and message.')
        print('PASS contact form, with a stand-in for delivery',width,flush=True)
    finally: context.close()

def verify_raised(panel):
    """A border, a lit top edge, a shaded bottom edge and a shadow below; readable, and nothing sticks out."""
    style=panel.evaluate("e=>{const s=getComputedStyle(e);return {border:s.borderTopWidth,shadow:s.boxShadow,image:s.backgroundImage,fits:e.scrollWidth<=e.clientWidth}}")
    assert style['border']=='1px' and style['shadow'].count('inset')==2 and style['shadow'].count('rgb')==4 and style['image']=='none' and style['fits'],style
    for text in panel.locator('p:visible').all(): verify_readable(text)

def verify_about(page,width):
    main=page.locator('main'); expect(main.locator('h1')).to_have_text('Scientist & educator')
    expect(main.locator('.timeline h2')).to_have_text('Education'); expect(main.locator('.timeline strong')).to_have_text([r['degree'] for r in CAREER['education']])
    expect(main.locator('h2')).to_have_text(['Education','Positions','Honors','Research collaborations','Service','Reviewing','In the media'])
    # Education starts level with the first line of the biography, beside it, or follows it on phones.
    biography,box,heading=[main.locator(s).bounding_box() for s in ('.biography','.timeline','h1')]
    if width>600: assert abs(biography['y']-box['y'])<=1 and box['x']>=biography['x']+biography['width'] and heading['y']+heading['height']<=box['y'],(biography,box,heading)
    else: assert box['y']>=biography['y']+biography['height'],(biography,box)
    portrait=main.locator('.about-portrait img'); verify_image(page,portrait,'about portrait'); face=portrait.bounding_box(); assert abs(face['width']-face['height'])<=1,face
    # Below Education beside the biography, or at the top right of the biography on phones.
    if width>600: assert face['y']>=box['y']+box['height'] and abs(face['x']-box['x'])<=1 and face['x']+face['width']<=box['x']+box['width']+1,(face,box)
    else: assert abs(face['y']-biography['y'])<=8 and face['x']>=width/2 and face['x']+face['width']<=width,(face,biography)
    verify_raised(main.locator('.timeline'))
    expect(main.locator('#positions .record-list>li')).to_have_count(sum(r['kind']!='early' for r in CAREER['positions']))
    expect(main.locator('#service h3')).to_have_text([r['institution'] for r in CAREER['service']])
    verify_dated_rows(main.locator('#positions .record-list>li,#collaborations .record-list>li'),width)
    cv=main.get_by_role('link',name='View my CV',exact=True); assert urljoin(page.url,cv.get_attribute('href')).endswith('/about/cv/')
    contact=main.locator('.about-actions [data-contact]'); dialog=page.locator('#contact-dialog')
    for target in (cv,contact,*main.locator('.paper-profiles a').all()): verify_target(page,target,width,'About link'); verify_readable(target)
    expect(main.locator('.paper-profiles a')).to_have_text(['ORCID','Google Scholar','SciX library','Dimensions'])
    verify_open(page,dialog,contact,'about contact'); page.keyboard.press('Escape'); verify_closed(page,dialog,contact,'about contact')
    for sample in ('.record-date','.record-list h3','.record-list div>p'): verify_readable(main.locator(sample).first)

def verify_cv(page,width):
    main=page.locator('main'); expect(main.locator('h1')).to_have_text('Curriculum vitae')
    expect(page.locator('.header nav a[aria-current=page]')).to_have_text('About')
    for ident,count in (('publications',len(PAPERS)+len(LISTED_PAPERS)),('talks',len(RECORDS['talks'])),('grants',len(RECORDS['grants'])),('students',len(RECORDS['students'])),('media',len(MENTIONS)),('positions',len(CAREER['positions']))):
        expect(main.locator(f'#{ident} .cv-list>li')).to_have_count(count)
    verify_dated_rows(main.locator('.cv-list:not(.record-list-undated)>li'),width)
    targets=main.locator('#publications .cv-list a').evaluate_all("es=>es.map(e=>[e.textContent,e.getAttribute('href')])")
    assert sorted(map(tuple,targets))==sorted((p['title'],title_target(p)) for p in (*PAPERS,*LISTED_PAPERS)),targets
    index=main.locator('.record-index a'); expect(index).to_have_text(main.locator('h2').all_inner_texts())
    assert index.evaluate_all("es=>es.every(e=>document.querySelector(e.getAttribute('href')))")
    button=main.locator('[data-print]'); expect(button).to_have_text('Print or save as PDF')
    for target in (main.locator('.cv-back a'),button,*index.all()): verify_target(page,target,width,'CV link'); verify_readable(target)
    for sample in ('.record-date','.cv-list strong','.cv-list a'): verify_readable(main.locator(sample).first)
    page.evaluate('()=>{window.printed=0;window.print=()=>{window.printed++}}'); button.click(); assert page.evaluate('window.printed')==1

def verify_project_tiles(page,grid,width):
    """A project tile is a row: a small square cover, then its text. The credit of a cover opens over the whole tile."""
    from design_contract import PROJECT_COVER, PROJECT_TILE_HEIGHT
    cards=grid.locator('.project-card'); side=PROJECT_COVER[width>600]
    for card in cards.all():
        card.scroll_into_view_if_needed(); verify_image(page,card.locator('.project-art img'),'project cover')
        tile,cover,body=[x.bounding_box() for x in (card,card.locator('.project-art'),card.locator('h3'))]
        assert abs(cover['width']-side)<1 and abs(cover['height']-side)<1 and body['x']>=cover['x']+cover['width'],(tile,cover,body)
        assert tile['height']<=PROJECT_TILE_HEIGHT[width>600],(tile,card.inner_text())
    verify_artwork_states(page,grid,width)
    first=cards.filter(has=page.locator('.artwork-info')).first; first.scroll_into_view_if_needed()
    info=first.locator('.artwork-info'); info.focus(); info.press('Enter'); tile,panel=first.bounding_box(),first.locator('.artwork-overlay').bounding_box()
    assert panel['width']>=tile['width']-3 and panel['height']>=tile['height']-5,(tile,panel); page.keyboard.press('Escape')

def verify_plain_titles(page):
    """A paper's title beside its own buttons is no link and does not look like one: no underline, and the color of the text."""
    looks=page.locator('main :is(.postcard-title,.paper-list h3)').evaluate_all("""es=>es.filter(e=>e.checkVisibility()).map(e=>{const s=getComputedStyle(e), body=getComputedStyle(e.closest('.scientific-postcard')||document.body);
      return [e.textContent,!e.querySelector('a')&&!e.closest('a'),s.textDecorationLine==='none',s.color===body.color]})""")
    assert all(all(look[1:]) for look in looks),[l for l in looks if not all(l[1:])][:3]

def verify_one_look(page,name,width,theme):
    """Every page shares its title sizes, its smallest text and the fill of its main buttons."""
    verify_plain_titles(page)
    page.mouse.move(0,0)  # The pointer may still rest on a button from the page before, which would show its hover color.
    title,section=[min(most,max(least,share*page.evaluate('innerWidth'))) for least,share,most in (PAGE_TITLE,SECTION_TITLE)]
    found=page.evaluate("""()=>{const shown=e=>e.checkVisibility()&&!e.closest('.sr-only'), size=e=>parseFloat(getComputedStyle(e).fontSize), text=e=>e.textContent.trim().slice(0,40);
      return {h1:[...document.querySelectorAll('main h1:not(.hero h1)')].map(size),
        h2:[...document.querySelectorAll('main h2:not(.research-intro h2)')].filter(e=>shown(e)&&!e.matches('.research-layout .catalog-group>h2,.paper-year h2')).map(e=>[text(e),size(e)]),
        group:[...document.querySelectorAll('main .research-layout .catalog-group>h2,main .paper-year h2')].filter(shown).map(e=>[text(e),size(e)]),
        small:[...document.querySelectorAll('body *')].filter(e=>shown(e)&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())).filter(e=>size(e)<LEAST).map(e=>[text(e),size(e)]),
        fills:[...document.querySelectorAll('main .postcard-links a,main .dark-primary,main .project-card[data-category]:not([data-category=games]) .card-actions a,main .carousel-steps button,main .research-opportunity-actions>*,main .course-book a')].filter(e=>shown(e)&&!e.closest('.game-guide')).map(e=>getComputedStyle(e).backgroundColor)}}""".replace('LEAST',str(LEAST_TEXT_PX)))
    assert all(abs(v-title)<.1 for v in found['h1']),(name,width,title,found['h1'])
    assert all(abs(v-section)<.1 for _,v in found['h2']),(name,width,section,found['h2'])
    assert all(abs(v-GROUP_TITLE_PX)<.1 for _,v in found['group']),(name,width,found['group'])
    assert not found['small'],(name,width,found['small'][:8])
    assert set(found['fills'])<={MAIN_BUTTON[theme]},(name,theme,set(found['fills']))

def check_page(page,base,name,width,theme):
    expect(page.locator('html')).to_have_attribute('data-theme',theme)
    expect(page.locator('#theme-toggle')).to_have_attribute('data-preference',theme)
    assert page.evaluate('window.initialTheme')==theme
    if name=='research/':
        verify_research_layout(page,width)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    nav=page.get_by_role('navigation',name='Main navigation',exact=True)
    verify_menu(page,width); phone=open_menu(page)
    expect(nav).to_have_count(1)
    links=nav.get_by_role('link')
    expect(links).to_have_count(6)
    expect(links).to_have_text([label for label,_ in NAV])
    for link,(_,target) in zip(links.all(),NAV):
        assert urljoin(base+name,link.get_attribute('href'))==urljoin(base,target)
    expect(page.locator('.category-nav')).to_have_count(0)
    contact=page.locator('.header [data-contact]'); toggle=page.locator('#theme-toggle')
    if width>1100: assert links.last.bounding_box()['x']+links.last.bounding_box()['width']<=contact.bounding_box()['x']<toggle.bounding_box()['x']
    page.locator('.brand').focus()
    for target in ([*links.all(),contact,toggle] if width>1100 else [*[page.locator('#menu-toggle')]*phone,contact,toggle,*links.all()]):
        page.keyboard.press('Tab');expect(target).to_be_focused()
    footer=page.locator('footer')
    expect(footer).to_contain_text('v'+(ROOT/'VERSION').read_text().strip())
    expect(footer.get_by_role('link',name='GitHub',exact=True)).to_have_attribute('href','https://github.com/saturnaxis')
    for target in [*links.all(),page.locator('.header [data-contact]'),page.locator('#theme-toggle'),*footer.locator('a:visible,button:visible').all()]:
        verify_target(page,target,width,'visible navigation or course control')
    # Explicitly trigger lazy loading before requiring successful decoding.
    for img in page.locator('img:visible').all():
        verify_image(page,img,name or 'home')
    page.evaluate('window.scrollTo(0,0)')
    for selector,dialog in (('.header [data-contact]','#contact-dialog'),('footer [data-privacy]','#privacy-dialog'),('footer [data-contact]','#contact-dialog')):
        opener=page.locator(selector);d=page.locator(dialog)
        expect(opener).to_have_count(1)
        verify_open(page,d,opener,selector);page.keyboard.press('Escape');verify_closed(page,d,opener,selector)
    if name=='research/':
        assert open_folds(page,width)==1
        verify_research_navigation(page,width,[(ident,r['title']) for ident,r in RESEARCH.items()])
        controls=page.locator('#leo-controls'); expect(controls).to_be_visible()
        expect(controls.locator('#leo-selectors button')).to_have_count(7)
        anchors=page.locator('[data-leo-star]').evaluate_all("nodes=>nodes.map(n=>[n.getAttribute('cx'),n.getAttribute('cy')])")
        data=page.locator('#leo-data').evaluate('e=>JSON.parse(e.textContent)')
        for star in data['stars']:
            if not star['theme']: continue
            t=star['theme']; record=RESEARCH[t]
            button=controls.locator('[data-leo-select="'+star['id']+'"]')
            button.focus(); page.keyboard.press('Enter')
            expect(button).to_have_attribute('aria-pressed','true')
            expect(controls.locator('#leo-detail-title')).to_have_text(record['title'])
            expect(controls.locator('#leo-detail-link')).to_have_attribute('href',t+'/')
            expect(controls.locator('#leo-detail-text')).to_contain_text(f'I have {sum(t in p["themes"] for p in (*PAPERS,*LISTED_PAPERS))} papers on this topic.')
            detail=controls.locator('#leo-topic-content'); expect(detail).to_be_visible()
            for key,heading in [('projects','Research projects'),('references','Research guides and methods')]:
                expected=[(PROJECTS[i]['title'],PROJECTS[i]['homepage'] or PROJECTS[i]['repo']) for i in record.get(key,[])]
                section=detail.locator('section').filter(has=page.get_by_role('heading',name=heading,exact=True))
                expect(section).to_have_count(int(bool(expected)))
                links=section.locator('li a')
                expect(links).to_have_count(len(expected))
                if expected:
                    expect(links).to_have_text([title for title,_ in expected])
                for link,(title,href) in zip(links.all(),expected):
                    expect(link).to_have_attribute('href',href)
                    expect(link).to_have_attribute('target','_blank')
                    expect(link).to_have_attribute('rel','noopener noreferrer')
                    expect(link).to_have_accessible_name(title+' (opens in new tab)')
            picks=data['details'][t]['papers']; cards=detail.locator('.scientific-postcard[data-postcard-variant="contextual"]')
            expect(cards).to_have_count(len(picks)); expect(detail.locator('.paper-reason')).to_have_text([p['reason'] for p in picks])
            for card,pick in zip(cards.all(),picks): expect(card.locator('.postcard-title')).to_have_text(pick['title']); verify_action_bar(card)
            verify_readable(detail.locator('.paper-reason').first)
            # The reason stands above its card and both use the full width.
            for (rx,rb),(cx,cy,cw),lw in detail.locator('li:has(>.paper-reason)').evaluate_all('''es=>es.map(e=>{const [r,c]=['.paper-reason','.scientific-postcard'].map(s=>e.querySelector(s).getBoundingClientRect());return [[r.x,r.bottom],[c.x,c.y,c.width],e.getBoundingClientRect().width]})'''):
                assert abs(rx-cx)<=1 and rb<=cy and abs(cw-lw)<=1,(t,width,rx,rb,cx,cy,cw,lw)
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        # Playwright scrolls each button into view, smoothly, and under load WebKit still moved when the click came. A person
        # clicks what stands still, so these clicks go without the animation.
        page.emulate_media(reduced_motion='reduce')
        controls.locator('[data-leo-select="algieba"]').click()
        related=controls.locator('#leo-topic-content').get_by_role('button',name=RESEARCH['circumbinary-planets']['title'],exact=True)
        related.click(); expect(controls.locator('[data-leo-select="adhafera"]')).to_be_focused()
        controls.locator('[data-leo-select="algieba"]').click()
        expect(page.locator('.leo-shared[visibility=visible]')).to_have_count(sum('circumstellar-planets' in (e['source'],e['target']) for e in data['shared']))
        controls.locator('[data-leo-select="algenubi"]').click()
        expect(page.locator('.leo-shared[visibility=visible]')).to_have_count(sum('habitability-climate' in (e['source'],e['target']) for e in data['shared']))
        controls.locator('[data-leo-select="regulus"]').click()
        verify_leo_selection(controls,"regulus",data)
        expect(page.locator('.leo-shared[visibility=visible]')).to_have_count(0); page.emulate_media(reduced_motion='no-preference')
        expect(controls.locator('#leo-topic-content')).not_to_be_visible()
        verify_leo_transitions(controls,data)
        # The sidebar remains ordinary navigation; the adjacent glance panel is a
        # progressive enhancement, with complete previews still below the graph.
        assert page.locator('main h1').evaluate('e=>parseFloat(getComputedStyle(e).fontSize)')<=52
        assert page.locator('.research-main').evaluate('e=>parseFloat(getComputedStyle(e).fontSize)')>=RESEARCH_BODY_PX
        catalog={p['id']:p for p in PROJECTS.values() if p['category']=='research'}
        assert page.locator('.project-card[data-category=research]').count()==len(catalog)==8
        actions=page.locator('.project-card[data-category=research] a[data-launch]')
        expect(actions).to_have_count(len(catalog))
        assert {a.get_attribute('data-launch'):a.get_attribute('href') for a in actions.all()}=={i:p['homepage'] or p['repo'] for i,p in catalog.items()}
        for card in page.locator('.project-card[data-category=research]').all():
            expect(card).to_be_visible()
        verify_project_tiles(page,page.locator('#project-grid'),width)
        from design_contract import RESEARCH_SECTIONS
        positions=[page.locator('#'+ident).evaluate('e=>e.getBoundingClientRect().top+scrollY') for ident in RESEARCH_SECTIONS]
        assert all(a<b for a,b in zip(positions,positions[1:])), positions
        featured=json.loads((ROOT/'data/research-featured.json').read_text())
        for paper in (next(p for p in PAPERS if p['id']==i) for i in featured):
            columns=verify_story_postcard(page.locator('#paper-'+paper['id']),paper)
            if width in (1440,390,320): assert columns==(width==1440),(paper['id'],width,'columns')
        glance=page.locator('#leo-glance')
        if width==1440:
            expect(glance).to_be_visible()
            graph=page.locator('#leo-visualization')
            assert glance.bounding_box()['x']>=graph.bounding_box()['x']+graph.bounding_box()['width']
            item=next(s for s in data['stars'] if s.get('theme')=='exomoons')
            controls.locator('[data-leo-select="'+item['id']+'"]').click()
            expect(glance.locator('h3')).to_have_text(RESEARCH['exomoons']['title'])
            expect(glance.locator('[data-paper-detail]')).to_have_count(len(data['details']['exomoons']['papers']))
            assert set(glance.locator('[data-paper-detail]').evaluate_all('es=>es.map(e=>e.dataset.paperDetail)'))=={p['id'] for p in data['details']['exomoons']['papers']}
            opener=glance.locator('[data-paper-detail]').first
            verify_target(page,opener,width,'contextual rail publication')
            verify_open(page,page.locator('#paper-dialog'),opener,'contextual rail publication')
            page.keyboard.press('Escape');verify_closed(page,page.locator('#paper-dialog'),opener,'contextual rail publication')
            # A paper without a story opens the same popup, and its Cite button works there.
            studies={p['id'] for p in PAPERS}
            theme,other=next(((t,p) for t,d in data['details'].items() for p in d['papers'] if p['id'] not in studies),(None,None))
            if other:
                controls.locator('[data-leo-select="'+next(s['id'] for s in data['stars'] if s['theme']==theme)+'"]').click()
                opener=glance.locator(f'[data-paper-detail="{other["id"]}"]'); dialog=page.locator('#paper-dialog'); verify_open(page,dialog,opener,'listed paper')
                expect(dialog.locator('.postcard-title')).to_have_text(other['title']); verify_action_bar(dialog.locator('.scientific-postcard'))
                page.keyboard.press('Escape'); verify_closed(page,dialog,opener,'listed paper')
            controls.locator('[data-leo-select="regulus"]').click()
            expect(glance.locator('[data-paper-detail]')).to_have_count(0)
        else:
            expect(glance).not_to_be_visible()
        verify_explorer(page,width,data)
        verify_control_sizes(page)
        verify_landing_tasks(page,width)
        expect(page.locator('#leo-visualization')).to_be_visible()
        assert anchors==page.locator('[data-leo-star]').evaluate_all("nodes=>nodes.map(n=>[n.getAttribute('cx'),n.getAttribute('cy')])")
    if name=='teaching/':
        expect(page.locator('.teaching-intro img')).to_be_visible()
        assert open_folds(page,width)==2  # Every university but the present one.
        media=page.locator('.unk-media')
        expect(media).to_have_count(1)
        if (ROOT/'assets/media/teaching/UNK_lab_video_web.mp4').is_file():
            video=media.locator('video')
            expect(video).to_have_attribute('preload','none')
            assert video.get_attribute('controls') is not None and video.get_attribute('autoplay') is None
            assert video.evaluate('v=>v.paused')
        else:
            expect(media).to_contain_text('Video unavailable')
            expect(media.locator('img')).to_be_visible()
        grid=page.locator('.teaching-action-grid')
        expect(grid.locator('.teaching-feature')).to_have_count(4)
        expect(grid.locator('.teaching-dashboard-tile')).to_have_attribute('href','../teaching/dashboard/')
        assert grid.evaluate("e=>getComputedStyle(e).gridTemplateColumns.split(' ').length")== (5 if width>1000 else 2 if width>480 else 1)
        for target in grid.locator('a:not(.artwork-overlay a),button:not(.artwork-info):not(.artwork-dismiss)').all():
            verify_target(page,target,width,'featured project control')
        verify_artwork_states(page,grid,width)
        for opener in grid.locator('[data-project-detail]').all():
            dialog=page.locator('#project-dialog');verify_open(page,dialog,opener,'featured teaching')
            expect(dialog.locator('#project-launch')).to_have_attribute('data-launch',opener.get_attribute('data-project-detail'))
            page.keyboard.press('Escape');verify_closed(page,dialog,opener,'featured teaching')
        expect(page.locator('#search')).to_have_count(0)
        courses=page.locator('.course-grid')
        groups=course_groups()
        expect(courses).to_have_count(len(groups))
        sections=page.locator('.teaching-institution')
        expect(sections.locator('h2')).to_have_text(list(groups))
        for grid, (institution, ids) in zip(courses.all(), groups.items()):
            cards=grid.locator('.course-card')
            expect(cards).to_have_count(len(ids))
            assert cards.evaluate_all('cards=>cards.map(c=>c.id)')==ids, institution
            assert grid.evaluate("e=>getComputedStyle(e).gridTemplateColumns.split(' ').length")==course_columns(institution,width), institution
        for grid, (institution, ids) in zip(courses.all(), groups.items()):
            opener=grid.locator('[data-course-detail]').first
            dialog=page.locator('#course-dialog')
            verify_open(page,dialog,opener,institution)
            expect(dialog.locator('#course-detail-title')).to_have_text(opener.inner_text().split('›')[0].strip())
            if institution!='East Texas A&M University': expect(dialog.locator('.course-resource')).to_have_count(0)
            page.keyboard.press('Escape');verify_closed(page,dialog,opener,institution)
        expect(courses.locator('.course-resource')).to_have_count(0)
        expect(courses.locator('.course-status')).to_have_text('Offered Spring 2027')
        # A tile leads straight to its textbook; everywhere else it still opens the details.
        books=[c['id'] for c in COURSES if 'primary' in c.get('resource_roles',{}).values()]; links=courses.locator('.course-book a')
        assert links.evaluate_all("es=>es.map(e=>e.closest('.course-card').id)")==books and len(books)==4,books
        page.mouse.move(0,0)  # The pointer still rests where it touched a cover, and a button may come to lie under it and show its hover color.
        for link in links.all():
            expect(link).to_have_accessible_name(re.compile(r'^Open textbook: .+ \(opens in new tab\)$')); verify_readable(link)
            assert link.evaluate("""e=>{e.closest('.course-card').scrollIntoView({block:'center',behavior:'instant'});const at=(r,x,y)=>document.elementFromPoint(r.left+x*r.width,r.top+y*r.height),b=e.getBoundingClientRect(),c=e.closest('.course-card').getBoundingClientRect();return [at(b,.5,.5)===e,!!at(c,.95,.5)?.closest('.course-detail')]}""")==[True,True],link.get_attribute('href')
            expect(link).to_have_css('background-color',MAIN_BUTTON[theme])
        for target in courses.locator('a').all():
            verify_target(page,target,width,'visible navigation or course control')

    if name=='teaching/dashboard/':
        cards=page.locator('.project-card');expect(cards).to_have_count(14)
        filters=page.locator('[data-filter]');expect(filters).to_have_count(6)
        for button in filters.all():
            button.click();theme_group=button.get_attribute('data-filter')
            count=14
            if theme_group!='all': count=sum(c.get_attribute('data-theme-group')==theme_group for c in cards.all())
            expect(page.locator('.project-card:visible')).to_have_count(count)
            expect(page.locator('#result-count')).to_have_text(f'{count} project'+('' if count==1 else 's'))
            expect(button).to_have_attribute('aria-pressed','true')
            verify_target(page,button,width,'dashboard filter')
        filters.first.click();verify_project_tiles(page,page.locator('#project-grid'),width);search=page.locator('#search');search.fill('zz-no-results');expect(page.locator('#empty')).to_be_visible();search.fill('');expect(page.locator('.project-card:visible')).to_have_count(14)
        opener=cards.last.locator('[data-project-detail]').first;dialog=page.locator('#project-dialog');verify_open(page,dialog,opener,'cross-listed game');page.keyboard.press('Escape');verify_closed(page,dialog,opener,'cross-listed game')
    if name=='games/':
        grid=page.locator('.games-catalog .project-grid')
        expect(grid).to_have_count(1)
        expect(grid.locator('.project-card')).to_have_count(3)
        columns,room=grid.evaluate("e=>[getComputedStyle(e).gridTemplateColumns.split(' ').filter(c=>parseFloat(c)).length,e.clientWidth]")
        assert columns==(1 if width<=600 else min(3,(room+GAME_TILE[1])//sum(GAME_TILE))),(width,columns)
        cards=grid.locator('.project-card').all()
        rows={}
        for card in cards:
            box=card.evaluate("e=>{const r=e.getBoundingClientRect(),a=e.querySelector('.card-actions').getBoundingClientRect();return {y:e.offsetTop,height:r.height,bottom:a.bottom-r.top}}")
            rows.setdefault(round(box['y']),[]).append((box['height'],box['bottom']))
        for row in rows.values():
            assert max(x[0] for x in row)-min(x[0] for x in row)<1,row
            assert max(x[1] for x in row)-min(x[1] for x in row)<1,row
        expect(page.locator('main .search')).to_have_count(0)
        verify_games(page,grid,width)
        verify_guides(page,base,width)
    for search in page.locator('.search input').all():
        ratio=search.evaluate(r'''e=>{const lum=c=>{const v=c.match(/\d+/g).slice(0,3).map(x=>{x=Number(x)/255;return x<=.04045?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]};const a=lum(getComputedStyle(e,'::placeholder').color),b=lum(getComputedStyle(e).backgroundColor);return (Math.max(a,b)+.05)/(Math.min(a,b)+.05)}''')
        assert ratio>=4.5,ratio
    if not name:
        actions=page.locator('.hero .actions a'); expect(actions).to_have_text(['View my CV','Work with me','GitHub'])
        assert [urljoin(base,a.get_attribute('href')) for a in actions.all()][:2]==[base+'about/cv/',base+'research/#research-opportunities']
        for action in actions.all(): verify_target(page,action,width,'hero action'); verify_readable(action)
        portrait=page.locator('.portrait img')
        assert portrait.evaluate('e=>e.naturalWidth===e.naturalHeight && Math.abs(e.clientWidth-e.clientHeight)<=1')
        # The artwork must be a continuous hero background, not a separate panel.
        assert page.locator('.hero').evaluate("e=>{const s=getComputedStyle(e);return s.backgroundImage.includes('linear-gradient') && s.backgroundImage.includes('url(') && s.backgroundRepeat.split(', ').every(r=>r==='no-repeat')}")
        assert page.locator('.hero-inner').evaluate("e=>getComputedStyle(e,'::before').backgroundImage==='none'")
        if width>900:
            assert page.locator('.portrait').evaluate("e=>getComputedStyle(e).alignSelf==='center'")
        assert page.locator('.hero-copy').evaluate("e=>getComputedStyle(e).backgroundColor==='rgba(0, 0, 0, 0)'")
        expect(page.locator('#recent-activity article')).to_have_count(6)
        expect(page.locator('#recent-activity article[id^=paper-]')).to_have_count(4)
        assert page.locator('main > section').evaluate_all('s=>s.map(e=>e.id)')==list(HOME_SECTIONS)
        check_media_carousel(page,width,MENTIONS[:NEWEST_MEDIA])
        more=page.locator('#in-the-media .carousel-more a'); expect(more).to_have_text(f'See all {len(MENTIONS)} articles and videos')
        assert urljoin(base,more.get_attribute('href'))==base+'about/#in-the-media'; verify_target(page,more,width,'link to all media coverage')
        verify_home_artwork(page, theme)
    if name in ('teaching/','publications/','about/'): verify_page_contents(page,width,name)
    if name=='publications/': verify_publications(page,width)
    if name=='about/cv/': verify_cv(page,width)
    if name=='about/':
        verify_about(page,width)
        check_media_carousel(page,width,MENTIONS); expect(page.locator('.carousel-more')).to_have_count(0)

# What one process can check on its own. Together the parts are the whole suite.
PARTS=(*(f'{theme}-{group}' for theme in THEMES for group in ('research','other')),'journeys')
def in_part(part,theme,name):
    """Research and the pages under it are one group, every other page the second. No part means everything."""
    return part is None or part==f"{theme}-{'research' if name.startswith('research/') else 'other'}"

FIRST_THEME="new MutationObserver(()=>{if(document.documentElement?.dataset.theme && !window.initialTheme) window.initialTheme=document.documentElement.dataset.theme}).observe(document,{subtree:true,attributes:true,attributeFilter:['data-theme']});"

def verify_bands(page,name,theme):
    """The two long pages have a tint behind every other section, across the window and down to the footer; the other pages have none."""
    bands=page.locator('main .band'); expect(bands).to_have_count(len(BANDS.get(name,())))
    if name not in BANDS: return
    assert [b.locator('h2').first.inner_text() for b in bands.all()]==list(BANDS[name])
    for state in bands.evaluate_all("""es=>es.map(e=>{const s=getComputedStyle(e),card=e.querySelector('article'),c=getComputedStyle(card).backgroundColor;
        return {tint:s.borderImageSource,out:parseFloat(s.borderImageOutset.split(' ').at(-1)),plain:!e.previousElementSibling?.matches('.band')&&!e.nextElementSibling?.matches('.band'),blends:s.borderImageSource.includes(c)||c==='rgba(0, 0, 0, 0)'}})"""):
        assert BAND[theme] in state['tint'] and state['out']>0 and state['plain'] and not state['blends'],(name,theme,state)
    end=page.evaluate("()=>document.querySelector('footer').getBoundingClientRect().top-[...document.querySelectorAll('.band')].at(-1).getBoundingClientRect().bottom")
    assert abs(end)<=1,(name,theme,'the last band ends at the footer',end)
    for text in bands.locator('h2,.catalog-group>h3,.lead,.section-heading p,:scope>p').all():
        if text.is_visible(): verify_readable(text)

def verify_printed(target):
    """Text inside a closed section that only the print styles show. Playwright calls it hidden in WebKit, so the page itself is asked."""
    assert target.evaluate('e=>e.checkVisibility()&&e.getBoundingClientRect().height>0'),target

def check_missing_page(browser,base,width,height):
    """An address that does not exist, at any depth, shows a complete page that leads back to the site."""
    context=browser.new_context(viewport={'width':width,'height':height},color_scheme='dark'); context.add_init_script(FIRST_THEME); page=context.new_page(); wrong=[]; external=[]
    def route(r):
        if of_site(r.request.url,base): r.continue_()
        else: external.append(r.request.url); r.abort()
    context.route('**/*',route)
    page.on('pageerror',lambda e: wrong.append(str(e)))
    page.on('response',lambda r: wrong.append(f'{r.status} {r.url}') if r.status>=400 and r.request.resource_type!='document' else None)
    try:
        page.goto(base,wait_until='load')
        for theme,name in zip(THEMES,('blog-1','post/an-old-entry/more/')):
            choose_theme(page,theme)
            response=page.goto(base+name,wait_until='load'); assert response.status==404,(name,response.status)
            expect(page.locator('main h1')).to_have_text('Page not found'); expect(page).to_have_title(re.compile('^Page not found'))
            verify_one_look(page,name,width,theme); check_page(page,base,name,width,theme); verify_control_sizes(page)
            actions=page.locator('#not-found a'); expect(actions).to_have_text(['Go to the home page','Search my papers'])
            for link in actions.all(): verify_target(page,link,width,'missing page'); verify_readable(link)
            tiles=page.locator('#projects .category'); expect(tiles).to_have_count(4)
            assert [a.evaluate('a=>a.href') for a in [*actions.all(),*tiles.all()]]==[base+p for p in ('','publications/','teaching/','research/','publications/','games/')]
            expect(page.locator('main [aria-current],.header [aria-current]')).to_have_count(0)
            for link,target in ((actions.first,base),(tiles.first,base+'teaching/')):
                page.goto(base+name,wait_until='load')
                with page.expect_navigation(url=target) as arrived: link.click()
                assert arrived.value.ok
            assert not wrong,wrong; assert not external,external
        print('PASS missing page',width,flush=True)
    finally: context.close()

def run(base,viewports=VIEWPORTS,focused=None,part=None,engine='chromium'):
    """All pages in both themes and then the journeys, or one of these parts."""
    themes=THEMES if part is None else tuple(t for t in THEMES if part.startswith(t+'-')); journeys=part in (None,'journeys')
    with sync_playwright() as p:
        browser=launch(p,engine)
        print(engine,browser.version,flush=True)
        fresh_context=as_answered(browser)
        for width,height in viewports if themes else ():
            context=browser.new_context(viewport={'width':width,'height':height},color_scheme='dark')
            context.add_init_script(FIRST_THEME)
            page=context.new_page();failures=[];external=[];label=f'http-{width}-teaching'
            def route(r):
                if not of_site(r.request.url,base): external.append(r.request.url);r.abort();return
                r.continue_()
            context.route('**/*',route)
            page.on('pageerror',lambda e: failures.append(str(e)))
            page.on('response',lambda r: failures.append(f'{r.status} {r.url}') if r.status>=400 else None)
            # A dropped or truncated response has no HTTP error status. Navigation
            # legitimately cancels unfinished loads, which Chromium reports as ERR_ABORTED.
            page.on('requestfailed',lambda r: failures.append(f'{r.failure} {r.url}') if r.url.startswith(base) and r.failure!='net::ERR_ABORTED' else None)
            start_trace(page)
            try:
                response=page.goto(base+'teaching/');assert response and response.ok;page.wait_for_url(base+'teaching/')
                for theme in themes:
                    choose_theme(page,theme)
                    for name in (focused_routes(focused, tuple('research/'+i+'/' for i in RESEARCH)) if focused is not None else (*PAGES,*research_cases(width,theme))):
                        if not in_part(part,theme,name): continue
                        label=f'http-{width}x{height}-{theme}-{name or "home"}'
                        response=page.goto(base+name,wait_until='load')
                        assert response and response.ok
                        verify_one_look(page,name,width,theme); verify_bands(page,name,theme)
                        if name in RECORD_ROUTES: check_records(page,base,name,width,theme)
                        elif name.startswith("research/") and name!="research/":
                            check_research(page,base,name,theme)
                        else: check_page(page,base,name,width,theme)
                        assert not failures,failures
                        assert not external,external
                        print('PASS',label,flush=True)
            except BaseException:
                print('FAIL',label,'url=',page.url,'errors=',failures,'external=',external,flush=True)
                finish_trace(page,label,True);raise
            else:finish_trace(page,label)
            finally:context.close()
        for width,height in viewports if journeys else ():
            if focused is None: check_study_links(browser,base,width,height)
            if focused is None: check_explorer_journey(browser,base,width,height)
            if focused is None: check_steady_and_print(browser,base,width,height)
            if focused is None: check_missing_page(browser,base,width,height)
            if focused in (None,'research/talks/') and width in (1440,390): check_talk_player(browser,base,width,height)
            if focused is None and width==390: check_player_referrer(browser,base,width,height)
            if focused in (None,'teaching/') and width==390: check_folds(browser,base)
            if focused in (None,'about/'): verify_contact_delivery(browser,base,width,height)
            if focused in (None,'publications/'): verify_analytics(fresh_context,base,width,height)
            if focused in (None,'games/') and width==390: check_games_elsewhere(browser,base)
            if focused in (None,'publications/') and width==390: check_publications_elsewhere(browser,base)
        browser.close()
def check_folds(browser,base):
    """On a phone a link to a closed section opens it, a wider window opens every section, and paper and scripting turned off show them all."""
    context=browser.new_context(viewport={'width':390,'height':844},reduced_motion='reduce'); page=context.new_page(); folds=page.locator('details.fold')
    context.route('**/*',lambda r:r.continue_() if of_site(r.request.url,base) else r.abort())
    try:
        page.goto(base+'teaching/',wait_until='load'); expect(folds).to_have_count(2); expect(page.locator('details.fold[open]')).to_have_count(0)
        page.locator('#contents-toggle').click(); link=page.locator('#page-links a').last; title=page.locator(link.evaluate('a=>a.hash')); link.click()
        expect(folds.last).to_have_js_property('open',True); expect(folds.first).to_have_js_property('open',False); expect(title).to_be_in_viewport()
        page.emulate_media(media='print'); verify_printed(page.locator('.course-card').nth(9)); page.emulate_media(media='screen'); expect(folds.first).to_have_js_property('open',False)
        page.set_viewport_size({'width':844,'height':390}); expect(page.locator('details.fold[open]')).to_have_count(2)
        page.set_viewport_size({'width':390,'height':844}); expect(page.locator('details.fold[open]')).to_have_count(2)  # What is being read does not close.
        # From another page: the address names the section, or a course inside it.
        page.goto(base+'research/#research-resources',wait_until='load'); expect(folds).to_have_js_property('open',True); expect(page.locator('#research-resources-title')).to_be_in_viewport()
        course=[c['id'] for c in COURSES if c['institution']=='Valdosta State University'][-1]
        page.goto(base+'teaching/#'+course,wait_until='load'); expect(folds.first).to_have_js_property('open',True); expect(page.locator('#'+course)).to_be_in_viewport()
    finally: context.close()
    context=browser.new_context(viewport={'width':390,'height':844},java_script_enabled=False); page=context.new_page()
    try:
        page.goto(base+'teaching/',wait_until='load'); expect(page.locator('details.fold[open]')).to_have_count(2); expect(page.locator('.header nav a:visible')).to_have_count(6); expect(page.locator('#menu-toggle')).not_to_be_visible()
    finally: context.close()
    print('PASS folded sections',flush=True)

def check_study_links(browser,base,width,height):
    """Shared addresses, filters, Back and pages without scripting, using a private long list."""
    from postcard_fixtures import theme_document, study_records
    from scripts.publication_merge import scholarly_links
    records=study_records(); address=base+'research/exomoons/'; selector=lambda r:'#paper-'+r['id']
    def serve(context):
        def route(r):
            if r.request.url.split('#')[0]==address: r.fulfill(content_type='text/html',body=theme_document())
            elif of_site(r.request.url,base): r.continue_()
            else: r.abort()
        context.route('**/*',route)
    def in_view(page,record):
        page.wait_for_function('''s=>{const e=document.querySelector(s),r=e.getBoundingClientRect();return !e.hidden&&r.top>=0&&r.top<innerHeight/2}''',arg=selector(record))
    context=browser.new_context(viewport={'width':width,'height':height},reduced_motion='reduce'); serve(context)
    page=context.new_page(); cards=page.locator('.theme-postcards > article:visible'); entries=page.locator('.study-index li:visible')
    count=page.locator('#study-count'); search=page.get_by_role('searchbox',name='Search titles and authors'); video=page.get_by_role('checkbox',name='Has video')
    try:
        # A shared address works on first load and keyboard reading continues from the study.
        page.goto(address+selector(records[6]),wait_until='load')
        in_view(page,records[6]); expect(page.locator(selector(records[6]))).to_be_focused()
        page.keyboard.press('Tab')
        assert page.evaluate('s=>document.querySelector(s).contains(document.activeElement)',selector(records[6]))
        expect(cards).to_have_count(len(records)); expect(count).to_have_text(f'{len(records)} studies')
        verify_target(page,search,width,'study search')
        # Search ignores accents and case, and keeps the index in step.
        search.fill('BRISENO seven')
        expect(cards).to_have_count(1); expect(entries).to_have_count(1); expect(count).to_have_text(f'1 of {len(records)} studies')
        search.fill('zz-no-match'); expect(cards).to_have_count(0); expect(count).to_contain_text('No studies match')
        # An address for a filtered study shows it again.
        page.evaluate('h=>{location.hash=h}',selector(records[1]))
        in_view(page,records[1]); expect(search).to_have_value(''); expect(cards).to_have_count(len(records))
        with_video=[r for r in records if 'video' in r]
        video.check(); expect(cards).to_have_count(len(with_video)); expect(entries).to_have_count(len(with_video))
        # Leaving and returning keeps the filter and the reading position.
        last=page.locator(selector(with_video[-1])); last.scroll_into_view_if_needed()
        page.evaluate('s=>document.querySelector(s).scrollIntoView()',selector(with_video[-1]))
        position=page.evaluate('scrollY'); assert position>0
        page.evaluate('u=>{location.href=u}',base+'publications/'); page.wait_for_url(base+'publications/')
        page.go_back(wait_until='load'); expect(video).to_be_checked(); expect(cards).to_have_count(len(with_video))
        page.wait_for_function('y=>Math.abs(scrollY-y)<=2',arg=position)
        # The compact Home card opens in place; a modified click opens the study page.
        page.goto(base,wait_until='load')
        opener=page.locator('[data-paper-detail]').first; target=opener.evaluate('a=>a.href')
        with context.expect_page() as opened: opener.click(modifiers=['ControlOrMeta'])
        opened.value.wait_for_url(target); opened.value.close(); expect(page.locator('#paper-dialog')).not_to_be_visible()
        opener.click(); expect(page.locator('#paper-dialog')).to_be_visible(); assert page.url==base
        expect(page.locator('#paper-dialog').get_by_role('link',name=re.compile('^(Study page|View)'))).to_have_count(0)
    finally: context.close()
    context=browser.new_context(viewport={'width':width,'height':height},java_script_enabled=False); serve(context); page=context.new_page()
    try:
        page.goto(address,wait_until='load')
        expect(page.locator('.study-filter')).not_to_be_visible()
        expect(page.locator('.theme-postcards > article:visible')).to_have_count(len(records))
        page.locator('.study-index a').nth(4).click(); expect(page).to_have_url(address+selector(records[4]))
        context.unroute_all(); context.route('**/*',lambda r:r.continue_() if of_site(r.request.url,base) else r.abort())
        page.goto(base,wait_until='load'); expect(page.locator('.carousel-steps')).not_to_be_visible()
        final=page.locator('.mention a').last; final.focus(); expect(final).to_be_in_viewport()  # The track scrolls without scripting.
        # Buttons that need scripting are not offered, and everything else is there.
        for name,rows in (('about/','#positions .record-list>li'),('about/cv/','#publications .cv-list>li'),('publications/','#page-links a'),('teaching/','#page-links a')):
            page.goto(base+name,wait_until='load'); expect(page.locator(rows).last).to_be_visible()
            if name.startswith('about'): expect(page.locator('main button:visible')).to_have_count(0)
            if '#page-links' in rows: expect(page.locator('#contents-toggle')).not_to_be_visible(); expect(page.locator('[href="#paper-search"]:visible')).to_have_count(0)
        page.goto(base,wait_until='load')
        opener=page.locator('[data-paper-detail]').first; ident=opener.get_attribute('data-paper-detail')
        opener.click(); page.wait_for_url('**/research/*/#paper-'+ident); expect(page.locator('#paper-'+ident)).to_be_in_viewport()
    finally: context.close()
    print('PASS study links',width,flush=True)
def check_media_carousel(page,width,mentions):
    """Each article is one card. The buttons move by the cards in view, and Tab reaches only those."""
    section=page.locator('#in-the-media'); track=section.locator('.carousel-track'); cards=track.locator('.mention'); count=len(mentions)
    in_view=next(n for limit,n in MEDIA_IN_VIEW if limit is None or width<=limit)
    assert [(c.locator('.mention-outlet').inner_text(),c.locator('h3').inner_text(),c.locator('a').get_attribute('href')) for c in cards.all()]==[(m['outlet'],m['title'],m['url']) for m in mentions]
    status=section.get_by_role('status'); following,previous=(section.get_by_role('button',name=n) for n in ('Next','Previous'))
    def settled(first):
        expect(status).to_have_text(f'{first+1}–{first+in_view} of {count}' if in_view>1 else f'{first+1} of {count}')
        reached=track.evaluate('e=>[...e.children].flatMap((c,i)=>c.inert?[]:[i])')
        assert reached==list(range(first,first+in_view)),reached
        page.wait_for_function("""([first,last])=>{const t=document.querySelector('.carousel-track'),box=t.getBoundingClientRect(),r=i=>t.children[i].getBoundingClientRect();
            return Math.abs(r(first).left-box.left)<=2 && Math.abs(r(last).right-box.right)<=2}""",arg=[first,first+in_view-1])
    settled(0)
    following.click(); settled(in_view)
    following.press('ArrowRight'); settled(2*in_view)
    previous.click(); settled(in_view); previous.click(); settled(0)
    previous.click(); settled(count-in_view)  # The first card leads back to the last ones, and the reverse.
    following.click(); settled(0)
    track.evaluate('e=>{e.scrollLeft=e.children[1].offsetLeft-e.children[0].offsetLeft}'); settled(1)  # As after a swipe.
    previous.click(); settled(0)
    page.evaluate('scrollTo(0,0)')

def check_explorer_journey(browser,base,width,height):
    """From the explorer to a study and back, with the lines, without them and without scripting."""
    address=base+'research/'
    def opened(**options):
        context=browser.new_context(viewport={'width':width,'height':height},reduced_motion='reduce',**options)
        context.route('**/*',lambda r: r.continue_() if of_site(r.request.url,base) else r.abort())
        page=context.new_page(); page.goto(address,wait_until='load'); return page
    page=opened()
    try:
        explorer=page.locator('#research-explorer'); assert explorer.get_attribute('open') is None
        for name,scope in (('Research through time','#explorer-time'),('Connected research','#explorer-connected')):
            if explorer.get_attribute('open') is None: explorer.locator('summary').click()
            page.get_by_role('button',name=name,exact=True).click()
            page.get_by_role('combobox',name='Research topic',exact=True).select_option('habitability-climate')
            page.get_by_role('combobox',name='Publication year',exact=True).select_option('2019')
            link=page.locator(scope+' a[data-paper]:visible'); expect(link).to_have_count(1); target=urljoin(address,link.get_attribute('href'))
            link.focus(); page.keyboard.press('Enter'); page.wait_for_url(target)
            study=page.locator('#'+target.split('#')[1]); expect(study).to_be_focused(); expect(study).to_be_in_viewport()
            page.go_back(wait_until='load'); expect(explorer).to_have_attribute('open','')
            expect(page.get_by_role('button',name=name,exact=True)).to_have_attribute('aria-pressed','true')
            expect(page.get_by_role('combobox',name='Research topic',exact=True)).to_have_value('habitability-climate')
            expect(page.get_by_role('combobox',name='Publication year',exact=True)).to_have_value('2019'); expect(link).to_have_count(1)
    finally: page.context.close()
    # The constellation and the lines are drawn without the D3 library too.
    page=opened(); errors=[]
    try:
        page.on('pageerror',lambda e: errors.append(str(e))); page.route('**/d3.min.js*',lambda r: r.abort()); page.reload(wait_until='load')
        assert page.evaluate('typeof d3')=='undefined'
        data=page.locator('#leo-data').evaluate('e=>JSON.parse(e.textContent)'); star=next(s for s in data['stars'] if s['theme']=='exomoons')
        page.locator(f'[data-leo-select="{star["id"]}"]').click(); verify_leo_selection(page.locator('#leo-controls'),star['id'],data)
        page.locator('#research-explorer summary').click(); page.get_by_role('button',name='Connected research',exact=True).click()
        verify_connections(page,[p for p in PAPERS if 'exomoons' in p['themes']]); assert not errors,errors
    finally: page.context.close()
    # Without scripting the same list is complete, and no unusable control appears.
    page=opened(java_script_enabled=False)
    try:
        explorer=page.locator('#research-explorer'); assert explorer.get_attribute('open') is None
        explorer.locator('summary').click(); expect(explorer.locator('select:visible,button:visible')).to_have_count(0)
        rows=explorer_links(explorer); assert set(rows)==expected_links(PAPERS) and len(rows)==sum(len(leaf_topics(p)) for p in PAPERS)
        for topic,record in RESEARCH.items(): expect(explorer.get_by_role('link',name=record['title'],exact=True)).to_have_attribute('href',topic+'/')
        link=explorer.locator('a[data-paper]').last; target=urljoin(address,link.get_attribute('href')); link.click(); page.wait_for_url(target)
        expect(page.locator('#'+target.split('#')[1])).to_be_in_viewport()
    finally: page.context.close()
    print('PASS explorer journey',width,flush=True)

def check_steady_and_print(browser,base,width,height):
    """Menus take their final size before site.js arrives, so nothing jumps; on paper every page is black on white."""
    context=browser.new_context(viewport={'width':width,'height':height},color_scheme='dark'); page=context.new_page()
    context.route('**/*',lambda r: r.continue_() if of_site(r.request.url,base) and '/js/site.js' not in r.request.url else r.abort())
    try:
        for name in ('research/exomoons/','research/talks/'):
            page.goto(base+name,wait_until='load')
            expect(page.locator('#research-themes details')).to_have_js_property('open',width>900)
        page.goto(base+'research/',wait_until='load')
        expect(page.locator('#research-links')).to_be_visible(visible=width>900); expect(page.locator('#contents-toggle')).to_be_visible(visible=width<=900)
        page.emulate_media(media='print')
        for name in ('research/','research/students/','research/exomoons/','games/','teaching/','publications/','about/','about/cv/'):
            page.goto(base+name,wait_until='load')
            wrong=page.evaluate('''()=>[...document.querySelectorAll('header *,main *')].filter(e=>e.checkVisibility()&&!e.closest('svg')&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())).filter(e=>getComputedStyle(e).color!=='rgb(0, 0, 0)'||getComputedStyle(e).backgroundColor!=='rgba(0, 0, 0, 0)').map(e=>e.outerHTML.slice(0,120))''')
            assert not wrong,(name,wrong[:3])
            expect(page.locator('main h1')).to_be_visible(); expect(page.locator('.header nav')).not_to_be_visible()
        verify_printed(page.locator('.paper-metrics-source'))  # On the CV, whose explanation is closed on screen.
        page.goto(base+'teaching/',wait_until='load')
        # Titles that are also buttons still print.
        for title in page.locator('.course-card [data-course-detail]').all(): verify_printed(title)
        print('PASS steady menus and print',width,flush=True)
    finally: context.close()

def check_games_elsewhere(browser,base):
    """On a phone held sideways, the way most games ask for, a whole picture fits in the popup. Without scripting only Play is offered."""
    page=browser.new_page(viewport={'width':844,'height':390})
    try:
        page.goto(base+'games/',wait_until='load'); dialog=page.locator('#project-dialog')
        for opener in page.locator('.games-catalog .card-actions [data-project-detail]').all():
            verify_open(page,dialog,opener,'sideways details')
            shot=dialog.locator('.game-gallery img').first; verify_image(page,shot,'sideways picture')
            assert shot.bounding_box()['height']<=390*.88,shot.bounding_box()
            assert dialog.locator('#project-description').bounding_box()['x']>=shot.bounding_box()['x']+shot.bounding_box()['width']
            assert dialog.evaluate('e=>e.scrollWidth<=e.clientWidth')
            page.keyboard.press('Escape'); verify_closed(page,dialog,opener,'sideways details')
    finally: page.close()
    context=browser.new_context(java_script_enabled=False); page=context.new_page()
    try:
        page.goto(base+'games/',wait_until='load')
        expect(page.locator('.games-catalog [data-launch]:visible')).to_have_count(len(json.loads((ROOT/'data/games.json').read_text())))
        expect(page.locator('.card-actions button:visible')).to_have_count(0)
    finally: context.close()
    print('PASS games sideways and without scripting',flush=True)

def check_talk_player(browser,base,width,height):
    """One activation opens a talk's player, closing it stops the request, and without scripting the link reaches YouTube."""
    context=browser.new_context(viewport={'width':width,'height':height}); page=context.new_page(); external=[]
    def route(r):
        if of_site(r.request.url,base): r.continue_();return
        external.append(r.request.url); r.fulfill(content_type='text/html',body='<p>Fixture player</p>')
    context.route('**/*',route)
    try:
        page.goto(base+'research/talks/',wait_until='load'); assert not external,external
        dialog=page.locator('#video-dialog')
        for r in [r for r in RECORDS['talks'] if 'youtube_id' in r]:
            opener=page.get_by_role('link',name='YouTube: '+r['title'],exact=True); external.clear()
            verify_open(page,dialog,opener,'talk'); expect(dialog.get_by_role('heading')).to_have_text('Talk: '+r['title'])
            expect(page.frame_locator('#video-dialog iframe').get_by_text('Fixture player')).to_be_visible()
            assert external==[f'https://www.youtube.com/embed/{r["youtube_id"]}?rel=0'],external
            expect(dialog).to_contain_text(r['venue']); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            page.keyboard.press('Escape'); verify_closed(page,dialog,opener,'talk'); expect(page.locator('#video-dialog iframe')).to_have_count(0)
        print('PASS talk player',width,flush=True)
    finally: context.close()

def check_player_referrer(browser,base,width,height):
    """YouTube rejects players without a referrer (error 153); send the origin, never the page path."""
    from postcard_fixtures import PLAYER, insert, records
    from scripts.content import postcard
    context=browser.new_context(viewport={'width':width,'height':height})
    page=context.new_page();external=[]
    def route(r):
        if of_site(r.request.url,base): r.continue_();return
        external.append((r.request.url,r.request.all_headers().get('referer')))
        r.fulfill(content_type='text/html',body='<p>Fixture player</p>')
    context.route('**/*',route)
    try:
        page.goto(base+'research/',wait_until='load')
        record=next(r for r in records() if r['id']=='fixture-video-only')
        insert(page,postcard(record,'../'))
        assert not external,external
        # One activation opens the popup and requests the player.
        page.locator('#paper-fixture-video-only a[data-media-open=video]').click()
        expect(page.frame_locator('#video-dialog iframe').get_by_text('Fixture player')).to_be_visible()
        assert external==[(PLAYER,urljoin(base,'/'))],external
        print('PASS video player request and referrer',width,flush=True)
    finally: context.close()
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--routine',action='store_true');parser.add_argument('--width',type=int,choices=[w for w,h in VIEWPORTS]);parser.add_argument('--engine',choices=('chromium','firefox','webkit'),default='chromium');parser.add_argument('--page', choices=PAGES, help='Focused preflight only; never substitutes for full gate');parser.add_argument('--part',choices=PARTS,help='One part of the suite; ci_browser.py runs them all');args=parser.parse_args()
    viewports=tuple(v for v in VIEWPORTS if (not args.routine or v[0] in (1440,390)) and (args.width is None or v[0]==args.width))
    if args.page is not None:
        if args.routine: parser.error("--page requires real HTTP and full viewport coverage")
        viewports=focused_viewports(args.width)
    started=time.monotonic()
    with TemporaryDirectory() as tmp:
        # The same path as on the real site: a folder now, the root on its own domain.
        folder=site_path().strip('/')
        if folder: (Path(tmp)/folder).symlink_to(ROOT/'_site',target_is_directory=True)
        server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=tmp if folder else ROOT/'_site'))
        thread=Thread(target=server.serve_forever,daemon=True);thread.start()
        try:run(f'http://127.0.0.1:{server.server_port}{site_path()}',viewports,focused=args.page,part=args.part,engine=args.engine)
        finally:server.shutdown();server.server_close();thread.join()
    print(f'Suite: {time.monotonic()-started:.1f}s')
