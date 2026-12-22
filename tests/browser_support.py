"""Use Playwright-managed Chromium by default; optional explicit local override."""
import os

def chromium_options():
    path = os.environ.get('CHROMIUM_PATH')
    return {'executable_path': path} if path else {}


def verify_closed(page, dialog, opener, context):
    """Wait for native dialog close and queued focus restoration, not a fixed sleep."""
    from playwright.sync_api import expect
    try:
        expect(dialog, context).not_to_be_visible(timeout=3000)
        expect(opener, context).to_be_focused(timeout=3000)
    except AssertionError as exc:
        active = page.evaluate("() => document.activeElement?.outerHTML.slice(0, 400)")
        raise AssertionError(f"{context}: active={active}; open dialogs={page.locator('dialog[open]').count()}") from exc


def verify_open(page, dialog, opener, context):
    from playwright.sync_api import expect
    opener.focus()
    expect(opener, context).to_be_focused()
    page.keyboard.press('Enter')
    expect(dialog, context).to_be_visible()
    expect(dialog.locator('[data-close]'), context).to_be_focused()


def start_trace(page):
    page.context.tracing.start(screenshots=True, snapshots=True, sources=True)


def finish_trace(page, label, failed=False):
    from pathlib import Path
    import re
    folder = Path('test-results')
    if failed:
        folder.mkdir(exist_ok=True)
        name = re.sub(r'[^a-zA-Z0-9_-]', '-', label)
        try:
            page.screenshot(path=str(folder / (name + '.png')), full_page=True)
            print('FAIL', label, page.evaluate('document.activeElement?.outerHTML'), flush=True)
        finally:
            page.context.tracing.stop(path=str(folder / (name + '.zip')))
    else:
        page.context.tracing.stop()


def choose_theme(page, theme):
    from playwright.sync_api import expect
    button=page.locator('#theme-toggle')
    for _ in range(3):
        if button.get_attribute('data-preference')==theme: break
        button.click()
    expect(button).to_have_attribute('data-preference',theme)
    expect(button).to_have_accessible_name(__import__('re').compile('Color theme: '+theme.capitalize()))


def verify_home_artwork(page, theme, *, embedded=False):
    """Check actual artwork selection and the replacement attribution contract."""
    import base64
    from pathlib import Path
    from playwright.sync_api import expect
    root = Path(__file__).resolve().parents[1]
    def asset(mode):
        path = root / 'assets/images' / f'kepler16-{mode}.webp'
        assert path.is_file()
        return ('data:image/webp;base64,' + base64.b64encode(path.read_bytes()).decode()
                if embedded else path.name)
    background = page.locator('.hero').evaluate('e => getComputedStyle(e).backgroundImage')
    assert asset(theme) in background, f'Wrong hero artwork for {theme}'
    assert asset('dark' if theme == 'light' else 'light') not in background
    credits = page.locator('footer #artwork-credits')
    summary = credits.locator('summary')
    expect(summary).to_be_visible()
    expect(summary).to_have_text('Image credits')
    expect(credits.locator('ul')).not_to_be_visible()
    summary.focus()
    page.keyboard.press('Enter')
    expect(credits).to_have_attribute('open', '')
    expect(credits.locator('ul')).to_be_visible()
    for text in ('NASA/JPL-Caltech (PIA14724)', 'AI-generated hypothetical rocky circumbinary landscape', 'Professional portrait'):
        expect(credits).to_contain_text(text)
    for text in ('wizard-inspired', 'Tatooine-inspired', 'Teaching caricature'):
        assert text.lower() not in credits.inner_text().lower()
    expect(credits.locator('a[href="https://photojournal.jpl.nasa.gov/catalog/PIA14724"]')).to_be_visible()
    page.keyboard.press('Enter')
    expect(credits.locator('ul')).not_to_be_visible()
    info = page.locator('.hero > .artwork-info')
    panel = page.locator('.hero > .artwork-overlay')
    info.focus()
    page.keyboard.press('Enter')
    expect(panel).to_be_visible()
    expect(info).to_have_attribute('aria-expanded','true')
    active = panel.locator(f'[data-credit-theme="{theme}"]')
    inactive = panel.locator(f'[data-credit-theme="{"light" if theme == "dark" else "dark"}"]')
    expect(active).to_be_visible()
    expect(inactive).not_to_be_visible()
    expect(active.locator('a')).to_have_attribute('href', 'https://photojournal.jpl.nasa.gov/catalog/PIA14724' if theme == 'dark' else 'https://ui.adsabs.harvard.edu/abs/2020MNRAS.499.1506Y/abstract')
    expect(active.locator('a')).to_be_visible()
    width = page.viewport_size['width']
    verify_target(page, info, width, 'hero information')
    verify_target(page, panel.locator('.artwork-dismiss'), width, 'hero dismissal')
    rect = panel.bounding_box(); hero = page.locator('.hero').bounding_box()
    assert rect['width'] <= 360.5 and rect['x'] >= 0 and rect['x']+rect['width'] <= width+.5, rect
    assert rect['height'] < hero['height'], (rect, hero)
    expect(panel.locator('.artwork-dismiss')).to_be_focused()
    page.keyboard.press('Escape')
    expect(panel).not_to_be_visible()
    expect(info).to_be_focused()
    info.click()
    panel.locator('.artwork-dismiss').click()
    expect(panel).not_to_be_visible()
    info.click()
    panel.locator('p:visible').click(position={'x': 2, 'y': 2})
    expect(panel).not_to_be_visible()
    info.click()
    page.locator('.hero-copy h1').click()
    expect(panel).not_to_be_visible()
    expect(credits.locator('ul')).not_to_be_visible()


def verify_target(page, target, width, state):
    """Measure a control only in its intended active state, with useful diagnostics."""
    rect = target.bounding_box()
    assert rect and rect['width'] >= 44 and rect['height'] >= 44 and rect['x'] >= 0 and rect['x'] + rect['width'] <= width + .5, (
        f'{state}: viewport={page.viewport_size}; selector={target}; visible={target.is_visible()}; '
        f'box={rect}; element={target.evaluate("e=>e.outerHTML.slice(0,500)")}')


def verify_artwork_states(page, scope, width):
    from playwright.sync_api import expect
    for info in scope.locator('.artwork-info').all():
        panel = info.locator('xpath=following-sibling::*[1]')
        expect(panel).not_to_be_visible()
        if info.get_attribute('data-unavailable') == 'true':
            expect(info).not_to_be_visible()
            continue  # Failed image has no displayed artwork to credit.
        expect(info).to_be_visible()
        if page.evaluate("matchMedia('(hover:hover) and (pointer:fine)').matches"):
            info.locator('..').hover()
            expect(info).to_have_css('opacity', '1')
            verify_target(page, info, width, 'artwork hover')
        if page.evaluate("matchMedia('(pointer:coarse)').matches"):
            expect(info).to_have_css('opacity', '1')
            verify_target(page, info, width, 'artwork touch')
        info.focus()
        expect(info).to_have_css('opacity', '1')
        verify_target(page, info, width, 'artwork focus/touch')
        info.press('Enter')
        expect(panel).to_be_visible()
        dismiss = panel.locator('.artwork-dismiss')
        verify_target(page, dismiss, width, 'open artwork overlay')
        expect(dismiss).to_be_focused()
        page.keyboard.press('Escape')
        expect(panel).not_to_be_visible()
        expect(info).to_be_focused()
        info.click()
        dismiss.click()
        expect(panel).not_to_be_visible()
