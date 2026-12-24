"""Articles and videos about Billy Quarles's work: the newest on the homepage, all of them on About."""
import json
from html import escape
from pathlib import Path
from scripts.content import check, ident, scholarly_anchor, text, url
from scripts.records import is_month, month
ROOT = Path(__file__).resolve().parents[1]
NEWEST = 9  # On the homepage: three steps on a wide window.
ACTIONS = {'article':'Read article','video':'Watch video'}
FIELDS = {'id','outlet','title','date','kind','url'}

def validate_mentions(rows):
    check(isinstance(rows,list) and bool(rows),'Media mentions must be a list')
    for r in rows:
        check(isinstance(r,dict) and set(r)==FIELDS and ident(r['id']),'Invalid media mention')
        name=f"Media mention {r['id']}"
        check(text(r['outlet']) and text(r['title']) and r['kind'] in ACTIONS,name+': invalid outlet, title or kind')
        check(is_month(r['date']),name+': invalid date')
        check(url(r['url']),name+': the address must use HTTPS')
    for key in ('id','url'): check(len({r[key] for r in rows})==len(rows),f'Media mentions repeat an {key}')
    dates=[r['date'] for r in rows]
    check(dates==sorted(dates,reverse=True),'Media mentions must start with the latest')
    return rows

def load_mentions():
    return validate_mentions(json.loads((ROOT/'data/media-mentions.json').read_text(encoding='utf-8')))

def media_carousel(rows, all_href=None):
    """With all_href, show the newest and link to the page that has them all.
    Text only: the photographs and logos of the outlets are theirs. Swiping works without scripting; the buttons need it."""
    e=lambda v:escape(str(v),quote=True)
    count=len(rows); rows=rows[:NEWEST] if all_href else rows
    more=f'<p class="carousel-more"><a class="button primary dark-primary" href="{e(all_href)}">See all {count} articles and videos</a></p>' if all_href else ''
    cards=''.join(f'<li class="mention"><p class="mention-outlet">{e(r["outlet"])}</p><h3>{e(r["title"])}</h3><p class="mention-date">{month(r["date"])}</p>'
                  f'<div class="postcard-links">{scholarly_anchor(ACTIONS[r["kind"]],r["url"],r["title"])}</div></li>' for r in rows)
    return ('<section id="in-the-media" class="wrap section" aria-labelledby="in-the-media-title"><div class="carousel-heading"><div><h2 id="in-the-media-title">In the media</h2>'
            f'<p class="lead">{"The newest articles" if all_href else "Articles"} and videos about my work and studies I contributed to.</p></div>'
            '<div class="carousel-steps" role="group" aria-label="Browse media coverage" hidden><button type="button" data-carousel-step="-1">Previous</button>'
            '<p role="status"></p><button type="button" data-carousel-step="1">Next</button></div></div>'
            f'<ul class="carousel-track">{cards}</ul>{more}</section>')
