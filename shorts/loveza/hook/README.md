# Lovely Drink hook (0-55 s)

Real footage first. The wolf host is the face of the channel: he opens the video and returns at every key line (7 times in the hook). 3D only where the product must be shown or explained.

- `cuts.json` - edit list: [clip, in-point, start, end, speed]. Negative speed = reversed.
- `extract.py <footage dir> <frames dir>` - cuts 24 fps frames.
- `render.js video out.mp4 mix.wav` - renders (env `NM`, `WOLF` = frames dir, `OUT`). `ONLY=0-4,18-20` re-renders just those seconds. `stills 1,2,3` for a check.
- `mix.py voice.wav sfx_dir out.wav` - voice + sound effects.
- `bottle.js` - 3D bottle, 5 flavours, measured from photos of the real one. `lineup.html` = test page.
  Fonts are close matches, back-side art and cap sticker are simplified, small side text is a stand-in.

Media is not in git (repo is public).

## Footage credits (Pexels)
| clip | link |
|---|---|
| man1 | https://www.pexels.com/video/34535507/ |
| jar_kid | https://www.pexels.com/video/7118320/ |
| shop_welcome | https://www.pexels.com/video/4517354/ |
| scroll1 | https://www.pexels.com/video/10374917/ |
| crowd1 | https://www.pexels.com/video/3941289/ |
| lip1 | https://www.pexels.com/video/7290884/ |
| cash1 | https://www.pexels.com/video/8479058/ |
| confetti | https://www.pexels.com/video/3792293/ |
| aisle1 | https://www.pexels.com/video/29846453/ |
| bill | https://www.pexels.com/video/5103988/ |
| line2 | https://www.pexels.com/video/10416677/ |
| aisle2 | https://www.pexels.com/video/40793113/ |
| bkkstore | https://www.pexels.com/video/28671131/ |
| closed2 | https://www.pexels.com/video/5404704/ |
| fall | https://www.pexels.com/video/855197/ |
| news2 | https://www.pexels.com/video/40178980/ |
| caps1 | https://www.pexels.com/video/10416701/ |

Sound effects: vidIQ library.

## Real-event stills (credited on screen, not licensed: commentary use, owner may object)
- PHOTO1 youtube vHblwEM-ZnQ, PHOTO2 youtube oO5k7bL6_4A (Lovepotion)
- PHOTO3 youtube bNaBnEAAAFQ (Bootsayarat Sensan)
