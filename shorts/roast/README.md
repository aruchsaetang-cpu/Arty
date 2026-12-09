# Roast: cinematic light + colour grade

Originals (`local_refs/roast/raw/IMG_*.MOV`) are read only. They are iPhone HLG HDR (HEVC 10-bit, bt2020 / arib-std-b67), not H.264.
They are converted to SDR bt709 (ffmpeg zscale + mobius tone map), graded in float, encoded H.264 High yuv420p crf 15, 1920x1080 30 fps. Audio is stream-copied untouched.

    python3 grade.py prep      # per-clip analysis + closed-loop calibration -> local_refs/roast/graded/params.json
    python3 grade.py render    # all clips (NPROC=4), -> graded/IMG_xxxx_graded.mp4
    python3 grade.py preview   # hard-cut preview, script order (3432 excluded)
    python3 qc.py              # qc/*.png, qc/metrics.json, QC_REPORT.md

Needs `pip install mediapipe opencv-python-headless`, `apt install libegl1`, and the two tflite models (face.tflite blaze_face_short_range, selfie.tflite selfie_segmenter) in local_refs/roast/.

Per clip (calibrated on real `process()` output, constants over the whole clip, so no pumping):
- white balance from bright low-sat pixels (shirts/walls), capped +-12 %
- global exposure + subject "key" lift (tone-weighted, so shirts do not clip): face luma -> 0.60, frame mean -> ~0.62
- skin tint gain (applied through a skin map) pulls face a*/b* to a common target; masked faces are measured on the forehead
Per frame (temporally smoothed masks / face box): soft key ellipse on the window side, shadow fill, highlight/shadow recovery on a blurred base, background darken + desaturate + vignette (selfie segmentation), faint warm rim, filmic curve (floor 3.5 %, shoulder, ceil 98.5 %), vibrance with skin protection, warm highlights / cool shadows, subtle window bloom. No grain.
