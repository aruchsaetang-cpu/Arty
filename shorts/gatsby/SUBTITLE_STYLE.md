# Gatsby Funeral subtitles: the Aura Monster caption style, re-used at 1920x1080

## Where the style comes from
The final Aura Monster film used the HyperFrames word-pop captions, not the older ASS file:
`shorts/aura/finish.sh` overlays `caps/frame_NNNNNN.png`, rendered from `shorts/aura/hf/index.html`, which
`shorts/aura/captions.py` generates (`HANDOFF.md`: "Whisper-timed word-pop captions (words.py, captions.py, HyperFrames caps/)").
`shorts/aura/subs.py` / `subs.ass` (DejaVu Sans 62, sentence at a time) was only the fallback, so it is NOT the style used here.
`shorts/kuro_oni/compose*.py` captions are prototype info bars (not a finished style), so they were not used.

Aura style (from `shorts/aura/captions.py`):

| item | Aura (1080x1920 portrait) | Gatsby (1920x1080 landscape) |
|---|---|---|
| font | Inter Display Black (900), `hf/fonts/InterDisplay-Black.otf` | same file, copied to `shorts/gatsby/fonts/` and passed to libass with `fontsdir` |
| size | 86 px, key words 104 px (x1.21) | 72 px, key words 86 px (x1.19) |
| fill | white `#fff`, key words aura-white `#f2f8ff` | white |
| outline | `-webkit-text-stroke: 9px #0a0d14` with `paint-order: stroke fill` (4.5 px visible outside) | libass outline 5 px, colour `#0a0d14` |
| shadow | none (glow only) | none (glow only) |
| glow | spoken word: `0 0 14px rgba(255,255,255,.55)`; key word: `0 0 18px` + `0 0 46px` blue-white, fades 0.2 s after the word | separate blurred white outline layer (`\blur9`, 8 px) that lights up on each word at its start (normal ~56%, key ~81% opacity), fades 0.2 s after the word ends; key words keep a faint halo |
| important words | bigger + stronger aura-white glow (the "accent" is the glow, not a colour) | same: bigger + stronger glow. Key words: names (Gatsby, Gatz, Jimmy, Carraway, Wolfsheim, Klipspringer), funeral, tomorrow, goodbye, flowers, tennis shoes, picnic |
| word animation | each word pops in at its Whisper start: opacity 0 -> 1, scale 0.62 -> 1, y +26 -> 0, 0.16 s `back.out(2.4)` | each word appears at its Whisper start (opacity 0 -> 1 in 0.1 s) with its glow flash. **No scale/rise pop**: see below |
| exit | whole caption fades in 0.06 s | 60 ms fade-out |
| grouping | <=3 words, one line, split at punctuation | 1-2 lines, <=38 chars per line, split at sentence ends, pauses > 0.7 s, speaker segments and scene cuts |
| position | centre, top 1250 px of 1920 (lower third) | bottom-centre, baseline 84 px from the bottom (text band ~ y 83-92 %), 120 px side margins (safe width 1680 px) |

## What differs and why (honest list)
- **Renderer**: Aura used HyperFrames (headless Chrome + GSAP) to render a PNG overlay. Gatsby was due the same day
  with Blender using the CPU, so the captions are libass (`ass` filter in ffmpeg) burned in during the one film encode.
  Same font file, colours, stroke, sizes ratio, glow-on-spoken-word and word-by-word reveal.
- **Lost**: the per-word scale/rise "back.out" bounce. In ASS an inline scale changes the line layout while it animates
  (neighbouring words would shift), so only the opacity + glow pop is kept. A HyperFrames re-render (`captions.py` pattern,
  1920x1080, 4721 frames) can add it back later if wanted.
- Bigger groups (1-2 lines) instead of Aura's 3-word chunks because this is a dialogue film, as requested.

## Placement and faces
All shots were checked on contact sheets (`work/qc_subs.png`, `work/st_sheet.png`): faces sit in the upper 2/3 in every
set-up (close-ups on the phone, wide classroom shots), so one consistent bottom position is used, no per-scene shifts.
