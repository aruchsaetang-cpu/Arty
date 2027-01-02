# QC report (Health)

## Health_Final.mp4
- 1920x1080 h264 High yuv420p 30/1 fps; audio aac 48000 Hz 2 ch 248 kb/s; duration 108.97 s; size 151.5 MB
- loudness integrated -20.4 LUFS, true peak -4.9 dBTP, sample peak -4.889349 dB

- cropdetect (non-black bounds seen over the film): ['1016:204:160:504', '1358:228:160:480', '1358:242:160:466', '1358:250:160:458', '1358:254:160:454', '1920:1080:0:0']

## Health_Final_No_Music.mp4
- 1920x1080 h264 High yuv420p 30/1 fps; audio aac 48000 Hz 2 ch 245 kb/s; duration 108.97 s; size 151.4 MB
- loudness integrated -20.3 LUFS, true peak -5.1 dBTP, sample peak -5.229634 dB

- cropdetect (non-black bounds seen over the film): ['1016:204:160:504', '1358:228:160:480', '1358:242:160:466', '1358:250:160:458', '1358:254:160:454', '1920:1080:0:0']

## Contact sheets
out/qc_sheet_*.png (55 frames, every 2 s, viewed).

## Captions vs Whisper transcript
36 captions. Captions whose words differ from the medium transcript (script/name spelling or other-run evidence, all listed in CAPTION_CHANGES.md): 2

- 44.1s "What if his idea is actually better?" match 0.71: audio: 'his idea(s) actually better' (both runs); 'is' from script/small.en: contraction idea's
- 70.4s "I feel disrespected / when you shout at me." match 0.5: third pass + script; medium 'the respect you've been charging at me', small.en 'when you shouted at me'

- caption start vs speech onset (s, positive = caption after onset): min -0.08 max 0.41 median 0.32; problems: none

## Clicks
19 clicks placed (frame, time, hard cut found in the picture within +-1 frame, gain dB re speech): [(126, 4.2, True, -18.7), (295, 9.833, True, -19.1), (401, 13.367, True, -17.3), (688, 22.933, True, -19.5), (1008, 33.6, True, -18.0), (1121, 37.367, True, -17.8), (1168, 38.933, True, -17.5), (1320, 44.0, True, -17.6), (1393, 46.433, True, -14.5), (1830, 61.0, True, -18.8), (1989, 66.3, True, -17.6), (2080, 69.333, True, -15.7), (2322, 77.4, True, -18.5), (2428, 80.933, True, -16.6), (2548, 84.933, True, -17.7), (2674, 89.133, True, -15.4), (2808, 93.6, True, -21.5), (3071, 102.367, True, -19.6), (3143, 104.767, False, -19.2)]
- click transient is aligned to the cut frame sample by construction (clicks.json, transient offset 87.5 ms into the click). Picture cut spikes found at 18/19; the others are fade/dissolve boundaries (intro fade-out, closing card, outro fade-in).

## Graphics vs captions
Caption band y>=800 px (2-line captions start ~y 850). Graphics boxes entering that band while a caption is on screen: none
