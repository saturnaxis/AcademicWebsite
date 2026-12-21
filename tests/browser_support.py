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
