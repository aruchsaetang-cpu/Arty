# Clip 4 idea: ร้านเกลือ TCG

Card shop of the YouTuber กายหงิด. Only search extracts and video covers were read so far; the episodes have not been watched.

## Found
- บริษัท เกลือ ทีซีจี จำกัด registered 16 July 2569, 1,000,000 baht, Nonthaburi: https://www.dataforthai.com/company/0125569026940/
- Series "ร้านเกลือ TCG ในชีวิตจริง": YM4ZSiVY1QE (first), 2wdIhR38F8I (2, "ห้ามขาย!"), tfZwvVl8Y8M (3), NZImGB4O-X4 (4, cover says "เดี๋ยวเจ๊ง"), jVV1Wg0m5MA (5, the wall for a new card shop), GYYsTZEcLW4 (6, "ไล่ออก!"). Visit by another channel: t6upwnWggPw.
- Prices of some new Pokémon cards fell abroad: https://www.wargamer.com/pokemon-trading-card-game/phantasmal-flames-fall-price-dropping

## The owner's own words
The channel owner reports that กายหงิด said it "loses money no matter what" (ยังไงก็ขาดทุน). Clip and minute not found yet by search: get the link, hear the full sentence, and check whether it was about the whole shop, one product or a joke. Quote it as his words, with the clip credited; do not turn it into "the shop is closing".

## Not found
Any other source with the shop's sales, losses or a closing date.

## Script
`script_voice.txt`, first draft. Title: ทำไมเกลือ TCG ยังไงก็ขาดทุน. One box of cards goes through five gates: buy, shelf, open, table, camera.
Assumed numbers (tag on screen: ตัวเลขสมมติ): box 1,700 in / 2,000 out, 6,000 a day to run (20 boxes), leftover box 1,500, opened box worth 900 (minus 800), 4 friends x 15 baht, one clip 20,000 (about 67 boxes).
Opinion, not fact: the shop as a studio, the wall, the three fixes.
Must be checked before the voice is recorded: the opening quote (clip and full sentence); that the first episode says the shop comes from the card shop computer game (now read from its title only); EP.4 and EP.5 content (titles and covers only).

Second draft (longer, about 11 minutes): the owner says the shop already runs tournaments, so that is no longer a suggestion; the second fix is now a teaching table for fans who cannot play. More assumed numbers: 300 boxes on the shelf (510,000), 200 drop each (60,000 = 10 days), a Saturday with 40 visitors (12 photo, 14 play, 6 look, 8 buy: 2 boxes 600 + 6 x 60 = 960), tournament 16 x 100 minus 1,000 prizes = 600, month 180,000 = 9 clips, single card 500 to 700.

## Third draft: the owner's own numbers (transcripts of episodes 1, 4 and 5, read 29 Dec 2569)
Replaces most assumed numbers. Episode 1 (YM4ZSiVY1QE): card shop game finished 100% (0:17); opens 27 September, closed Mondays, Little Walk Ramkhamhaeng (1:44); "ยังไงก็รอดยาก" (5:39); 2 million baht to build without stock, rent 60-70,000, staff and power near 100,000, about 150,000 a month (5:55 to 6:11); pays about 100,000 a month to have a place to play, fine while main income holds (6:29); teaches players free (7:05, 24:38); 32 seats (5:20); channel has made nine figures (22:43); wants to buy cards from customers, not yet (26:30); wants to show profit and loss, a game-like profit is "impossible" (27:03); turned investors down (28:24).
Episode 5 (jVV1Wg0m5MA, 27 Oct, 1.06 M views): first day 382,000, then about 30,000 a day, 760,000 in about half a month (1:26 to 1:57); buys resale, may get 50 of 1,000 ordered (4:41 to 5:46); opened a box, "ขายหมดก็ขาดทุนแล้ว" (7:24); box sold 5,500, no profit (20:07); tournament 32 x 1,300 = 41,600, about 3-4,000 left (35:47 to 36:18).
The exact words "ยังไงก็ขาดทุน" are NOT in these three; script quotes "ยังไงก็รอดยาก". Nothing read after episode 5.
Our sums: 150,000 / 26 days = 5,770 a day; 30,000 x 15% (assumed margin) = 4,500; 150,000 / 20,000 (assumed) = 7.5 clips. Membership 300 x 100 is our idea, not checked against the shop.
Voice: the owner's first recording is draft 2; only the new lines need recording.
Voice check: draft 2 recording (12:05) contains every line in order; 13 lines scored low, 12 of them only because numbers come back as digits or the words are very short.

