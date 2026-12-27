"""Students, talks and grants: validated records and their pages under Research."""
import json
from html import escape
from pathlib import Path
from scripts.content import (YOUTUBE_ID, check, ident, media_popup, research_navigation, scholarly_anchor,
                             study_href, text, youtube_player)
from scripts.papers import all_papers, listed_title, load_papers
from scripts.publication_merge import scix_url
ROOT = Path(__file__).resolve().parents[1]
# Route name: title, page description and introduction.
RECORD_PAGES = {
 'students': ('Students', 'Meet the undergraduate and graduate students who study planets and moons with Billy Quarles.',
              'I mentor undergraduate and graduate students who study planets, moons and their orbits. Several of their projects have led to published papers.'),
 'talks': ('Talks', 'Browse invited and conference talks by Billy Quarles on exoplanets, exomoons and planetary dynamics.',
           'I speak about planets, moons and their orbits at conferences, universities, planetariums and schools. A YouTube button marks a talk that you can watch.'),
 'grants': ('Grants', 'Browse the research grants and observing programs that have supported work by Billy Quarles.',
            'These grants and observing programs have supported my research. Some also support students.'),
}
LEVELS = {'graduate':'Graduate student','undergraduate':'Undergraduate student'}
TALK_KINDS = {'invited':'Invited talks','conference':'Conference talks'}
ROLES = {'co-investigator':'Co-Investigator','collaborator':'Collaborator'}
YEAR_KINDS = ('calendar','fiscal')
MONTHS = ('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec')
# Required fields, then optional ones. Contact details have no field, so they cannot be published by mistake.
FIELDS = {
 'students': ({'id','name','level','institution','start','end'},{'phd','papers'}),
 'talks': ({'id','kind','title','venue','date'},{'coauthors','youtube_id'}),
 'grants': ({'id','title','program','role','years','start','end'},{'amount','student_support'}),
}
e = lambda v: escape(str(v),quote=True)

def is_year(v): return type(v) is int and 1990<=v<=2100
def is_month(v): return isinstance(v,str) and len(v)==7 and v[4]=='-' and v.replace('-','',1).isdecimal() and is_year(int(v[:4])) and 1<=int(v[5:])<=12
def month(v): return f'{MONTHS[int(v[5:])-1]} {v[:4]}'

def validate_records(data, publications):
    check(isinstance(data,dict) and set(data)==set(FIELDS),'Invalid record collections')
    studies={p['id']:p for p in publications}
    for group,(required,optional) in FIELDS.items():
        rows=data[group]; check(isinstance(rows,list) and bool(rows),group+' must be a list'); seen=set()
        for r in rows:
            check(isinstance(r,dict) and required<=set(r)<=required|optional,group+' invalid fields')
            check(ident(r['id']) and r['id'] not in seen,group+' invalid or duplicate ID'); seen.add(r['id'])
    for r in data['students']:
        name=f"Student {r['id']}"
        check(text(r['name']) and text(r['institution']) and '@' not in r['name']+r['institution'],name+': invalid name or institution')
        check(r['level'] in LEVELS,name+': invalid level')
        check(is_month(r['start']) and (r['end'] is None or is_month(r['end']) and r['start']<=r['end']),name+': invalid dates')
        check('phd' not in r or r['level']=='graduate' and is_year(r['phd']),name+': invalid PhD year')
        if 'papers' in r:
            check(isinstance(r['papers'],list) and bool(r['papers']),name+': papers must be a list')
            for paper in r['papers']:
                if isinstance(paper,str):
                    check(paper in studies,f'{name}: unknown study {paper!r}')
                    check(any(r['name'].split()[-1]==a.split()[-1] for a in studies[paper]['authors']),f'{name}: not an author of {paper}')
                else:
                    check(isinstance(paper,dict) and set(paper)=={'title','year','bibcode'} and text(paper['title']) and is_year(paper['year']) and scix_url(paper['bibcode']),name+': invalid paper')
                    check(paper['title'] not in {p['title'] for p in publications},f"{name}: refer to the study of {paper['title']!r}")
    for r in data['talks']:
        name=f"Talk {r['id']}"
        check(r['kind'] in TALK_KINDS and text(r['title']) and text(r['venue']) and is_month(r['date']),name+': invalid talk')
        check('coauthors' not in r or isinstance(r['coauthors'],list) and bool(r['coauthors']) and all(text(a) for a in r['coauthors']),name+': invalid coauthors')
        check('youtube_id' not in r or isinstance(r['youtube_id'],str) and YOUTUBE_ID.fullmatch(r['youtube_id']),name+': invalid YouTube ID')
    for kind in TALK_KINDS:
        dates=[r['date'] for r in data['talks'] if r['kind']==kind]
        check(dates==sorted(dates,reverse=True),kind+' talks must start with the latest')
    for r in data['grants']:
        name=f"Grant {r['id']}"
        check(text(r['title']) and text(r['program']) and r['role'] in ROLES and r['years'] in YEAR_KINDS,name+': invalid grant')
        check(is_year(r['start']) and is_year(r['end']) and r['start']<=r['end'],name+': invalid years')
        check('amount' not in r or type(r['amount']) is int and r['amount']>0,name+': invalid amount')
        check('student_support' not in r or r['student_support'] is True,name+': invalid student support')
    return data

