"""Check the image verifier over real HTTP against delayed, dropped and missing files."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import socket
import struct
import time
from playwright.sync_api import sync_playwright
from browser_support import chromium_options, open_folds, verify_image
ROOT = Path(__file__).resolve().parents[1]
TILE = 'tile-research-threebody-stability.webp'
mode = 'normal'


class Server(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass

    def do_GET(self):
        if self.path.endswith(TILE):
            if mode == 'delayed':
                time.sleep(.5)  # Simulated slow server, not a test wait.
            elif mode == 'dropped':
                self.connection.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack('ii', 1, 0))
                self.connection.close()
                return
            elif mode == 'missing':
                self.send_error(404)
                return
        super().do_GET()

    def handle_one_request(self):
        try:
            super().handle_one_request()
        except (OSError, ValueError):
            self.close_connection = True


with TemporaryDirectory() as tmp, sync_playwright() as p:
    (Path(tmp)/'AcademicWebsite').symlink_to(ROOT/'_site', target_is_directory=True)
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(Server, directory=tmp))
    server.handle_error = lambda *args: None
    Thread(target=server.serve_forever, daemon=True).start()
    browser = p.chromium.launch(**chromium_options())
    try:
        for mode in ('normal', 'delayed', 'dropped', 'missing'):
            page = browser.new_page(viewport={'width': 390, 'height': 844}, color_scheme='dark')
            page.add_init_script("localStorage.setItem('bq-analytics','deny')")  # A check is not a visit.
            page.goto(f'http://127.0.0.1:{server.server_port}/AcademicWebsite/research/')
            open_folds(page, 390)
            tile = page.locator('.project-art img').first
            try:
                verify_image(page, tile, mode)
                failure = ''
            except AssertionError as exc:
                failure = str(exc)
            if mode in ('normal', 'delayed'):
                assert not failure, failure
            else:
                for detail in ('assets/images/', '"complete"', '"intrinsic"', '"fallback": "in use"',
                               '"viewport"', '390', '"theme": "dark"', '"element"'):
                    assert detail in failure, (mode, detail, failure)
            page.close()
            print('PASS', mode, flush=True)
    finally:
        browser.close()
        server.shutdown()
        server.server_close()
