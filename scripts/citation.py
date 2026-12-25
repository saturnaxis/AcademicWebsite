"""BibTeX and AASTeX entries for every paper.

SciX supplies them once a month through data/scix-citations.json (scripts/scix_citations.py). For a study, entries built here from
reviewed journal metadata are the backup and follow the same default formats:
https://github.com/adsabs/export_service
An unmapped character stops the build, so a published entry always compiles.
"""
import json
import re
from datetime import date
from functools import lru_cache
from pathlib import Path
from textwrap import wrap

SNAPSHOT = Path(__file__).resolve().parents[1]/'data/scix-citations.json'

# type: (ADS bibliographic stem, AASTeX journal name, letters section)
JOURNALS = {
    'The Astronomical Journal': ('AJ', r'\aj', ''),
    'The Astrophysical Journal': ('ApJ', r'\apj', ''),
    'The Astrophysical Journal Letters': ('ApJ', r'\apjl', 'L'),
    'Monthly Notices of the Royal Astronomical Society': ('MNRAS', r'\mnras', ''),
    'Astrobiology': ('AsBio', 'Astrobiology', ''),
    'Nature Astronomy': ('NatAs', 'Nature Astronomy', ''),
}
MONTHS = ('jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec')
FIELDS = {'volume','number','page','month'}
CORRECTABLE = ('author', 'month', 'number')  # In the order SciX prints them.
ARXIV = re.compile(r'\d{4}\.\d{4,5}')
LATEX = {'á': r"{\'a}", 'ñ': r'{\~n}', 'α': r'{\ensuremath{\alpha}}', '’': "'", '–': '--',
         '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_'}

def latex(value):
    text = ''.join(LATEX.get(c, c) for c in value)
    unsafe = [c for c in value if c not in LATEX and (not ' ' <= c <= '~' or c in '\\{}~^"')]
    if unsafe: raise ValueError(f'No LaTeX form for {unsafe[0]!r} in {value!r}')
    return text

def validate_citation(citation, record):
    """Journal volume, issue, first page or article number, and issue month. "corrects" names fields SciX has wrong."""
    if not isinstance(citation, dict) or set(citation)-{'corrects'} != FIELDS: raise ValueError('Invalid citation fields')
    corrects = citation.get('corrects', ['author'])
    if not isinstance(corrects, list) or not corrects or corrects != [f for f in CORRECTABLE if f in corrects]: raise ValueError('Invalid citation corrections')
    if record['type'] not in JOURNALS: raise ValueError(f'No citation format for {record["type"]!r}')
    if any(type(citation[k]) is not int or citation[k] < 1 for k in ('volume','number')): raise ValueError('Invalid citation volume or number')
    if citation['month'] not in MONTHS: raise ValueError('Invalid citation month')
    letters = JOURNALS[record['type']][2]
    if not isinstance(citation['page'], str) or not re.fullmatch(letters+r'\d+(?:-\d+)?', citation['page']): raise ValueError('Invalid citation page')

def split_name(name):
    given, _, surname = name.rpartition(' ')
    return latex(surname), latex(given)

def initials(given):
    """Jack J. becomes J.~J. and Pierre-Olivier becomes P.-O."""
    return '~'.join('-'.join(part[0]+'.' for part in word.split('-')) for word in given.split())

def bibcode(record):
    """The 19-character ADS identifier, which is also the citation key."""
    stem, _, letters = JOURNALS[record['type']]
    citation = record['citation']
    first = citation['page'].removeprefix(letters).split('-')[0]
    surname = record['authors'][0].split()[-1]
    return f'{record["year"]}{stem:.<5}{citation["volume"]:.>4}{letters or "."}{first:.>4}{surname[0]}'

