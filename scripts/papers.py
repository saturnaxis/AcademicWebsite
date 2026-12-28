"""The complete paper list of the Publications page.

data/papers.json holds the papers without a study on the Research pages. The studies come from
data/publications.json, so no paper is described twice.
"""
import json
import re
import unicodedata
from datetime import date
from html import escape
from pathlib import Path
from scripts.citation import ARXIV, MONTHS, citation_details, first_page, metrics, plain_field, saved_entry
from scripts.content import check, ident, page_contents, postcard_authors, postcard_citation, scholarly_anchor, study_href, text
from scripts.publication_merge import doi, scix_url
ROOT = Path(__file__).resolve().parents[1]
KINDS = {'article': '', 'chapter': 'Book chapter', 'note': 'Research note', 'preprint': 'arXiv preprint', 'book': 'Book'}
REQUIRED = {'id', 'kind', 'year', 'title', 'authors', 'venue', 'themes'}
OPTIONAL = {'month', 'more_authors', 'volume', 'page', 'doi', 'arxiv', 'bibcode'}
# Topics of the paper list that have no research page: ID and title.
LIST_TOPICS = (('exoplanet-observations', 'Exoplanet observations'),)
OWNER = 'Quarles'
SCHOLAR = ROOT/'data/scholar-metrics.json'
LISTED = 5  # Authors shown before "et al."
DIMENSIONS = ('Dimensions', 'https://app.dimensions.ai/discover/publication?or_facet_publication_type=article&and_facet_researcher=ur.014631672246.00&order=times_cited')
e = lambda v: escape(str(v), quote=True)

def surname(name): return name.split(',')[0] if ',' in name else name.split()[-1]

def folded(value):
    """Without accents and capitals."""
    return ''.join(c for c in unicodedata.normalize('NFKD', value) if not unicodedata.combining(c)).casefold()

def load_listed(): return json.loads((ROOT/'data/papers.json').read_text(encoding='utf-8'))

def validate_papers(papers, publications, themes):
    """themes lists the IDs of the research themes. A paper that also has a study would appear twice, so it stops the build."""
    check(isinstance(papers, list) and bool(papers), 'Papers must be a list')
    studies = {p['id'] for p in publications}
    known = {doi(p['links'].get('publication')) for p in publications}; titles = {p['title'].casefold() for p in publications}
    for r in papers:
        check(isinstance(r, dict) and REQUIRED <= set(r) <= REQUIRED | OPTIONAL, 'Paper: invalid fields')
        name = f'Paper {r["id"]}'
        check(ident(r['id']) and r['id'] not in studies, name+': invalid or repeated ID'); studies.add(r['id'])
        check(r['kind'] in KINDS and text(r['title']) and text(r['venue']), name+': invalid kind, title or venue')
        check(r['title'].casefold() not in titles, name+': repeated title'); titles.add(r['title'].casefold())
        check(type(r['year']) is int and 1990 <= r['year'] <= 2100 and ('month' not in r or type(r['month']) is int and 1 <= r['month'] <= 12), name+': invalid date')
        check(isinstance(r['authors'], list) and bool(r['authors']) and all(text(a) and '@' not in a for a in r['authors']), name+': invalid authors')
        check(r.get('more_authors', True) is True and ('more_authors' in r or OWNER in map(surname, r['authors'])), name+': the owner is not among the authors')
        check('volume' not in r or type(r['volume']) is int and r['volume'] > 0, name+': invalid volume')
        check('page' not in r or isinstance(r['page'], str) and re.fullmatch(r'[A-Za-z]*\d+(?:-\d+)?', r['page']), name+': invalid page')
        if 'doi' in r:
            check(isinstance(r['doi'], str) and doi(r['doi']) == r['doi'] and r['doi'] not in known, name+': invalid or repeated DOI'); known.add(r['doi'])
        check('arxiv' not in r or isinstance(r['arxiv'], str) and ARXIV.fullmatch(r['arxiv']), name+': invalid arXiv number')
        check('bibcode' not in r or scix_url(r['bibcode']), name+': invalid bibcode')
        check('arxiv' in r and 'doi' not in r if r['kind'] == 'preprint' else 'doi' in r, name+': a preprint needs its arXiv number, everything else a DOI')
        check(isinstance(r['themes'], list) and len(set(r['themes'])) == len(r['themes']) and set(r['themes']) <= {*themes, *dict(LIST_TOPICS)} and (bool(r['themes']) or r['kind'] == 'book'), name+': missing or unknown topic')
    return papers

