"""Use Playwright-managed Chromium by default; optional explicit local override."""
import os

def chromium_options():
    path = os.environ.get('CHROMIUM_PATH')
    return {'executable_path': path} if path else {}
