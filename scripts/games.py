"""What each game teaches, runs on and contains: a short summary on its card, the rest in its Details popup."""
import json
import re
from html import escape
from pathlib import Path
from scripts.content import check, image_size, text
ROOT = Path(__file__).resolve().parents[1]
FIELDS = {'topics','devices','status','download','controls','parts_title','parts','screenshots','more'}
SHOT_FIELDS = {'path','alt','caption'}
MAX_SHOTS = 6
SEPARATE_SITE = 'The game opens in a new tab. It is a separate website, so the privacy settings here do not apply to it.'

def validate_games(games):
    check(isinstance(games,dict),'Game details must be an object')
    for ident,g in games.items():
        check(isinstance(g,dict) and set(g)==FIELDS,f'{ident}: invalid game fields')
        check(isinstance(g['topics'],list) and bool(g['topics']) and all(text(t) for t in g['topics']) and len(set(g['topics']))==len(g['topics']),f'{ident}: invalid topics')
        check(all(text(g[k]) for k in ('devices','status','parts_title','more')),f'{ident}: missing game text')
        check(g['download'] is None or text(g['download']),f'{ident}: invalid download note')
        for key in ('controls','parts'):
            check(isinstance(g[key],list) and bool(g[key]),f'{ident}: {key} must be a list')
            check(all(isinstance(r,dict) and set(r)=={'name','text'} and text(r['name']) and text(r['text']) for r in g[key]),f'{ident}: invalid {key}')
            check(len({r['name'] for r in g[key]})==len(g[key]),f'{ident}: repeated {key}')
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
    rows=[('Topics',', '.join([first,*(t[0].lower()+t[1:] for t in rest)])),('Plays on',game['devices']),('Status',game['status'])]
    if game['download']: rows.append(('Download',game['download']))
    return '<dl class="game-facts">'+terms(rows)+'</dl>'

def gallery(game, root):
    """One screenshot at a time. The images are requested when the popup opens; a swipe or the buttons move them."""
    items=''
    for shot in game['screenshots']:
        width,height=image_size(ROOT/shot['path'])
        items+=(f'<li><figure><img src="{escape(root+shot["path"])}" alt="{escape(shot["alt"])}" width="{width}" height="{height}" decoding="async">'
                f'<figcaption>{escape(shot["caption"])}</figcaption></figure></li>')
    return ('<div class="game-gallery"><ul class="carousel-track" tabindex="0" aria-label="Screenshots">'+items+'</ul>'
            '<div class="carousel-steps" role="group" aria-label="Browse screenshots" hidden><button type="button" data-carousel-step="-1">Previous</button>'
            '<p role="status"></p><button type="button" data-carousel-step="1">Next</button></div></div>')

def game_details(ident, game, root):
    """A closed copy for the popup. The page itself shows only the card."""
    rows=lambda items:terms((r['name'],r['text']) for r in items)
    return (f'<template id="game-details-{escape(ident)}">{gallery(game,root)}{game_facts(game)}<h3>{escape(game["parts_title"])}</h3><dl class="game-parts">{rows(game["parts"])}</dl>'
            f'<h3>Controls</h3><dl class="game-parts">{rows(game["controls"])}</dl><p>{escape(game["more"])}</p><p class="muted">{SEPARATE_SITE}</p></template>')