def load_papers(content):
    return validate_papers(load_listed(), content['publications'], [t['id'] for t in content['research']])

def study_row(p, content):
    """A study with a story, in the form of a paper."""
    details, citation = citation_details(p), p.get('citation', {})
    row = {'id': p['id'], 'kind': 'article', 'year': p['year'], 'title': p['title'], 'authors': p['authors'], 'venue': p['type'],
           'themes': p['themes'], 'study': study_href(content, p, '../')}
    if citation: row.update(volume=citation['volume'], page=citation['page'], month=MONTHS.index(citation['month'])+1)
    return row | {k: v for k, v in (('doi', doi(p['links'].get('publication'))), ('arxiv', details['arxiv']), ('bibcode', details['bibcode'])) if v} | {'cite': details}

def listed_row(p):
    """A listed paper with what SciX adds: the identifier, both entries, the full author list and the journal version of a preprint."""
    entry = saved_entry(p); row = dict(p)
    if not entry: return row
    details = citation_details(p)
    row.update(cite=details, bibcode=details['bibcode'])
    if details['arxiv']: row['arxiv'] = details['arxiv']
    if 'authors' in entry:
        row['authors'] = p['authors']+entry['authors'][len(p['authors']):]; row.pop('more_authors', None)
    if p['kind'] == 'preprint':
        if 'published' in entry: row.update(kind='article', **entry['published'])
    elif p['kind'] == 'article' and 'volume' not in p and (volume := plain_field(entry['bibtex'], 'volume')).isdigit():
        row['volume'] = int(volume)  # Published after the list was written.
        if re.fullmatch(r'[A-Za-z]*\d+', page := first_page(entry['bibtex'])): row['page'] = page
    return row

def all_papers(content, papers):
    """Newest first. A paper without a month comes first in its year."""
    rows = [study_row(p, content) for p in content['publications']]+[listed_row(p) for p in papers if p['kind'] != 'book']
    return sorted(rows, key=lambda r: (-r['year'], -r.get('month', 13), r['id']))

def constellation(content, rows, favorites):
    """Up to three papers for each research topic: the most cited, the owner's most interesting and the newest.
    A paper with two of these places keeps both, and the next most cited or next newest paper fills the free one.
    rows is all_papers, newest first; favorites is data/constellation.json."""
    topics = [t['id'] for t in content['research'] if 'children' not in t]
    check(isinstance(favorites, dict) and set(favorites) == set(topics), 'The constellation needs one favorite paper for each topic')
    picks = {}
    for topic in topics:
        group = [r for r in rows if topic in r['themes']]
        favorite = next((r for r in group if r['id'] == favorites[topic]), None)
        check(favorite is not None, f'Constellation: {favorites[topic]} is not a paper on {topic}')
        # Equal counts: the newer paper first. No place before SciX has been read.
        cited = sorted((r for r in group if 'citations' in saved_entry(r)), key=lambda r: -saved_entry(r)['citations'])
        chosen = {}
        def place(candidates, reason, extra=''):
            first = next(iter(candidates), None)
            if first is None: return
            if first['id'] not in chosen: chosen[first['id']] = (first, [reason]); return
            chosen[first['id']][1].append(reason)
            other = next((r for r in candidates if r['id'] not in chosen), None)
            if other: chosen[other['id']] = (other, [extra])
        place(cited, 'Most cited')
        place([favorite, *cited], 'Most interesting', 'Highly cited')
        place(group, 'Newest', 'Recent')
        picks[topic] = list(chosen.values())
    return picks

def listed_title(row):
    """A title without buttons beside it opens arXiv, which everyone can read, or the journal when there is no arXiv version."""
    href = 'https://arxiv.org/abs/'+row['arxiv'] if 'arxiv' in row else 'https://doi.org/'+row['doi'] if 'doi' in row else None
    return scholarly_anchor(row['title'], href) if href else e(row['title'])

