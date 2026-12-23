"""BibTeX and AASTeX entries in the ADS default formats, built from reviewed journal metadata.

Formats: https://ui.adsabs.harvard.edu/help/actions/export
An unmapped character stops the build, so a published entry always compiles.
"""
import re
from textwrap import wrap

# type: (ADS bibliographic stem, AASTeX journal name, letters section)
JOURNALS = {
    'The Astronomical Journal': ('AJ', r'\aj', ''),
    'The Astrophysical Journal': ('ApJ', r'\apj', ''),
    'The Astrophysical Journal Letters': ('ApJ', r'\apjl', 'L'),
    'Nature Astronomy': ('NatAs', 'Nature Astronomy', ''),
}
MONTHS = ('jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec')
FIELDS = {'volume','number','page','month'}
ARXIV = re.compile(r'\d{4}\.\d{4,5}')
LATEX = {'á': r"{\'a}", 'ñ': r'{\~n}', 'α': r'{\ensuremath{\alpha}}', '’': "'", '–': '--',
         '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_'}

def latex(value):
    text = ''.join(LATEX.get(c, c) for c in value)
    unsafe = [c for c in value if c not in LATEX and (not ' ' <= c <= '~' or c in '\\{}~^"')]
    if unsafe: raise ValueError(f'No LaTeX form for {unsafe[0]!r} in {value!r}')
    return text

def validate_citation(citation, record):
    """Journal volume, issue, first page or article number, and issue month."""
    if not isinstance(citation, dict) or set(citation) != FIELDS: raise ValueError('Invalid citation fields')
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
    names = [split_name(name) for name in record['authors']]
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
    """All authors up to five; otherwise the first three and et al."""
    citation = record['citation']
    names = [split_name(name) for name in record['authors']]
    short = [f'{surname}, {initials(given)}' for surname, given in names]
    if len(names) > 5: listed = ', '.join(short[:3])+', et al.'
    elif len(names) > 2: listed = ', '.join(short[:-1])+r', \& '+short[-1]
    else: listed = r' \& '.join(short)
    label = names[0][0]+(' et al.' if len(names) > 2 else r' \& '+names[1][0] if len(names) == 2 else '')
    first = citation['page'].split('-')[0]
    return (f'\\bibitem[{label}({record["year"]})]{{{bibcode(record)}}} {listed}\\ {record["year"]}, '
            f'{JOURNALS[record["type"]][1]}, {citation["volume"]}, {citation["number"]}, {first}. doi:{doi(record)}')

def doi(record):
    return record['links']['publication'].removeprefix('https://doi.org/')
