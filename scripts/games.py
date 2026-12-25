"""What each game teaches and how it plays: a synopsis and the facts for its Details popup.

The guides below the cards help a host bring a game to an event."""
import json
import re
from html import escape
from pathlib import Path
from scripts.content import check, image_size, text
ROOT = Path(__file__).resolve().parents[1]
FIELDS = {'topics','synopsis','devices','status','download','screenshots'}
SHOT_FIELDS = {'path','alt','caption'}
MAX_SHOTS = 6
MAX_SYNOPSIS = 280
GUIDE_FIELDS = {'id','game','title','lead','tips'}
SEPARATE_SITE = 'The game opens in a new tab. It is a separate website, so the privacy settings here do not apply to it.'
ARTWORK = 'Game by Billy Quarles, with artwork generated with ChatGPT 6.2 Sol.'

def validate_games(games):
    check(isinstance(games,dict),'Game details must be an object')
    for ident,g in games.items():
        check(isinstance(g,dict) and set(g)==FIELDS,f'{ident}: invalid game fields')
        check(isinstance(g['topics'],list) and bool(g['topics']) and all(text(t) for t in g['topics']) and len(set(g['topics']))==len(g['topics']),f'{ident}: invalid topics')
        check(all(text(g[k]) for k in ('synopsis','devices','status')),f'{ident}: missing game text')
        check(len(g['synopsis'])<=MAX_SYNOPSIS,f'{ident}: a synopsis has at most {MAX_SYNOPSIS} characters')
        check(g['download'] is None or text(g['download']),f'{ident}: invalid download note')
        shots=g['screenshots']
        check(isinstance(shots,list) and 2<=len(shots)<=MAX_SHOTS,f'{ident}: two to {MAX_SHOTS} screenshots')
        for shot in shots:
            check(isinstance(shot,dict) and set(shot)==SHOT_FIELDS and all(text(v) for v in shot.values()),f'{ident}: invalid screenshot')
            check(bool(re.fullmatch(r'assets/images/game-[a-z0-9-]+\.webp',shot['path'])) and (ROOT/shot['path']).is_file(),f'{ident}: missing screenshot')
        check(len({s['path'] for s in shots})==len(shots),f'{ident}: repeated screenshot')
    return games

def load_games():
    return validate_games(json.loads((ROOT/'data/games.json').read_text(encoding='utf-8')))

def check_catalog(games, projects):
    check(set(games)=={p['id'] for p in projects if p['category']=='games'},'Every game in the catalog, and nothing else, needs game details')

def terms(rows):
    return ''.join(f'<div><dt>{escape(name)}</dt><dd>{escape(value)}</dd></div>' for name,value in rows)

def game_facts(game):
    first,*rest=game['topics']
    rows=[('Explore',', '.join([first,*(t[0].lower()+t[1:] for t in rest)])),('Play on',game['devices']),('Ready now',game['status'])]
    if game['download']: rows.append(('First visit',game['download']))
    return '<dl class="game-facts">'+terms(rows)+'</dl>'

def gallery(game, root):
    """One screenshot at a time. The images are requested when the popup opens; a swipe or the buttons move them."""
    items=''
    shape='/'.join(map(str,image_size(ROOT/game['screenshots'][0]['path'])))
    for shot in game['screenshots']:
        width,height=image_size(ROOT/shot['path'])
        items+=(f'<li><figure><img src="{escape(root+shot["path"])}" alt="{escape(shot["alt"])}" width="{width}" height="{height}" decoding="async">'
                f'<figcaption>{escape(shot["caption"])}</figcaption></figure></li>')
    return ('<div class="game-gallery" style="--shot:'+shape+'"><ul class="carousel-track" tabindex="0" aria-label="Screenshots">'+items+'</ul>'
            '<div class="carousel-steps" role="group" aria-label="Browse screenshots" hidden><button type="button" data-carousel-step="-1">Previous</button>'
            '<p role="status"></p><button type="button" data-carousel-step="1">Next</button></div></div>')

def game_details(ident, game, root):
    """A closed copy for the popup: pictures, how the game plays and the facts. The page itself shows only a compact tile."""
    return (f'<template id="game-details-{escape(ident)}">{gallery(game,root)}<p class="game-synopsis">{escape(game["synopsis"])}</p>{game_facts(game)}'
            f'<p class="muted">{SEPARATE_SITE} {ARTWORK}</p></template>')

def validate_guides(guides, games):
    check(isinstance(guides,list) and all(isinstance(g,dict) and set(g)==GUIDE_FIELDS for g in guides),'Invalid game guide fields')
    check(len({g['id'] for g in guides})==len(guides) and len({g['game'] for g in guides})==len(guides),'Repeated game guide')
    for g in guides:
        ident=g['id']
        check(isinstance(ident,str) and bool(re.fullmatch(r'[a-z]+(-[a-z]+)*',ident)) and g['game'] in games,f'{ident}: invalid game guide')
        check(text(g['title']) and text(g['lead']),f'{ident}: missing guide text')
        check(isinstance(g['tips'],list) and bool(g['tips']) and all(isinstance(t,dict) and set(t)=={'name','text'} and text(t['name']) and text(t['text']) for t in g['tips']),f'{ident}: invalid guide tips')
    return guides

def load_guides(games):
    return validate_guides(json.loads((ROOT/'data/game-guides.json').read_text(encoding='utf-8')),games)

def guide_links(guides):
    """A way down to the guides for readers who came for an event."""
    return ('<nav class="guide-links" aria-label="Using the games with others"><ul>'
            +''.join(f'<li><a href="#{escape(g["id"])}">{escape(g["title"])}</a></li>' for g in guides)+'</ul></nav>')

def game_guides(guides, projects):
    catalog={p['id']:p for p in projects}
    html=''
    for g in guides:
        game=catalog[g['game']]
        html+=(f'<section class="game-guide" id="{escape(g["id"])}" aria-labelledby="{escape(g["id"])}-title"><h2 id="{escape(g["id"])}-title">{escape(g["title"])}</h2>'
               f'<p class="lead">{escape(g["lead"])}</p>'
               f'<dl class="guide-tips">{terms((t["name"],t["text"]) for t in g["tips"])}</dl>'
               f'<p class="postcard-links guide-actions"><a href="{escape(game["homepage"],quote=True)}" target="_blank" rel="noopener noreferrer">Play {escape(game["title"])} ↗<span class="sr-only"> (opens in new tab)</span></a></p></section>')
    return html
