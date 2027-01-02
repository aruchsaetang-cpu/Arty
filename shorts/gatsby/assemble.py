"""Gatsby Funeral final assembly.   python3 shorts/gatsby/assemble.py [--placeholder] [--preset slow]
Timeline: out/intro.mp4 + main film + out/outro.mp4 -> out/Gatsby_Funeral_Final.mp4 (1920x1080, 30 fps, H.264 High, AAC 256k 48 kHz).

Main film: local_refs/gatsby/gatsby_src.mov, every frame kept (4721 frames, no trim, no crop, no borders),
  scaled 1280x720 -> 1920x1080 with lanczos + very mild unsharp, subtitles (subs.ass, Aura style, fonts/) burned in,
  the 0.5x click track (work/clicks_film.wav from clicks.py) mixed onto the untouched dialogue (resampled 44.1 -> 48 kHz, soxr).
Joins: a short dip through black made only from intro/outro frames (intro fades to black over its last 0.4 s,
  outro fades up from black over its first 0.4 s); the film's own frames are never faded, overlapped or trimmed.
  Audio: intro fades out / outro fades in over the same 0.4 s; the film's dialogue gets only 5 ms edge fades (no pop).
Intro/outro audio is level-matched (gain only) to FILM_LUFS + SFX_OVER_FILM_DB; true peak is checked by qc.py.
Steps: the film part is encoded once (work/film_part.mp4), intro/outro are encoded with identical x264 settings,
  the three video streams are joined by stream copy (concat demuxer), the full 48 kHz mix is encoded once.
--placeholder: build black intro (4.5 s) / outro (5.5 s) with silence to verify the pipeline before the real files exist."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "local_refs", "gatsby", "gatsby_src.mov")
OUT = os.path.join(HERE, "out"); WORK = os.path.join(HERE, "work")
SR = 48000; FPS = 30; DIP = 0.4; SFX_OVER_FILM_DB = 3.0; TRIM_DB = -0.7
PH = "--placeholder" in sys.argv
PRESET = sys.argv[sys.argv.index("--preset") + 1] if "--preset" in sys.argv else "slow"
X264 = ["-c:v", "libx264", "-profile:v", "high", "-preset", PRESET, "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-x264-params", "keyint=60:min-keyint=1", "-video_track_timescale", "15360", "-threads", "3"]
FINAL = os.path.join(OUT, "Gatsby_Funeral_Final_PLACEHOLDER.mp4" if PH else "Gatsby_Funeral_Final.mp4")


def run(*a, cap=False):
    print("+", " ".join(a)[:300], flush=True)
    return subprocess.run(["nice", "-n", "3", *a], check=True, capture_output=cap, text=True)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def lufs(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


def has_audio(p):
    return bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", p],
                               capture_output=True, text=True).stdout.strip())


def bookend(name, d_default):
    """intro/outro path (real or placeholder)."""
    if PH:
        p = os.path.join(WORK, f"ph_{name}.mp4")
        run("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s=1920x1080:r={FPS}:d={d_default}",
            "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-t", str(d_default), "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-shortest", p)
        return p
    return os.path.join(OUT, f"{name}.mp4")


def film_part():
    p = os.path.join(WORK, f"film_part_{PRESET}.mp4")
    subs = os.path.join(HERE, "subs.ass"); fonts = os.path.join(HERE, "fonts")
    import hashlib
    key = hashlib.sha1((open(subs, "rb").read().hex() + PRESET + "lanczos-unsharp0.25").encode()).hexdigest()
    if os.path.exists(p) and os.path.exists(p + ".key") and open(p + ".key").read() == key:
        return p      # the film part only changes when the subtitles change: reuse it
    vf = ("scale=1920:1080:flags=lanczos+accurate_rnd+full_chroma_int,unsharp=5:5:0.25:5:5:0.0,setsar=1,"
          f"ass={subs}:fontsdir={fonts},format=yuv420p")
    run("ffmpeg", "-v", "error", "-stats_period", "10", "-y", "-i", SRC, "-an", "-vf", vf, *X264, p + ".tmp.mp4")
    os.replace(p + ".tmp.mp4", p); open(p + ".key", "w").write(key)
    return p


def bookend_video(src, name, fade_out):
    d = dur(src); p = os.path.join(WORK, f"{name}_v.mp4")
    fade = f"fade=t=out:st={d - DIP:.3f}:d={DIP}" if fade_out else f"fade=t=in:st=0:d={DIP}"
    vf = (f"fps={FPS},scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,"
          f"setsar=1,{fade},format=yuv420p")
    run("ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", vf, *X264, p)
    return p


def bookend_audio(src, n, fade_out, gain_db):
    if has_audio(src):
        b = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vn", "-ac", "2", "-af", f"aresample={SR}:resampler=soxr", "-f", "f32le", "-"],
                           capture_output=True, check=True).stdout
        a = np.frombuffer(b, np.float32).reshape(-1, 2).astype(np.float64)
    else:
        a = np.zeros((n, 2))
    a = np.pad(a, ((0, max(0, n - len(a))), (0, 0)))[:n] * 10 ** (gain_db / 20)
    k = int(DIP * SR); ramp = np.linspace(1, 0, k)[:, None]
    if fade_out: a[-k:] *= ramp
    else: a[:k] *= ramp[::-1]
    return a


def main():
    os.makedirs(OUT, exist_ok=True)
    intro, outro = bookend("intro", 4.5), bookend("outro", 5.5)
    for p in (intro, outro):
        assert os.path.exists(p), p
    fv = film_part()
    iv, ov = bookend_video(intro, "intro", True), bookend_video(outro, "outro", False)
    ni, nf, no = (int(round(dur(x) * FPS)) for x in (iv, fv, ov))
    assert nf == 4721, nf
    # ---- audio: intro | film dialogue + clicks | outro, all 48 kHz float
    film = sf.read(os.path.join(WORK, "film48.wav"), dtype="float64")[0]
    clicks = sf.read(os.path.join(WORK, "clicks_film.wav"), dtype="float64")[0]
    nF = nf * SR // FPS
    film = np.pad(film, ((0, max(0, nF - len(film))), (0, 0)))[:nF]
    e = int(0.005 * SR); film[:e] *= np.linspace(0, 1, e)[:, None]; film[-e:] *= np.linspace(1, 0, e)[:, None]
    film_mix = film + np.pad(clicks, ((0, max(0, nF - len(clicks))), (0, 0)))[:nF]
    f_lufs = lufs(os.path.join(WORK, "film48.wav"))
    gains = {}
    for nm, p in (("intro", intro), ("outro", outro)):
        gains[nm] = (f_lufs + SFX_OVER_FILM_DB - lufs(p)) if has_audio(p) and not PH else 0.0
    A = np.concatenate([bookend_audio(intro, ni * SR // FPS, True, gains["intro"]), film_mix,
                        bookend_audio(outro, no * SR // FPS, False, gains["outro"])])
    # the source dialogue itself already peaks at -1.0 dBTP; one global -0.7 dB trim keeps the AAC file under -1 dBTP
    # (inaudible level change, no limiter, no compression: the film's dynamics stay as recorded)
    A *= 10 ** (TRIM_DB / 20); pk = np.abs(A).max()
    mixp = os.path.join(WORK, "final_mix.wav"); sf.write(mixp, A.astype(np.float32), SR, subtype="FLOAT")
    lst = os.path.join(WORK, "concat.txt")
    open(lst, "w").write("".join(f"file '{x}'\n" for x in (iv, fv, ov)))
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", mixp, "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-movflags", "+faststart", "-shortest", FINAL)
    info = dict(final=FINAL, intro_src=intro, outro_src=outro, intro_frames=ni, film_frames=nf, outro_frames=no,
                film_start_s=ni / FPS, film_end_s=(ni + nf) / FPS, total_s=(ni + nf + no) / FPS, film_lufs=f_lufs,
                gain_db=gains, global_trim_db=TRIM_DB, preset=PRESET, peak=float(pk), placeholder=PH)
    json.dump(info, open(os.path.join(WORK, "assemble_placeholder.json" if PH else "assemble.json"), "w"), indent=1)
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
