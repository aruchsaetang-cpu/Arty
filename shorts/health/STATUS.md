# Health video — status

Updated by the Health agent. Newest on top.

## Now
- Light mode (Gatsby has priority today): no Blender / Chromium / long encodes until `shorts/gatsby/out/Gatsby_Funeral_Final.mp4` exists.
- Done: all 19 raw clips downloaded, sizes verified (`local_refs/health/raw/`, git-ignored).
- Running: `tools/inspect.py` (ffprobe, wavs, 10 fps proxies, contact sheets) at nice 19.
- Next: Whisper (medium, nice 19, 2 threads) -> match to script -> EDL.json + EDIT_DECISIONS.md.

## Facts so far
- Clips: iPhone 17, 3840x2160 landscape (no rotation), HEVC 10-bit HLG / Dolby Vision 8.4, ~60 fps (VFR ~59.9), AAC stereo + 4-ch spatial track.
- HDR -> SDR: zscale linear (npl 203) + mobius tonemap -> bt709 (looked most natural of 3 tested).
- `small.mp4` (2.4 s, 1280x720, black) = a rough title-card draft: "Being right doesn't mean you always right" / "Ego vs Empathy". Not a usable intro.
- Missing clip numbers (not in Drive folder): 8373, 8376, 8378, 8382, 8384, 8385, 8389, 8390, 8393, 8394, 8398, 8400, 8402.
