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
