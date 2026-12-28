# Lovely Drink hook (0-55 s)

Opens on Sung. Mostly pictures of the real event (Lovely Drink / Love Potion). Stock only where no real picture exists. The wolf host appears only where his gesture matches the line (thinking = question, shush = secret, close-up = last line). 3D once, for the cap.

- `cuts.json` - edit list: [clip, in-point, start, end, speed]. Negative speed = reversed.
- `real.js` - real-event stills: crop, slow move, on-screen credit. Rows starting `R` in `cuts.json`.
- `extract.py <footage dir> <frames dir>` - cuts 24 fps frames.
- `render.js video out.mp4 mix.wav` - renders (env `NM`, `WOLF` = frames dir, `OUT`). `ONLY=0-4,18-20` re-renders just those seconds. `stills 1,2,3` for a check.
- `mix.py voice.wav sfx_dir out.wav` - voice + sound effects.
- `bottle.js` - 3D bottle, 5 flavours, measured from photos of the real one. `lineup.html` = test page.
  Fonts are close matches, back-side art and cap sticker are simplified, small side text is a stand-in.

Media is not in git (repo is public).

## Footage credits (Pexels)
| clip | link |
|---|---|
| jar_kid | https://www.pexels.com/video/7118320/ |
| shop_welcome | https://www.pexels.com/video/4517354/ |
| line2 | https://www.pexels.com/video/10416677/ |
| fall | https://www.pexels.com/video/855197/ |
| news2 | https://www.pexels.com/video/40178980/ |

Sound effects: vidIQ library.

## Real-event stills (covers of public videos, credited on screen, not licensed: owners may object)
Files are 2x upscales in `<frames dir>/real/`. YouTube ids:
stop oO5k7bL6_4A, ware TfklV8munxU, pack vHblwEM-ZnQ, guard YSBWvydyx4w, v1 dQXtmXgnb2I, v2 oXeGdcQSgRY, v3 PgfAVpYPYEo, cj1 WmN7Y4gaei8 (Lovepotion);
stand CW-dzbE9n9o (LoveLove); basket q1Ahh4H3-88 (CreamLike); four Yd7hveUmdEI (Miramarvelfamily); shelf o_7J9bOp4Xc (Tonaor Family); melon 9Vw1kb2zH2U (GooGid);
claw LX9v8DrUvQE (OZoneland); five Ap9js0C-jPE; rev SlyN3vU2oMY; post wrOJzgOWG84 (Bright Ent, shows Sung's own post about the 15 million loss); fridge bNaBnEAAAFQ (Bootsayarat Sensan)
