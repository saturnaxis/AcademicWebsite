"""The public address of the site and everything that depends on it.

`data/site.json` holds the address, and whether search engines may list the site.
Page links stay relative. Only canonical addresses, link previews, the site map,
robots.txt and the "page not found" page need the address.
"""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
NOT_FOUND = '404'
SITE_NAME = 'Billy Quarles, PhD'
PREVIEW = ('assets/images/link-preview.jpg', 1200, 630,
           'Two suns set over a rocky desert, with the name Billy Quarles, PhD.')
# Addresses of the old site that have a new page.
MOVED = {'latest-research': 'research/', 'about-me': 'about/', 'contact-me': '#contact'}
HIDDEN = '<meta name="robots" content="noindex, follow">'


def validate_site(site):
    if not isinstance(site, dict) or set(site) != {'address', 'searchable'}:
        raise ValueError('data/site.json must contain only address and searchable')
    if not isinstance(site['address'], str) or not re.fullmatch(r'https://[a-z0-9-]+(?:\.[a-z0-9-]+)+/(?:[A-Za-z0-9._-]+/)*', site['address']):
        raise ValueError('The site address must start with https:// and end with /')
    if not isinstance(site['searchable'], bool):
        raise ValueError('searchable must be true or false')


def load_site():
    site = json.loads((ROOT / 'data/site.json').read_text(encoding='utf-8'))
    validate_site(site)
    return site


def site_path(site=None):
    """The path of the home page: / on its own domain, /AcademicWebsite/ as a project site."""
    return urlsplit((site or load_site())['address']).path


def page_address(page, site):
    return site['address'] + ('' if page == 'home' else page + '/')


def address_tags(page, title, description, site):
    """Search engine and link preview tags for the head of one page."""
    if page == NOT_FOUND:
        return HIDDEN  # It answers for every missing address, so it has none of its own.
    address = page_address(page, site)
    title = SITE_NAME if page == 'home' else title
    picture, width, height, words = PREVIEW
    named = [('og:type', 'website'), ('og:site_name', SITE_NAME), ('og:title', title), ('og:description', description),
             ('og:url', address), ('og:image', site['address'] + picture), ('og:image:width', width),
             ('og:image:height', height), ('og:image:alt', words)]
    tags = [] if site['searchable'] else [HIDDEN]
    tags.append(f'<link rel="canonical" href="{escape(address)}">')
    tags += [f'<meta property="{name}" content="{escape(str(value))}">' for name, value in named]
    tags.append('<meta name="twitter:card" content="summary_large_image">')
    return '\n'.join(tags)


def moved_page(target, site):
    """A page at an address of the old site that leads to the new page."""
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">' + ('' if site['searchable'] else HIDDEN) +
            f'<title>Page moved | Billy Quarles</title><link rel="canonical" href="{escape(site["address"] + target.split("#")[0])}">'
            f'<meta http-equiv="refresh" content="0;url=../{escape(target)}"></head>'
            f'<body><a href="../{escape(target)}">Open the new page</a></body></html>')


def not_found_page(root, catalog):
    return ('<section id="not-found" class="wrap section"><h1>Page not found</h1>'
            '<p class="lead">There is no page at this address. The address may be mistyped, or the page may have been part of my old site or its blog, which has ended.</p>'
            f'<div class="about-actions"><a class="button primary dark-primary" href="{root}">Go to the home page</a>'
            f'<a class="button primary dark-primary" href="{root}publications/">Search my papers</a></div></section>' + catalog)


def site_map(pages, site):
    rows = ''.join(f'<url><loc>{escape(page_address(page, site))}</loc></url>\n' for page in pages)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + rows + '</urlset>\n')


def robots(site):
    """Crawling stays allowed while the site is hidden: a crawler has to open a page to read that it is not to be listed."""
    return f'User-agent: *\nAllow: /\n\nSitemap: {site["address"]}sitemap.xml\n'
