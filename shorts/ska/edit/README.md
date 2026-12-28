# SKA edit

Whole edit and all 2D/3D scenes, built before the voice. Every shot hangs on a script line (`"line:phrase"` in `shots.py`), so the real voice only moves the timing.

- `python3 build.py` : `../script_voice.txt` + `shots.py` -> `data.json`, `sfx.json`. Line lengths are guessed from letter count until a voice exists; then replace `tm()` with the alignment from `../../loveza/full/build.py` and lip-sync the wolf (`../../loveza/full/lipsync`).
- `NM=node_modules WOLF=media OUT=frames node render.js frames 0-734` : frames. Draft: add `FPS=12 DPR=.5`. `stills 1,5.2` for single pictures.
- `python3 ../../loveza/full/mix.py voice.wav sfx_dir out.wav` : sound.

`flat.js` = 2D scenes, `d3.js` = 3D scenes (plate, pork mountain, 200-seat hall, trays), `main.js` = real pictures, stock footage, wolf, text. The yellow line at the bottom is a guide and goes away with the real voice. Media stays out of this public repo; sources are in `../NOTES.md`.
