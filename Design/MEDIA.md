# Persistent media

Extract `UNK_lab_video_web.mp4` from the original Wix media ZIP into `assets/media/teaching/UNK_lab_video_web.mp4` before pushing this update. Keep the original archive offline. The manifest in `data/media.json` records exact size and SHA-256. Run `python scripts/media.py --required` before pushing. The build copies assets to Pages; CI requires the video and compares deployed output bytes. Local source-only builds show a poster and unavailable message. Do not add private or unapproved media. The video is 39.12 seconds, H.264, portrait rotation, no audio stream; no speech captions needed, but verify the visual description and privacy throughout before publishing. Poster is a frame at 10 seconds. No autoplay or external hosting.

Custom source and changed-files ZIPs exclude assets/media/ payloads; GitHub-generated source archives still include tracked media. Keep manifest, poster and documentation in source packages. Restore media manually after extracting a source-only archive. Future research and outreach media belong in the corresponding subdirectories; update manifest and provenance when adding them. Do not delete persistent media when applying patches.

## Research simulations (v0.3.03.18)
`assets/media/research/` holds `early-solar-system.mp4` (68 s, 9.4 MB) and `alpha-centauri-tilts.mp4` (14 s, 0.6 MB). Both are H.264 with 4:2:0 color, have no audio stream and are listed as required in `data/media.json`. SCIENTIFIC_POSTCARDS.md records their sources and changes.

New media ships once, in the changed-files ZIP of the release that introduces it, because the build stops when a required file is missing. Later ZIPs leave it out unless it changes. The 50 MB laboratory video is still handled separately, and milestone source archives still exclude `assets/media/`.
