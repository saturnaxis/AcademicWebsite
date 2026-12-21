"""Real loopback HTTP checks, under a GitHub Pages project prefix."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from tempfile import TemporaryDirectory
from threading import Thread

from playwright.sync_api import sync_playwright, expect
from browser_support import chromium_options, verify_open, verify_closed, start_trace, finish_trace
import time
ROOT=Path(__file__).resolve().parents[1]
PAGES=('','teaching/','research/','games/','publications/','about/')
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

def run(base):
    with sync_playwright() as p:
        browser=p.chromium.launch(**chromium_options())
        for width,height in ((1440,900),(768,1024),(390,844),(320,568)):
            context=browser.new_context(viewport={'width':width,'height':height},color_scheme='dark')
            context.add_init_script("new MutationObserver(()=>{if(document.documentElement?.dataset.theme && !window.initialTheme) window.initialTheme=document.documentElement.dataset.theme}).observe(document,{subtree:true,attributes:true,attributeFilter:['data-theme']});")
            page=context.new_page(); failures=[]; external=[]
            def route(r):
                if r.request.url.startswith(base): r.continue_()
                else: external.append(r.request.url);r.abort()
            context.route('**/*',route)
            page.on('pageerror',lambda e: failures.append(str(e)))
            page.on('response',lambda r: failures.append(f'{r.status} {r.url}') if r.status>=400 else None)
            start_trace(page)
            try:
                page.goto(base+'education/');page.wait_for_url(base+'teaching/')
                for theme in ('light','dark'):
                    page.locator('#theme-select').select_option(theme)
                    for name in PAGES:
                        # Observe the theme before the deferred application script executes.
                        page.goto(base+name,wait_until='load')
                        assert page.evaluate('window.initialTheme')==theme
                        expect(page.locator('html')).to_have_attribute('data-theme',theme)
                        expect(page.locator('#theme-select')).to_have_value(theme)
                        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(name,width,theme)
                        expect(page.locator('nav a')).to_have_count(6)
                        expect(page.locator('footer')).to_contain_text('v'+(ROOT/'VERSION').read_text().strip())
                        assert page.evaluate("Array.from(document.images).filter(i=>!i.hidden && i.getClientRects().length).every(i=>i.complete && i.naturalWidth>0)")
                        for selector,dialog in (('[data-contact]','#contact-dialog'),('[data-privacy]','#privacy-dialog')):
                            opener=page.locator(selector).first; d=page.locator(dialog)
                            verify_open(page,d,opener,name);page.keyboard.press('Escape');verify_closed(page,d,opener,name)
                        if not name: expect(page.locator('#recent-activity article')).to_have_count(6)
                        assert not failures,failures
                        assert not external,external
                        print('PASS',name or 'home',width,theme,flush=True)
            except BaseException:
                finish_trace(page,f'http-{width}',True);raise
            else: finish_trace(page,f'http-{width}')
            finally: context.close()
        browser.close()
if __name__=='__main__':
    started=time.monotonic()
    with TemporaryDirectory() as tmp:
        (Path(tmp)/'AcademicWebsite').symlink_to(ROOT/'_site',target_is_directory=True)
        server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=tmp))
        thread=Thread(target=server.serve_forever,daemon=True);thread.start()
        try: run(f'http://127.0.0.1:{server.server_port}/AcademicWebsite/')
        finally: server.shutdown();server.server_close();thread.join()
    print(f'HTTP suite: {time.monotonic()-started:.1f}s')
