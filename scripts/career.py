"""Education, positions, service and reviewing: the About page and the CV made for printing."""
import json
from html import escape
from pathlib import Path
from scripts.content import check, ident, page_contents, scholarly_anchor, text
from scripts.media_mentions import load_mentions, media_carousel
from scripts.papers import all_papers, authors_line, listed_row, metrics_line, profile_links, source_line
from scripts.records import LEVELS, ROLES, TALK_KINDS, is_month, is_year, joined, month
ROOT = Path(__file__).resolve().parents[1]
CV_TITLE = 'Curriculum vitae'
CV_DESCRIPTION = 'Read or print the curriculum vitae of Billy Quarles: positions, publications, grants, talks, students and service.'
KINDS = {'faculty': 'Faculty positions', 'research': 'Research positions', 'early': 'Earlier teaching'}
# Required fields, then optional ones. Contact details have no field, so they cannot be published by mistake.
FIELDS = {
 'education': ({'degree', 'institution', 'place', 'year'}, {'dissertation', 'supervisors'}),
 'positions': ({'id', 'kind', 'title', 'organization', 'place', 'start', 'end'}, set()),
 'honors': ({'title', 'organization'}, {'year'}),
 'collaborations': ({'title', 'start', 'end', 'groups'}, set()),
 'service': ({'institution', 'roles'}, set()),
}
e = lambda v: escape(str(v), quote=True)

def texts(v): return isinstance(v, list) and bool(v) and all(text(x) for x in v) and len(set(v)) == len(v)

def strings(v):
    if isinstance(v, str): yield v
    elif isinstance(v, (list, dict)):
        for x in (v.values() if isinstance(v, dict) else v): yield from strings(x)

def validate_career(data):
    check(isinstance(data, dict) and set(data) == {*FIELDS, 'interests', 'reviewing'}, 'Invalid career sections')
    check(not any('@' in s for s in strings(data)), 'Career: an email address must not be published')
    for group, (required, optional) in FIELDS.items():
        check(isinstance(data[group], list) and bool(data[group]), f'Career {group} must be a list')
        for r in data[group]: check(isinstance(r, dict) and required <= set(r) <= required | optional, f'Career {group}: invalid fields')
    check(texts(data['interests']), 'Career interests must be a list')
    for r in data['education']:
        check(text(r['degree']) and text(r['institution']) and text(r['place']) and is_year(r['year']), 'Career education: invalid entry')
        check('dissertation' not in r or text(r['dissertation']), 'Career education: invalid dissertation')
        check('supervisors' not in r or texts(r['supervisors']), 'Career education: invalid supervisors')
    seen = set()
    for r in data['positions']:
        check(ident(r['id']) and r['id'] not in seen, 'Career positions: invalid or duplicate ID'); seen.add(r['id'])
        check(r['kind'] in KINDS and text(r['title']) and text(r['organization']) and text(r['place']), f'Position {r["id"]}: invalid entry')
        check(is_month(r['start']) and (r['end'] is None or is_month(r['end']) and r['start'] <= r['end']), f'Position {r["id"]}: invalid dates')
    for r in data['honors']: check(text(r['title']) and text(r['organization']) and is_year(r.get('year', 2000)), 'Career honors: invalid entry')
    for r in data['collaborations']:
        check(text(r['title']) and texts(r['groups']) and is_year(r['start']) and (r['end'] is None or is_year(r['end']) and r['start'] <= r['end']), 'Career collaborations: invalid entry')
    for r in data['service']:
        check(text(r['institution']) and isinstance(r['roles'], list) and bool(r['roles']), 'Career service: invalid entry')
        for role in r['roles']: check(isinstance(role, dict) and set(role) == {'level', 'groups'} and text(role['level']) and texts(role['groups']), 'Career service: invalid role')
    check(isinstance(data['reviewing'], dict) and set(data['reviewing']) == {'journals', 'programs'} and all(map(texts, data['reviewing'].values())), 'Career reviewing: invalid lists')
    for group, key in (('education', 'year'), ('collaborations', 'start')):
        found = [r[key] for r in data[group]]; check(found == sorted(found, reverse=True), f'Career {group} must start with the latest')
    for kind in KINDS:
        found = [r['start'] for r in data['positions'] if r['kind'] == kind]; check(found == sorted(found, reverse=True), f'Career {kind} positions must start with the latest')
    return data

