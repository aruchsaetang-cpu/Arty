# Lovely Drink hook (0-58.9 s)

Layout follows the reference channel's top clip: one real scene with date and page name, quote, who they are, easy guess, twist, one question, title card. The wolf host talks for about half of it, with grey text boxes on the right; real pictures only where the viewer must see the real thing. Order like the reference: real pictures only for 0-18 s, then the host, broken only by the loss news, rivals, scandal news and the cap. Hard cuts, a label on real pictures (small line, big line with one red word, red underline). Text font: Noto Sans Thai 800, narrowed to 90%. Ideas with no real picture are flat 2D (`flat.js`); 3D once, for the cap. The host tells a story: use only the calm clips (open palm, hands together, arms on desk, thinking, shush). No fist, wave or arms-wide: they look happy. On "stop" the picture goes grey, then black. `PUSH` in `main.js` lists the cuts that slide.

- `cuts.json` - edit list: [clip, in-point, start, end, speed]. Negative speed = reversed.
- `real.js` - real-event stills: crop, slow move, on-screen credit. Rows starting `R` in `cuts.json`.
- `extract.py <footage dir> <frames dir>` - cuts 24 fps frames for stock clips (none used now).
- `render.js video out.mp4 mix.wav` - renders (env `NM`, `WOLF` = frames dir, `OUT`). `ONLY=0-4,18-20` re-renders just those seconds. `stills 1,2,3` for a check.
- `mix.py voice.wav sfx_dir out.wav` - voice + sound effects.
- `tighten.py voice.wav` - cuts silence longer than 0.28 s down to 0.16 s and moves cuts, text and sounds with it. Already run; run again only after a new edit with gaps.
- `edl.json` - which parts of the full voice file play, in order: [voice in, voice out, new start]. Order: date + scene, quote, reveal, easy guess (taste), twist, one question. Three lines (8:03, 8:55 and 10:22 in the voice) are borrowed from later, so the full edit must not repeat them.
- `bottle.js` - 3D bottle, 5 flavours, measured from photos of the real one. `lineup.html` = test page.
  Fonts are close matches, back-side art and cap sticker are simplified, small side text is a stand-in.

Media is not in git (repo is public).

## Credits
Sound effects: vidIQ library.

## Real-event stills (covers of public videos, credited on screen, not licensed: owners may object)
Files are 2x upscales in `<frames dir>/real/`. YouTube ids:
stop oO5k7bL6_4A, ware TfklV8munxU, pack vHblwEM-ZnQ, guard YSBWvydyx4w, v1 dQXtmXgnb2I, v2 oXeGdcQSgRY, v3 PgfAVpYPYEo, cj1 WmN7Y4gaei8 (Lovepotion);
stand CW-dzbE9n9o (LoveLove); basket q1Ahh4H3-88 (CreamLike); four Yd7hveUmdEI (Miramarvelfamily); shelf o_7J9bOp4Xc (Tonaor Family); melon 9Vw1kb2zH2U (GooGid);
claw LX9v8DrUvQE (OZoneland); five Ap9js0C-jPE; rev SlyN3vU2oMY; post wrOJzgOWG84 (Bright Ent, shows Sung's own post about the 15 million loss); fridge bNaBnEAAAFQ (Bootsayarat Sensan)
News scene (Thairath TV): stamp NEHOo1yE3H4, kan CJllnlPHqQ4. Unrelated to this story; picked because both people admitted it themselves. Do not use covers of people who deny it or have open cases.
khao ktjrulr9fWE (Khaosod, clip of the stop announcement). In the first line the words "Love Potion" and "Lovely Drink" are cut in from 2:52 and 0:34 of the voice, replacing "the page".