def bibtex(record):
    citation = record['citation']
    journal = JOURNALS[record['type']][1]
    names = [(surname, re.sub(r'\. (?=\w\.)', '.~', given)) for surname, given in map(split_name, record['authors'])]
    whole = ' and '.join(f'{{{surname}}}, {given}'.replace(' ', '\0') for surname, given in names)  # Break lines between names only.
    authors = '\n         '.join(wrap(whole, 72, break_long_words=False, break_on_hyphens=False)).replace('\0', ' ')
    key = bibcode(record)
    fields = [('author', f'{{{authors}}}'), ('title', f'"{{{latex(record["title"])}}}"'),
              ('journal', f'{{{journal}}}'), ('year', record['year']), ('month', citation['month']),
              ('volume', f'{{{citation["volume"]}}}'), ('number', f'{{{citation["number"]}}}')]
    if '-' not in citation['page']: fields.append(('eid', f'{{{citation["page"]}}}'))
    fields += [('pages', f'{{{citation["page"]}}}'), ('doi', f'{{{doi(record)}}}')]
    if 'arxiv' in record:
        fields += [('archivePrefix', '{arXiv}'), ('eprint', f'{{{record["arxiv"]}}}'), ('primaryClass', '{astro-ph.EP}')]
    fields.append(('adsurl', f'{{https://ui.adsabs.harvard.edu/abs/{key}}}'))
    return f'@ARTICLE{{{key},\n'+',\n'.join(f'{name:>13} = {value}' for name, value in fields)+'\n}'

def aastex(record):
    """All authors up to three; otherwise the first three and et al."""
    citation = record['citation']
    names = [split_name(name) for name in record['authors']]
    short = [f'{surname}, {initials(given)}' for surname, given in names]
    if len(names) > 3: listed = ', '.join(short[:3])+', et al.'
    elif len(names) > 2: listed = ', '.join(short[:-1])+r', \& '+short[-1]
    else: listed = r' \& '.join(short)
    label = names[0][0]+(' et al.' if len(names) > 2 else r' \& '+names[1][0] if len(names) == 2 else '')
    first = citation['page'].split('-')[0]
    return (f'\\bibitem[{label}({record["year"]})]{{{bibcode(record)}}} {listed}\\ {record["year"]}, '
            f'{JOURNALS[record["type"]][1]}, {citation["volume"]}, {citation["number"]}, {first}. doi:{doi(record)}')

def doi(record):
    return record['links'].get('publication', '').removeprefix('https://doi.org/')

def work_key(record):
    """What a study or a listed paper is saved under: its DOI, or the arXiv number of a preprint."""
    return (doi(record) if 'links' in record else record.get('doi') or record.get('arxiv', '')).lower()

def check_published(published):
    """The journal version of a preprint."""
    if not isinstance(published, dict) or not {'doi', 'venue', 'year'} <= set(published) <= {'doi', 'venue', 'year', 'month', 'volume', 'page'}: raise ValueError('Invalid journal version')
    venue, valid = published['venue'], lambda value, low, high: type(value) is int and low <= value <= high
    if not re.fullmatch(r'10\.\d{4,9}/[^\s<>"\\]+', str(published['doi'])) or not isinstance(venue, str) or not venue.strip() or len(venue) > 200 or not venue.isprintable(): raise ValueError('Invalid journal version')
    if not valid(published['year'], 1990, 2100) or not valid(published.get('month', 1), 1, 12) or not valid(published.get('volume', 1), 1, 10**6): raise ValueError('Invalid journal version')
    if not re.fullmatch(r'[A-Za-z]*\d+', str(published.get('page', '1'))): raise ValueError('Invalid journal version')

def check_entry(identifier, entry):
    """Structure of one SciX answer. Nothing else from SciX reaches a page."""
    required = {'arxiv', 'bibcode', 'bibtex', 'aastex'}
    if not isinstance(entry, dict) or not required <= set(entry) <= required | {'citations', 'authors', 'published'}: raise ValueError('Invalid SciX entry fields')
    if 'citations' in entry and (type(entry['citations']) is not int or entry['citations'] < 0): raise ValueError('Invalid SciX citation count')
    if 'authors' in entry:
        names = entry['authors']
        if not isinstance(names, list) or not names or not all(isinstance(n, str) and n.strip() and len(n) < 200 and n.isprintable() and '@' not in n for n in names): raise ValueError('Invalid SciX authors')
    identifiers = [identifier]
    if 'published' in entry: check_published(entry['published']); identifiers.append(entry['published']['doi'])
    key = entry['bibcode']
    if not isinstance(key, str) or not re.fullmatch(r'[A-Za-z0-9.&]{19}', key): raise ValueError('Invalid SciX identifier')
    if entry['arxiv'] is not None and not (isinstance(entry['arxiv'], str) and ARXIV.fullmatch(entry['arxiv'])): raise ValueError('Invalid SciX arXiv number')
    shapes = {'bibtex': r'@[A-Za-z]+\{'+re.escape(key)+r',\n.+\n\}', 'aastex': r'\\bibitem\[[^\n]+\]\{'+re.escape(key)+r'\} [^\n]+'}
    for kind, shape in shapes.items():
        text = entry[kind]
        if not isinstance(text, str) or len(text) > 50_000 or not re.fullmatch(shape, text, re.S): raise ValueError(f'Invalid SciX {kind} entry')
        if not all(c.isprintable() or c == '\n' for c in text) or not any(i in text.replace('\\', '').lower() for i in identifiers): raise ValueError(f'Invalid SciX {kind} entry')