def load_career(): return validate_career(json.loads((ROOT/'data/career.json').read_text(encoding='utf-8')))

def span(start, end, name=str):
    if start == end: return name(start)
    return f'{name(start)} – {name(end) if end else "present"}'

def row(when, what, lines=(), heading=None):
    """One dated line. About gives it a heading; the CV has too many lines for that."""
    title = f'<h{heading}>{what}</h{heading}>' if heading else f'<p><strong>{what}</strong></p>'
    return f'<li><p class="record-date">{when}</p><div>{title}'+''.join(f'<p>{line}</p>' for line in lines if line)+'</div></li>'

def place(r): return e(f'{r["organization"]}, {r["place"]}')
def position_row(r, heading=None): return row(span(r['start'], r['end'], month), e(r['title']), [place(r)], heading)
def collaboration_row(r, heading=None): return row(span(r['start'], r['end']), e(r['title']), [e(', '.join(r['groups']))], heading)
def service_row(r, heading=None):
    title = e(r['institution']); title = f'<h{heading}>{title}</h{heading}>' if heading else f'<p><strong>{title}</strong></p>'
    return f'<li><div>{title}'+''.join(f'<p>{e(x["level"])}: {e(", ".join(x["groups"]))}</p>' for x in r['roles'])+'</div></li>'
def honor_row(r, heading=None):
    title = e(r['title']); title = f'<h{heading}>{title}</h{heading}>' if heading else f'<p><strong>{title}</strong></p>'
    return f'<li><div>{title}<p>{e(r["organization"])}{", "+str(r["year"]) if "year" in r else ""}</p></div></li>'
def review_rows(reviewing, heading=None):
    rows = (('Journals', reviewing['journals']), ('Grant and fellowship programs', reviewing['programs']))
    title = lambda t: f'<h{heading}>{t}</h{heading}>' if heading else f'<p><strong>{t}</strong></p>'
    return ''.join(f'<li><div>{title(t)}<p>{e(", ".join(v))}</p></div></li>' for t, v in rows)

def listing(rows, classes='record-list'): return f'<ul class="{classes}">{rows}</ul>'

def part(ident, title, body): return f'<section id="{ident}" class="record-section" aria-labelledby="{ident}-title"><h2 id="{ident}-title">{title}</h2>{body}</section>'

def about_page(markup, career, profile):
    education = ''.join(f'<p><strong>{e(r["degree"])}</strong><br>{e(r["institution"])} · {r["year"]}</p>' for r in career['education'])
    positions = sorted((r for r in career['positions'] if r['kind'] != 'early'), key=lambda r: r['start'], reverse=True)
    undated = 'record-list record-list-undated'
    parts = [part('positions', 'Positions', listing(''.join(position_row(r, 3) for r in positions))),
             part('honors', 'Honors', listing(''.join(honor_row(r, 3) for r in career['honors']), undated)),
             part('collaborations', 'Research collaborations', listing(''.join(collaboration_row(r, 3) for r in career['collaborations']))),
             part('service', 'Service', listing(''.join(service_row(r, 3) for r in career['service']), undated)),
             part('reviewing', 'Reviewing', listing(review_rows(career['reviewing'], 3), undated))]
    links = (('about', 'Biography'), ('positions', 'Positions'), ('honors', 'Honors'), ('collaborations', 'Research collaborations'), ('service', 'Service'), ('reviewing', 'Reviewing'), ('in-the-media', 'In the media'))
    return '<div class="wrap section contents-layout">'+page_contents('About sections', links, markup.replace('@@EDUCATION@@', education).replace('@@PROFILES@@', profile_links(profile))
            +'<div class="about-career">'+''.join(parts)+'</div>'+media_carousel(load_mentions()))+'</div>'

def paper_row(r):
    href = 'https://doi.org/'+r['doi'] if 'doi' in r else 'https://arxiv.org/abs/'+r['arxiv'] if 'arxiv' in r else None
    title = scholarly_anchor(r['title'], href) if href else e(r['title'])
    # Initials, "et al." and some titles bring their own punctuation.
    stop = '' if r['title'][-1] in '.?!' else '.'
    return f'<li><p class="record-date">{r["year"]}</p><p>{authors_line(r)} {title}{stop} {source_line(r)}</p></li>'