## Real boxes and cards (asked for by the owner)
`edit/cards.py` cuts them out: the Pokémon 30th box from the cover of episode 4, One Piece boxes and cards from en.onepiece-cardgame.com (their SAMPLE mark is kept), Pokémon cards from Pexels photos. The pictures stay outside git. The box price in the clip is assumed, not that box's real price, so the tag stays on screen.
Pokémon cards are now the 30th set (M6a, each has the 30 mark) from www.pokemon-card.com; One Piece uses OP-13. The 3D shop: front from the cover of episode 1, room from five screenshots of episode 15 (cabinets and screens left, counter and box shelves back left, tiled wall with six windows back right, oak and black tables); sizes are our guess. Seats: 32 at opening (episode 1), 64 now (title of episode 15). The voice says 32, the caption adds 64.

## Style v6 (asked for: like the shop owner's own videos, no wolf)
- No wolf. Its place is taken by `K` sticker cards (`sticker` in `edit/flat.js`, one sticker per text, `i=` in `shots.py`) and by more real pictures.
- Fonts: Mali 700 (`M`, big words, white or yellow with a thick black edge, slam in) and Itim (`K`, drawn scenes). Stickers: Fluent Emoji 3D (MIT), `edit/st/`.
- A new view about every 2-3 s: `build.py` puts inner cuts (`cut`) into long shots, `frames()` in `main.js` goes close on what has just appeared.
- Sounds: `STORY` in `shots.py`, placed by hand on the exact picture change (22 a minute, 66 kinds). No pop, no sound of things put on a table.
- One real picture per shot, never twice. Mostly related footage; a few stock clips where the line names an everyday thing.
- `real_footage_wanted.txt` lists the moments to record from the owner's episodes.

## Style v7 (asked for: show, never a quiet gap, 3D to explain)
- `build.py`: pauses in the voice cut to 0.05-0.2 s. `V` shots play the owner's screen recordings (`v` = recording, first, last frame; kept outside git), no frame used twice.
- `d3x.js`: every explanation is a 3D scene (`3Dx...`): props with an entrance time, camera stops pulled back until every sign is in the picture.
- `SRC` in `main.js`: every number says whether it is assumed or which episode it is from. The voice promises this tag, so a new scene with numbers needs an entry.

## Fact check (29 Dec 2569)
Episodes 1, 4, 5 read in full, 6 watched by a video-analysis tool. Not reached: 2, 3, 7 to 15. All owner numbers in the script match. Episode 6 (GYYsTZEcLW4, 20:41): 23 Oct sold 89,759, other days average about 40,000, not 30,000; at the assumed 15% that is about break-even, so the clip shows it on screen. 28:57: "โอกาสรอดของร้านเกลือ TCG ต่ำมาก". 07:47: a 32-person tournament took 16,000 but gave away more than it earned. "ยังไงก็รอดยาก" (ep. 1, 5:39) is about shops for playing cards in general; right after it he says viewers need not worry that he will go bust.

## Sound and effect rules (owner feedback on v7, measured on the 23 reference recordings)
- Loudness: v7 (loudest effects 8 dB over the voice) hurt, v8 (6 dB under) was too quiet; now `-3.5` in `build.py`, in between. `mix.py` levels every sound by ear-weighted loudness and softens the highs.
- EVERY text and 3D sign that appears has a sound (`build.py` prints the ones without). Plain texts: click, swoosh or camera shutter, repeating them is fine. Story moments: a sound that acts out the line.
- A sound starts on the cut, text or sign it belongs to and stops with the shot.
- Texts stay about 1.9 s where the shot allows it (`early` in `build.py`).
- Drawn effects on punch lines only: `FX` in `shots.py` (gloom lines, focus lines, shake, step closer).
- The person in the opening quote stays secret until "เจ้าของร้าน": black figure (`who` in `flat.js`, cut out of the next shot) and then the `reveal` effect.
- Picture quality: real footage and pictures are cleaned and sharpened before drawing (soft clips more, clear ones less). Prefer video over YouTube covers: the covers are the softest pictures. AI upscalers were tested on the footage and changed nothing.
- Send the film part by part for checking, then the whole.
- No phone record beeps (st_rec) and no footage with the phone's control panel in it: always look at the last pictures of each recording piece, that is where the panel slides in.
- Lone clicks in the voice recording are turned down in the voice file before mixing.
- Owner reveal: the black figure stands in the real shop picture, the same one the reveal starts on, never on a drawn background.
- The five gates are double doors: they open when the box comes, each with a door sound; the last "?" door stays shut.
- The user checks the first 3 minutes before the next part is made.
- Cash register sound `kaching` only at key money moments (about one or two a minute: rich!, 2,000,000, 382,000, 510,000), never on every amount.

