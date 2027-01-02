# QC report: Gatsby_Funeral_Final.mp4

## Format

- PASS: video 1920x1080 30/1 yuv420p H.264 High, 5021 frames
- PASS: audio AAC 48000 Hz 247 kb/s
- PASS: duration 167.367 s = intro 4.300 + film 157.367 (4721 frames) + outro 5.700
- PASS: size 163.8 MB

## (a) Film part identical to source

- PASS: PSNR final vs scaled source on 24 random film frames (top 70%, 640x360): min 44.8 dB, mean 46.4 dB
- PASS: first film frame = source frame 0 and last = source frame 4720 (no trim): mse 0.7 / 2.2
- PASS: dialogue correlation final vs source audio (48 kHz) 0.9992; AAC alignment lag 0.0 ms; film audio length 157.367 s = video

## (b) A click on every cut

- PASS: 30 cuts, 30 clicks found; click transient vs cut frame time: max |error| 0.00 ms (1 frame = 33.3 ms), mean 0.00 ms
- INFO: click RMS (60 ms after transient) vs local speech RMS: -16.0 to -16.0 dB

## (c)/(d) Subtitles

- PASS: 41 cues: none start more than 60 ms before the first spoken word (0 bad)
- PASS: none stay longer than last word + 0.25 s (or the 0.9 s minimum) (0 bad)
- PASS: no overlapping cues (0)
- PASS: all cues <= 2 lines and inside the 1680 px safe width (widest line 1383 px)
- PASS: every transcript word is in a cue or in a removed (unverified) caption: 259 shown + 27 removed = 286; 7 unverified captions removed (CAPTION_CHANGES.md)
- PASS: cropdetect on the film part: ['1920:1080:0:0'] (no black borders)

## (e) Loudness / peaks

- PASS: true peak -1.70 dBTP (< -1), integrated -26.7 LUFS (film dialogue untouched: -26.2 LUFS)
- INFO: intro/outro gain {'intro': -6.699999999999999, 'outro': -3.599999999999998}; peak sample 0.821

## (f) Contact sheets (viewed)

- /home/user/Arty/shorts/gatsby/work/qc_joins.png
- /home/user/Arty/shorts/gatsby/work/qc_intro_outro.png
- /home/user/Arty/shorts/gatsby/work/qc_subs.png
- /home/user/Arty/shorts/gatsby/work/qc_cuts.png

**Overall: PASS**
