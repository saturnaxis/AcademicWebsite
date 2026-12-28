"""Open every link that leads away from the built site and report the ones that no longer work.

A link is broken when its site says that the page does not exist, or when the site itself is gone.
Some sites refuse automatic visits, and some lead to a different page. Those links are listed apart, for a person to open.
Links to SciX are left out: its pages answer every address alike, and their identifiers come from SciX itself.
"""
import argparse
import html
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote, unquote, urlencode, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.addresses import load_site

AGENT = 'Mozilla/5.0 (compatible; monthly link check)'
TIMEOUT = 30
BROKEN, WORKS, UNSURE = 'broken', 'works', 'unsure'
SKIPPED = ('scixplorer.org',)


def collect(site):
    """Each outside address, without its fragment, and the pages that use it."""
    own = load_site()['address']
    found = {}
    for page in sorted(Path(site).rglob('*.html')):
        for address in re.findall(r'<(?:a|iframe)\b[^>]*?\s(?:href|src)="(https?://[^"]+)"', page.read_text(encoding='utf-8')):
            address = html.unescape(address).split('#')[0]
            if address.startswith(own) or urlsplit(address).hostname in SKIPPED: continue
            found.setdefault(address, set()).add(page.relative_to(site).parent.as_posix())
    return {address: sorted(pages) for address, pages in sorted(found.items())}


def fetch(address):
    """The address that answered, after any redirects, and its content."""
    request = urllib.request.Request(address, headers={'User-Agent': AGENT, 'Accept': 'text/html,application/json,*/*', 'Accept-Language': 'en'})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as answer: return answer.url, answer.read(5_000_000)


def outcome(error):
    """What a failed visit says about the link."""
    if isinstance(error, urllib.error.HTTPError):
        return (BROKEN if error.code in (404, 410) else UNSURE), f'answer {error.code}'
    reason = getattr(error, 'reason', error)
    if isinstance(reason, socket.gaierror): return BROKEN, 'the website does not exist'
    return UNSURE, f'no answer ({type(reason).__name__})'


def leads_elsewhere(address, final):
    """Whether a redirect ends at a page whose address shares no longer word with the one asked for,
    as when a magazine has closed and all its articles lead to one front page."""
    def words(url): return set(re.findall(r'[a-z]{5,}', unquote(urlsplit(url).path).lower()))
    return bool(words(address)) and not words(address) & words(final)


def visit(address, fetch=fetch):
    """One link. Services that answer every address alike are asked in their own way."""
    parts = urlsplit(address)
    try:
        if parts.hostname == 'doi.org':
            # The publishers behind DOIs often refuse automatic visits; the DOI register does not.
            data = json.loads(fetch('https://doi.org/api/handles/' + quote(unquote(parts.path[1:]), safe='/()'))[1])
            return (WORKS, '') if data.get('responseCode') == 1 else (BROKEN, 'unknown DOI')
        if parts.hostname == 'www.youtube.com':
            video = re.search(r'(?:/embed/|[?&]v=)([\w-]{11})', address)
            if video: fetch('https://www.youtube.com/oembed?' + urlencode({'url': 'https://www.youtube.com/watch?v=' + video[1], 'format': 'json'})); return WORKS, ''
        final = fetch(address)[0]
        return (UNSURE, 'now leads to ' + final) if leads_elsewhere(address, final) else (WORKS, '')
    except (OSError, ValueError) as error:
        state, reason = outcome(error)
        # YouTube answers 400 for a video that does not exist, and 401 or 403 for one that may not be embedded.
        if parts.hostname == 'www.youtube.com' and isinstance(error, urllib.error.HTTPError) and error.code == 400: state = BROKEN
        return state, reason


def visit_arxiv(addresses, fetch=fetch):
    """All arXiv papers in one question, as arXiv asks of automatic visitors."""
    wanted = {address: re.sub(r'v\d+$', '', urlsplit(address).path.removeprefix('/abs/')) for address in addresses}
    results = {}
    names = sorted(set(wanted.values()))
    for start in range(0, len(names), 50):
        if start: time.sleep(3)  # The pause that arXiv asks for between questions.
        group = names[start:start+50]
        try:
            feed = ET.fromstring(fetch('https://export.arxiv.org/api/query?' + urlencode({'id_list': ','.join(group), 'max_results': len(group)}))[1])
            known = {re.sub(r'v\d+$', '', e.text.split('/abs/')[1]) for e in feed.iterfind('{*}entry/{*}id') if '/abs/' in (e.text or '')}
            results.update({name: (WORKS, '') if name in known else (BROKEN, 'unknown arXiv number') for name in group})
        except (OSError, ValueError, ET.ParseError) as error:
            results.update({name: (UNSURE, outcome(error)[1]) for name in group})
    return {address: results[name] for address, name in wanted.items()}


def check(links, fetch=fetch):
    papers = [a for a in links if urlsplit(a).hostname == 'arxiv.org' and urlsplit(a).path.startswith('/abs/')]
    results = visit_arxiv(papers, fetch) if papers else {}
    # One visitor for each website, so that no site is asked for many pages at once.
    groups = {}
    for address in links:
        if address not in results: groups.setdefault(urlsplit(address).hostname, []).append(address)
    def visit_group(addresses): return [(address, visit(address, fetch)) for address in addresses]
    with ThreadPoolExecutor(8) as pool:
        for group in pool.map(visit_group, groups.values()): results.update(group)
    return results


def pages(names):
    if len(names) > 8: return f'{len(names)} pages'  # Those of the footer.
    return ', '.join('home' if name == '.' else name for name in names)


def report(links, results):
    lines = ['# Links to other websites', '', f'{sum(s == WORKS for s, _ in results.values())} of {len(results)} links work.', '']
    for state, title in ((BROKEN, 'Broken'), (UNSURE, 'Please open these yourself')):
        rows = [(a, r) for a, (s, r) in sorted(results.items()) if s == state]
        if not rows: continue
        lines += [f'## {title}', '', '| Address | Reason | Used on |', '| --- | --- | --- |']
        lines += [f'| {a.replace("|", "%7C")} | {r} | {pages(links[a])} |' for a, r in rows]
        lines.append('')
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=Path, default=ROOT/'_site')
    parser.add_argument('--report', type=Path, help='Also append the report to this file')
    args = parser.parse_args()
    links = collect(args.site)
    if not links: raise SystemExit('No links found. Build the site first.')
    results = check(links)
    words = report(links, results)
    print(words)
    if args.report:
        with args.report.open('a', encoding='utf-8') as file: file.write(words + '\n')
    return int(any(state == BROKEN for state, _ in results.values()))


if __name__ == '__main__': raise SystemExit(main())