def paper_card(row, heading=5):
    """A paper without a story, in the form of a postcard."""
    name = row['title']
    links, popup = paper_links(row, 'Paper, media and citation', 'postcard-links postcard-actions')
    return (f'<article class="scientific-postcard" data-postcard-variant="contextual"><p class="postcard-meta">{row["year"]} · {e(KINDS[row["kind"]] or row["venue"])}</p>'
            f'<h{heading} class="postcard-title">{e(row["title"])}</h{heading}><p class="postcard-authors">{authors_line(row)}</p>{popup}{links}</article>')

def authors_line(row):
    # Each name stays on one line.
    name = lambda a: e(postcard_authors([a]).replace(' ', '\N{NO-BREAK SPACE}'))
    mark = lambda a: f'<strong>{name(a)}</strong>' if surname(a) == OWNER else name(a)
    shown = row['authors'][:LISTED]; line = ', '.join(map(mark, shown))
    if len(row['authors']) > LISTED or 'more_authors' in row:
        line += ', et al.'
        if OWNER not in map(surname, shown): line += ', including '+mark('B. Quarles')
    return line

def source_line(row):
    place = ', '.join(v for v in (str(row.get('volume', '')), row.get('page', '').split('-')[0]) if v)
    if row['kind'] == 'preprint': return KINDS['preprint']+' '+e(row['arxiv'])
    if row['kind'] == 'book': return f'{e(row["venue"])}, {row["year"]}'
    parts = [e(row['venue'])+(' '+e(place) if 'volume' in row else ', '+e(place) if place else '')]
    if KINDS[row['kind']]: parts.append(KINDS[row['kind']])
    return ' · '.join(parts)

def paper_links(row, group='Paper links', classes='postcard-links paper-links'):
    name = row['title']
    links = [f'<a href="{e(row["study"])}" aria-label="View: {e(name)}">View</a>'] if row.get('study') else []
    for label, href in (('arXiv', 'https://arxiv.org/abs/'+row['arxiv'] if 'arxiv' in row else None),
                        ('Journal', 'https://doi.org/'+row['doi'] if 'doi' in row else None),
                        ('SciX', scix_url(row.get('bibcode')))):
        if href: links.append(scholarly_anchor(label, href, name))
    popup = ''
    if row.get('cite', {}).get('bibtex') and scix_url(row['cite']['bibcode']):
        button, popup = postcard_citation(row, row['cite'], name); links.append(button)
    return f'<div class="{classes}" role="group" aria-label="{group}">'+''.join(links)+'</div>', popup

def paper_item(row, heading=3):
    led = ' data-led' if surname(row['authors'][0]) == OWNER else ''
    story = ' data-story' if row.get('study') else ''
    # Every listed author can be searched, also those behind "et al."
    hidden = [postcard_authors([a]) for a in row['authors'][LISTED:]]
    more = f' data-authors="{e(", ".join(hidden))}"' if hidden else ''
    links, popup = paper_links(row)
    return (f'<li id="paper-{e(row["id"])}" data-media-card data-topics="{e(" ".join(row["themes"]))}"{led}{story}{more}><div><h{heading}>{e(row["title"])}</h{heading}>'
            f'<p class="paper-authors">{authors_line(row)}</p><p class="paper-source">{source_line(row)}</p>{popup}</div>{links}</li>')

def filters(rows, content):
    option = lambda value, label: f'<option value="{e(value)}">{e(label)}</option>'
    used = {t for r in rows for t in r['themes']}
    topics = option('all', 'All topics')+''.join(option(i, title) for i, title in [*((t['id'], t['title']) for t in content['research']), *LIST_TOPICS] if i in used)
    years = option('all', 'All years')+''.join(option(y, y) for y in dict.fromkeys(r['year'] for r in rows))
    return ('<div class="study-filter paper-filter" role="search" aria-label="Papers" hidden><label class="paper-search">Search titles and authors <input type="search" id="paper-search"></label>'
            f'<label>Topic <select id="paper-topic">{topics}</select></label><label>Year <select id="paper-year">{years}</select></label>'
            '<div class="paper-choices"><label class="study-video"><input type="checkbox" id="paper-led"> Papers I led</label>'
            '<label class="study-video"><input type="checkbox" id="paper-story"> Has a research story</label></div>'
            f'<p id="paper-count" role="status">{len(rows)} papers</p><button type="button" id="paper-reset" hidden>Show all</button></div>')