def talk_row(r):
    return row(month(r['date']), e(r['title']), [e(r['venue']), 'With '+e(joined(r['coauthors'])) if 'coauthors' in r else ''])

def grant_row(r):
    amount = f'${r["amount"]:,}'+(', including student support' if r.get('student_support') else '') if 'amount' in r else ''
    years = f'{r["start"]}–{r["end"]}'+(' <span>Fiscal years</span>' if r['years'] == 'fiscal' else '')
    return row(years, e(r['title']), [' · '.join(v for v in (e(r['program']), ROLES[r['role']], amount) if v)])

def student_row(r):
    return row(span(r['start'], r['end'], month), e(r['name']), [e(r['institution'])+(f' · PhD awarded in {r["phd"]}' if 'phd' in r else '')])

def cv_page(career, profile, content, papers, records, courses):
    """Everything comes from the records behind the other pages, so the CV cannot fall behind them."""
    cv = lambda rows: listing(''.join(rows), 'record-list cv-list')
    plain = lambda rows: listing(''.join(rows), 'record-list cv-list record-list-undated')
    sub = lambda title, body: f'<h3>{title}</h3>{body}'
    current = next(r for r in career['positions'] if r['end'] is None)
    degrees = [row(r['year'], e(r['degree']), [e(f'{r["institution"]}, {r["place"]}'),
                   f'Dissertation: {e(r["dissertation"])}' if 'dissertation' in r else '',
                   f'Supervisors: {e(joined(r["supervisors"]))}' if 'supervisors' in r else '']) for r in career['education']]
    taught = {}
    for c in courses:
        if c['status'] == 'taught': taught.setdefault(c['institution'], []).append(f'{c["title"]} ({c["code"]})')
    rows = all_papers(content, papers); books = [listed_row(p) for p in papers if p['kind'] == 'book']
    mentions = [f'<li><p class="record-date">{month(m["date"])}</p><p>{e(m["outlet"])}: {scholarly_anchor(m["title"], m["url"])}</p></li>' for m in load_mentions()]
    sections = [
     ('education', 'Education', cv(degrees)),
     ('interests', 'Research interests', f'<p>{e("; ".join(career["interests"]))}</p>'),
     ('positions', 'Positions', ''.join(sub(title, cv(position_row(r) for r in career['positions'] if r['kind'] == kind)) for kind, title in KINDS.items())),
     ('honors', 'Honors', plain(map(honor_row, career['honors']))),
     ('courses', 'Courses taught', plain(f'<li><div><p><strong>{e(name)}</strong></p><p>{e("; ".join(titles))}</p></div></li>' for name, titles in taught.items())),
     ('grants', 'Research grants and observing programs', cv(map(grant_row, records['grants']))),
     ('publications', 'Publications', metrics_line(content, papers, len(rows))+sub('Book' if len(books) == 1 else 'Books', cv(map(paper_row, books)))+sub('Papers and book chapters', cv(map(paper_row, rows)))),
     ('talks', 'Talks', ''.join(sub(title, cv(talk_row(r) for r in records['talks'] if r['kind'] == kind)) for kind, title in TALK_KINDS.items())),
     ('students', 'Students', ''.join(sub(title+'s', cv(student_row(r) for r in records['students'] if r['level'] == level)) for level, title in LEVELS.items())),
     ('collaborations', 'Research collaborations', cv(map(collaboration_row, career['collaborations']))),
     ('service', 'Service', plain(map(service_row, career['service']))),
     ('reviewing', 'Reviewing', plain([review_rows(career['reviewing'])])),
     ('media', 'In the media', cv(mentions)),
    ]
    orcid = profile['scholarly']['orcid']
    return ('<section class="wrap section cv-page"><p class="cv-back"><a href="../">← About</a></p>'
            f'<h1>{CV_TITLE}</h1><p class="lead">Billy Quarles, PhD<br>{e(current["title"])}, {place(current)}'
            +(f'<br>ORCID {e(orcid.rsplit("/", 1)[1])}' if orcid else '')+'</p>'
            '<div class="about-actions"><button type="button" class="button primary dark-primary" data-print hidden>Print or save as PDF</button></div>'
            '<nav class="record-index" aria-label="On this page">'+''.join(f'<a href="#{i}">{t}</a>' for i, t, _ in sections)+'</nav>'
            +''.join(part(*s) for s in sections)+'</section>')
