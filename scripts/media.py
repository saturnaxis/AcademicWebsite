"""Persistent media validation and optional local playback."""
import hashlib
import json
from pathlib import Path
from html import escape
import argparse
ROOT = Path(__file__).resolve().parents[1]

def manifest(root=ROOT):
    entries=json.loads((root/'data/media.json').read_text())
    for item in entries.values():
        path=Path(item['path'])
        if not path.as_posix().startswith('assets/media/') or '..' in path.parts or not (root/path).resolve().is_relative_to((root/'assets/media').resolve()):
            raise ValueError('Invalid media path')
        if not (root/item['poster']).is_file():
            raise ValueError('Missing media poster')
    return entries

def verify(root=ROOT, required=False):
    for item in manifest(root).values():
        path=root/item['path']
        if not path.is_file():
            if required and item['required']: raise ValueError(f'Missing required media: {path}')
            continue
        with path.open('rb') as stream:
            digest=hashlib.file_digest(stream,'sha256').hexdigest()
        if path.stat().st_size!=item['bytes'] or digest!=item['sha256']:
            raise ValueError(f'Media checksum mismatch: {path}')

def render_unk(root=ROOT):
    item=manifest(root)['unk-lab']; poster='../'+escape(item['poster'],quote=True)
    description='Silent laboratory demonstration showing water flowing through a tray of granular material with miniature plants and markers.'
    if (root/item['path']).is_file():
        player=f'<div class="unk-player"><video controls playsinline preload="none" poster="{poster}" aria-labelledby="unk-video-title" aria-describedby="unk-video-description" src="../{escape(item["path"],quote=True)}">Video playback is not supported by this browser.</video><button type="button" class="unk-play" aria-label="Play laboratory video" hidden><span aria-hidden="true">▶</span></button></div><p class="media-error" hidden>Video unavailable. Please try again later.</p>'
    else:
        player=f'<img src="{poster}" width="360" height="640" alt="Laboratory tray with water and granular material" loading="lazy"><p>Video unavailable in this source-only copy.</p>'
    return f'<section class="unk-media" aria-labelledby="unk-video-title"><h3 id="unk-video-title">Laboratory teaching at UNK</h3>{player}<p id="unk-video-description">{description}</p></section>'

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--required',action='store_true');p.add_argument('--root',type=Path,default=ROOT);a=p.parse_args();verify(a.root,a.required)