def validate_scholar(found):
    """Numbers copied from the profile by hand, or read by scripts/scholar_metrics.py."""
    check(isinstance(found, dict) and set(found) == {'source', 'retrieved', 'citations', 'h'} and found['source'] in ('by hand', 'SerpApi'), 'Invalid Google Scholar numbers')
    try: day = date.fromisoformat(found['retrieved'])
    except (TypeError, ValueError): day = None
    check(day is not None and day.isoformat() == found['retrieved'], 'Google Scholar numbers: the date must be YYYY-MM-DD')
    check(all(type(found[k]) is int and found[k] > 0 for k in ('citations', 'h')) and found['h']**2 <= found['citations'], 'Google Scholar numbers: invalid counts')
    return found

def load_scholar(): return validate_scholar(json.loads(SCHOLAR.read_text(encoding='utf-8')))

def metrics_line(content, papers, total):
    """The number of papers, then the counts of SciX, once it has been read, and of Google Scholar."""
    found = metrics([*content['publications'], *papers]); scholar = load_scholar()
    month = lambda v: f'{date.fromisoformat(v["retrieved"]):%B %Y}'
    count = lambda source, v: f'<li><span>{source}</span> <span><strong>{v["citations"]:,}</strong> citations · h-index <strong>{v["h"]}</strong></span></li>'
    lines, notes, updated = [], [], month(scholar)
    if found:
        lines.append(count('SciX', found))
        if scholar['citations'] > found['citations']: notes.append('SciX focuses on astronomy and related sciences. Google Scholar searches more widely, so it finds more citations.')
        if found['counted'] < found['works']: notes.append(f'The SciX numbers cover {found["counted"]} of the {found["works"]} publications listed here.')
        if month(found) != updated: updated = f'{month(found)} (SciX) and {updated} (Google Scholar)'
    lines.append(count('Google Scholar', scholar))
    h = (found or scholar)['h']; notes += [f'An h-index of {h} means that {h} publications have each been cited at least {h} times.', f'Last updated in {updated}.']
    return (f'<p class="paper-metrics"><strong>{total}</strong> papers and book chapters</p><ul class="paper-counts">{"".join(lines)}</ul>'
            f'<details class="paper-notes"><summary>About these numbers</summary><p class="paper-metrics-source">{" ".join(notes)}</p></details>')

def profile_links(profile):
    links = [('ORCID', profile['scholarly']['orcid']), ('Google Scholar', profile['scholarly']['googleScholar']),
             ('SciX library', profile['scholarly']['scix']), DIMENSIONS]
    return '<div class="paper-profiles" role="group" aria-label="My research profiles">'+''.join(scholarly_anchor(label, href) for label, href in links if href)+'</div>'

def publications_page(content, papers, profile):
    rows = all_papers(content, papers); books = [listed_row(p) for p in papers if p['kind'] == 'book']
    years = {}
    for r in rows: years.setdefault(r['year'], []).append(r)
    links = [('paper-search', 'Search papers')]+[('books', 'Book' if len(books) == 1 else 'Books')]*bool(books)+[(f'year-{y}', str(y)) for y in years]
    parts = ['<p class="eyebrow dark">Scholarship</p><h1>Publications</h1>'
             f'<div class="raised-panel"><p class="lead">My papers and book chapters on planets, moons and their orbits, newest first. View opens the story behind a paper.</p>{metrics_line(content, papers, len(rows))}{profile_links(profile)}</div>']
    parts.append(filters(rows, content))
    if books:
        parts.append(f'<section class="paper-year" aria-labelledby="books"><h2 id="books">{"Books" if len(books) > 1 else "Book"}</h2><ul class="paper-list">'
                     +''.join(map(paper_item, books))+'</ul></section>')
    parts.append('<h2 id="papers" class="sr-only">Papers by year</h2><div id="paper-years">')
    for year, group in years.items():
        parts.append(f'<section class="paper-year" aria-labelledby="year-{year}"><h2 id="year-{year}">{year}</h2><ul class="paper-list">'+''.join(map(paper_item, group))+'</ul></section>')
    return '<section id="publications" class="section wrap contents-layout">'+page_contents('Publications sections', links, ''.join(parts)+'</div>', ('paper-search',))+'</section>'