## Look and music (owner feedback on v9c: more professional, no red and black, a soundtrack, a few everyday clips)
- Colours come from the shop: jersey blue, sign yellow, cream. `STUDIO` in `flat.js` gives each chapter one calm light for its 2D and 3D scenes. No rays, no rainbow, no rain lines.
- Chapter card (`S.title`): real shop picture out of focus in blue, yellow tag, white title, five gates with the box at the current one. Leave room above and below the words, Thai vowels were cut off once.
- Texts: thinner black edge and a soft shadow.
- Stock clips are recordings `b01`-`b04` (Pexels, credited on screen): sign turned to OPEN, cash out of a wallet, cash machine, fridge. Only where the line names the thing.
- Music: `music.py` lays whole calm songs by Kevin MacLeod (guitar bossa, lounge, soft soul; CC BY 4.0, must be credited) under the story: PLAN names what happens and its song (serious strings that slowly rise through the hook, then calm cello and piano; mystery, game, costs, big day, loss, sleepy shelf). One calm guitar song everywhere was "boring". The user found computer-made tunes boring, fast funk not chill, and short repeated loops "too AI". `mix.py` puts it 12.9 dB under the voice, both measured above 350 Hz: tablets play no bass, and measured with bass the music was far too quiet there, lower under effects. It stops on `HOLE` shots, just before a punch line.
- Order: `build.py`, `music.py <scratch>/klm/music.wav <scratch>/mus3`, `mix.py voice sounds out music`.
- The user hates the calculator (`st_calc`) and paper crumple (`crumple`) sounds of the calendar scene: never use them. Number scenes get only a plain click or swoosh.
- One sign or text = one clean sound. `build.py` prints two sounds closer than 0.6 s in one shot; a sound stops when the next one starts. No sounds with many hits inside (`marker`).
- The user listens on a tablet: `impact-bass-1` is inaudible there, never use it as the only sound of a sign. `mix.py` counts bass little when it sets the level.
- `bloop_user` (soft swoosh and a small bloop, sent by the user from the main reference) is the sound of the 3D number signs; the bloop lands on the sign.

## Number and explaining scenes: flat collage (`cut2.js`), like the main reference
- The user wants real video used flat plus 2D animation, not 3D blocks. Real things cut out of real footage (staff, shop front, noodles, coin piles, card boxes) drop, pop and slide in on a clean light studio; real video plays inside frames and behind the five doors; arrows, rings and crosses are drawn like a marker; labels are solid bars with a small white bar on top.
- Coin piles are to scale with the numbers. Do not leave half the picture empty: start with the thing big in the middle, move it aside when the next one comes.
- `has()` says which scenes are done this way; the others still use the 3D version until their part is made.
- Cut-outs: npm `@imgly/background-removal-node` on a crop of one frame, pictures in <wolf>/kluea/cu (outside git). Coins: Pexels 8661806 (Adrian Frentescu), 30804767 (Just For Music And Film).
- One text or sign = one sound, enforced in `build.py`: no crowd noise, cheer or camera click next to a text that already has its own sound. No deflating balloon, falling game tone or trombone under numbers; the soft bloop is the number sound.
- Joke sounds are banned in `build.py` (balloon, trombone, groan, falling or jumping game tones, boing, cow, snore, sneaky): the user hears them as strange. Use the soft bloop, swoosh, click, shutter, stamp, bell, cash.
- Main sounds (owner's choice): only their own bloop, swoosh, click and camera shutter, set at the end of the sound plan in `build.py` whatever STORY names; plus the cash register at key money moments and the doors. No stings, gasps or bells.
- On screen the word is written สมมุติ (owner's choice, as spoken). Voice anchors in `shots.py` keep the script's spelling.
- Intro music (0 to the first title) is evened out in `music.py` (RISE): one smooth rise, no hits, no stop. A big music hit on the same moment as a camera sound was "too hard". Check that music rises under ~3 dB at each sound effect.
- 3:03 to 6:14 is flat too (`cut2.js`: ten, fade, days, still, want, order, buyon, resale, queue, choice, open, tables, four, full, drawer, kick, tour, much, versus, lift, why). Real people are never shown as made-up customers; those are plain drawn figures (`man`). Label bars grow when Thai marks stand high.

## Short (`short/`, about 24 s, 1080x1920)
- Same standard as `shorts/ska/short2`: one subtitle, word by word, in the middle; one picture fills the whole screen (`shots.json` + `prep.py`), never two halves; no labels; one serious song (Rynos Theme); black figure in the hook, owner revealed on the second line; ending held back.
- `build.py` holds the word times of the owner's voice file and shortens its long silences (`CUTS`). Render with `../../ska/short/render.js`, `DIR=../kluea/short`.
- The last scene: the owner's cover of the full clip on top, the channel (ARTY CLIPS) and a follow button that a pointer clicks below. No other pictures.
- Files over about 300 MB may not open in the app: send the long film in parts of about 140 MB.
