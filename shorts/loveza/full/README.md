# Lovely Drink: full edit (13:42)

Hook + body in one timeline. `shots.py` is the edit: every shot, text and sound is tied to a line (or a phrase in a line) of `../script_voice.txt`.

1. `python3 build.py <scratch>`: aligns script to the voice (`al0-2.txt` = speech recogniser output), cuts silence, writes `edl.json`, `data.json`, `sfx.json`, `<scratch>/voice_cut16.wav`.
2. In `<scratch>`: `python3 .../lipsync/make.py .../data.json`: wolf frames with the mouth driven by the voice. Only new or moved cuts are redone.
3. `NM= WOLF= OUT= node render.js frames 0-822.5` (resumable; skips frames that exist). `node render.js stills 60,88` for checks.
4. `python3 mix.py voice.wav sfx_dir out.wav`, then ffmpeg frames + wav.

Files: `flat2.js` 2D scenes, `d3.js` 3D scenes, `lip.js` the real Love Potion Buddy lip oil in 3D.

## Rules from the channel owner
- Never use a wolf shot where the wolf does not talk: 03_shush and 05_thinking are out. No fist (04) or arms wide (06).
- Usable talking ranges (s): 01 .5-8.8 (goodbye only), 02 3.45-6.9, 07 .5-9.3 (counting), 08 .5-7.6 (speaking to the viewer), 09 .5-9.3, 10 .9-6.2.
- When a person's name is spoken, show that person's picture.
- Cuts use the owner's own click (`shorts/aura/audio/sfx/click_user.wav`); other sounds only where they suit the picture.
- Invented numbers carry the "ตัวเลขสมมติ" tag. Loss figures: 15 M from the owner's post, 35 M from Brand Inside.

## Picture sources added here (YouTube covers)
buddy 3l72OjPyKbA (Miramarvelfamily), cancel abZ_UfWiELU + cans wQwABHGznGU (Lovepotion), so YFxcWJK1vRw (4 MILLION), hold2 G_CnXEP4rN0 (Lovepotion), lipbox vz4pvVPoyTg (waenannikar), gloss ydb7EHa9Rxc (Lovepotion; the source is mirrored, flip it so the label reads). The rest are listed in `../hook/README.md`. Media stays out of git.

## Screen share
Reference โก๊ะตี๋ clip (first 70 s only, from a vidIQ viewing report): host 49, real pictures 40, 2D 6, title 6 %. The rest of that clip and the two newer reference channels are not measured.
This edit: host 48, real pictures 21, 2D 21, 3D 11 %. Host carries opinion, warnings and reasons; graphics only where a number or a process must be seen; host returns at least every 20 s or so.

## References
ควายหนีนา: talking host, few pictures. สาขาสุดท้าย (business post-mortems): numbered reasons, a card per part, clear label on every assumed or self-calculated number, chapters and sources in the description.

Next clip asked for: why SKA หมูกะทะ closed. Write it from primary sources, not from another channel's script.