def read_snapshot(path):
    """The saved SciX answers. A damaged file stops the build instead of reaching a page."""
    saved = json.loads(Path(path).read_text())
    if not isinstance(saved, dict) or set(saved) != {'source', 'retrieved', 'entries'} or saved['source'] != 'SciX': raise ValueError('Invalid SciX file')
    if not isinstance(saved['retrieved'], str) or date.fromisoformat(saved['retrieved']).isoformat() != saved['retrieved']: raise ValueError('Invalid SciX date')
    if not isinstance(saved['entries'], dict): raise ValueError('Invalid SciX entries')
    for identifier, entry in saved['entries'].items(): check_entry(identifier, entry)
    return saved

def bibtex_field(text, name):
    """Where one field starts and ends, without its comma."""
    return re.search(rf'^ *{name} = .*?(?=,\n *\w+ = |\n\}})', text, re.S | re.M)

def plain_field(text, name):
    """The value of one field without braces, or nothing."""
    return re.sub(r'^.*? = |[{}"]', '', found[0]) if (found := bibtex_field(text, name)) else ''

def first_page(text): return (plain_field(text, 'eid') or plain_field(text, 'pages')).split('-')[0]

def corrected(entry, record):
    """The SciX entry with the reviewed value in each field that SciX has wrong. The saved file keeps SciX's wording."""
    corrects = record.get('citation', {}).get('corrects')
    if not corrects: return entry
    text, reviewed = entry['bibtex'], bibtex(record)
    for name in corrects:
        line, found = bibtex_field(reviewed, name)[0], bibtex_field(text, name)
        if found: text = text[:found.start()]+line+text[found.end():]
        else:  # SciX left the field out, so it follows the volume.
            end = bibtex_field(text, 'volume').end()
            text = text[:end]+',\n'+line+text[end:]
    return entry | {'bibtex': text, 'aastex': aastex(record)}

def differences(entry, record):
    """Fields where the published entry still disagrees with the reviewed record."""
    if 'citation' not in record: return []
    published, reviewed = corrected(entry, record)['bibtex'], bibtex(record)
    value = lambda text, name: ' '.join(found[0].split()) if (found := bibtex_field(text, name)) else None
    return [name for name in ('author', 'month', 'volume', 'number') if value(published, name) != value(reviewed, name)]

@lru_cache(maxsize=1)
def _saved(path):
    return read_snapshot(path) if path.exists() else {'retrieved': None, 'entries': {}}

def saved_entry(record):
    """The saved SciX answer for a study or a listed paper, or an empty one."""
    entries = _saved(SNAPSHOT)['entries']
    # A preprint that was just updated to its journal version is still saved under its arXiv number.
    return entries.get(work_key(record)) or entries.get(record.get('arxiv'), {})

def metrics(records):
    """Total citations and h-index of these works on the day of the last reading, or None before the first full one."""
    counts = sorted((c for r in records if (c := saved_entry(r).get('citations')) is not None), reverse=True)
    if not counts: return None
    return {'retrieved': _saved(SNAPSHOT)['retrieved'], 'citations': sum(counts), 'h': sum(c >= n for n, c in enumerate(counts, 1)), 'counted': len(counts), 'works': len(records)}

def citation_details(record):
    """What the arXiv and Cite buttons show: the saved SciX values when there are any, otherwise the stored ones."""
    details = dict(arxiv=record.get('arxiv'), bibcode=None, bibtex=None, aastex=None)
    if 'citation' in record: details.update(bibcode=bibcode(record), bibtex=bibtex(record), aastex=aastex(record))
    entry = saved_entry(record)
    return details | {k: v for k, v in corrected(entry, record).items() if v and k in details} if entry else details
