# SKA edit

Whole edit and all 2D/3D scenes, timed by the real voice. Every shot hangs on a script line (`"line:phrase"` in `shots.py`), so the real voice only moves the timing.

- `python3 build.py <scratch>` : script + `shots.py` + aligned voice -> `data.json`, `edl.json`, `sfx.json`. Long silences are cut.
- `NM=node_modules WOLF=media OUT=frames node render.js frames 0-734` : frames. Draft: add `FPS=12 DPR=.5`. `stills 1,5.2` for single pictures.
- `python3 ../../loveza/full/mix.py voice.wav sfx_dir out.wav` : sound.

`flat.js` = old 2D scenes, still imported by the kluea, bigc and fastwork edits. `cut.js` = 2D collage scenes and chapter cards, `d3.js` = 3D scenes, `main.js` = real pictures, stock footage, GIFs, wolf, text. Media stays out of this public repo; sources are in `../NOTES.md`.