def load_records(publications):
    return validate_records({k:json.loads((ROOT/'data'/f'{k}.json').read_text(encoding='utf-8')) for k in FIELDS},publications)

def joined(names): return names[0] if len(names)==1 else ', '.join(names[:-1])+' and '+names[-1]

def entry(when, title, lines, extra='', attrs=''):
    """One row of any list: when, what, and the details that follow."""
    return (f'<li{attrs}><p class="record-date">{when}</p><div><h3>{title}</h3>'
            +''.join(f'<p>{line}</p>' for line in lines if line)+extra+'</div></li>')

def student_entry(r, content, root):
    papers=[]; listed={p['bibcode']:p for p in all_papers(content,load_papers(content)) if 'bibcode' in p}
    for paper in r.get('papers',[]):
        if isinstance(paper,str):
            study=next(p for p in content['publications'] if p['id']==paper)
            papers.append((study['year'],f'<a href="{e(study_href(content,study,root))}">{e(study["title"])}</a>'))
        else: papers.append((paper['year'],listed_title(paper|{k:listed[paper['bibcode']][k] for k in ('arxiv','doi') if k in listed[paper['bibcode']]})))
    listed=''
    if papers:
        listed=f'<p class="record-papers-label">{"Papers" if len(papers)>1 else "Paper"} together</p><ul class="record-papers">'+''.join(f'<li><span>{year}</span> {link}</li>' for year,link in papers)+'</ul>'
    end=month(r['end']) if r['end'] else 'present'
    return entry(f'{month(r["start"])} – {end}',e(r['name']),
                 [('' if r['end'] else LEVELS[r['level']]+', ')+e(r['institution']),f'PhD awarded in {r["phd"]}' if 'phd' in r else ''],listed)

def talk_entry(r):
    if 'youtube_id' not in r: button,attrs='',''
    else:
        watch='https://www.youtube.com/watch?v='+r['youtube_id']
        anchor,popup=media_popup('video','Talk: '+r['title'],('YouTube',watch,r['title']),
            youtube_player(r['youtube_id'],r['title'])+f'<p>{e(r["venue"])}, {month(r["date"])}</p><p>If the player does not appear, {scholarly_anchor("watch on YouTube",watch)}.</p>')
        button,attrs=popup+f'<div class="postcard-links record-actions">{anchor}</div>',' data-media-card'
    return entry(month(r['date']),e(r['title']),[e(r['venue']),'With '+e(joined(r['coauthors'])) if 'coauthors' in r else ''],button,attrs)

def grant_entry(r):
    years=f'{r["start"]}–{r["end"]}'+(' <span>Fiscal years</span>' if r['years']=='fiscal' else '')
    amount=f'${r["amount"]:,}'+(', including student support' if r.get('student_support') else '') if 'amount' in r else ''
    return entry(years,e(r['title']),[e(r['program']),ROLES[r['role']]+(f' · {amount}' if amount else '')])

def record_sections(name, data, content, root):
    if name=='students':
        rows=data['students']; former=lambda level: [r for r in rows if r['end'] and r['level']==level]
        groups=[('current','Current students',[r for level in LEVELS for r in rows if not r['end'] and r['level']==level]),('graduate','Former graduate students',former('graduate')),
                ('undergraduate','Former undergraduate students',former('undergraduate'))]
        render=lambda r: student_entry(r,content,root)
    elif name=='talks':
        groups=[(kind,title,[r for r in data['talks'] if r['kind']==kind]) for kind,title in TALK_KINDS.items()]; render=talk_entry
    else: groups=[('list','Research grants and observing programs',data['grants'])]; render=grant_entry
    return [(ident,title,''.join(render(r) for r in rows)) for ident,title,rows in groups if rows]

def record_page(name, data, content, guide, root='../../'):
    """Every group is complete without scripting; only the popup player needs it."""
    title,_,intro=RECORD_PAGES[name]; sections=record_sections(name,data,content,root)
    parts=['<section class="wrap section research-theme-page research-layout">'+research_navigation(content,name)+
           f'<div class="research-main"><p><a href="../">← Research overview</a></p><h1>{title}</h1><p class="lead">{e(intro)}</p>']
    if len(sections)>1:
        parts.append('<nav class="record-index" aria-label="On this page">'+''.join(f'<a href="#{i}">{t}</a>' for i,t,_ in sections)+'</nav>')
    parts+=[f'<section id="{i}" class="record-section" aria-labelledby="{i}-title"><h2 id="{i}-title">{t}</h2><ul class="record-list">{rows}</ul></section>' for i,t,rows in sections]
    if name=='students':
        parts.append(f'<section class="record-section" aria-labelledby="join-title"><h2 id="join-title">Work with me</h2><p>You can start with the methods in my binary systems guide. Contact me to discuss a possible project.</p>'
                     f'<div class="research-opportunity-actions"><a href="{e(guide)}">Explore the binary systems research guide</a><button type="button" data-contact>Contact about research</button></div></section>')
    return ''.join(parts)+'</div></section>'
