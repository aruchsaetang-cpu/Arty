"""Gatsby: detect every hard cut in the source, and put the user's click (played at 0.5x speed) on each one.
    python3 shorts/gatsby/clicks.py detect    -> cuts.json   (frame-accurate cut list)
    python3 shorts/gatsby/clicks.py sfx       -> audio/click_half.wav, work/clicks_film.wav (48 kHz stereo float, film length)

Cut detection (no cut or transition is ever added; this only finds the user's own edits):
  1. ffmpeg scdet score per frame (kept for reference),
  2. per-frame residual after removing global camera shift (phase correlation on 160x90 grey frames): a hard cut is
     an isolated one-frame spike of that residual, >= RR_MIN times the local median (handheld shake and walking
     people stay below ~2.6; every real splice in this film is >= 3.1),
  3. every candidate and near-miss was checked by eye on contact sheets (work/cuts_*.png, work/pairs*.png).
The click: shorts/aura/audio/sfx/click_user.wav (the user's own recording, see shorts/aura/audio/sfx/CREDITS.md),
resampled 2:1 in float (a plain 50% speed: twice as long, an octave lower), 2 ms / 15 ms fades. Its press transient
(first sample >= 30% of peak, as in shorts/aura/audio.py click_sfx) lands on the first sample of the cut frame.
Level: click RMS over the 60 ms after the transient = local speech RMS - CLICK_DB_BELOW (so it never masks dialogue)."""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "local_refs", "gatsby", "gatsby_src.mov")
WORK = os.path.join(HERE, "work"); os.makedirs(WORK, exist_ok=True)
FPS = 30; SR = 48000; RR_MIN = 3.0; RES_MIN = 3.0
CLICK_DB_BELOW = 16.0
FILM_FRAMES = 4721


def ff(*a):
    return subprocess.run(["nice", "-n", "5", "ffmpeg", "-v", "error", "-threads", "2", *a], capture_output=True, check=True).stdout


def detect():
    W, H = 160, 90
    raw = ff("-i", SRC, "-an", "-vf", f"scale={W}:{H}:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-")
    F = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
    def resid(a, b):
        A = np.fft.fft2(a - a.mean()); B = np.fft.fft2(b - b.mean()); R = A * np.conj(B); R /= np.abs(R) + 1e-6
        r = np.fft.ifft2(R).real; dy, dx = np.unravel_index(r.argmax(), r.shape)
        dy = dy - H if dy > H // 2 else dy; dx = dx - W if dx > W // 2 else dx
        bs = np.roll(np.roll(b, dy, 0), dx, 1); m = 8
        return float(np.abs(a[m:-m, m:-m] - bs[m:-m, m:-m]).mean())
    res = np.zeros(len(F))
    for i in range(1, len(F)): res[i] = resid(F[i], F[i - 1])
    from numpy.lib.stride_tricks import sliding_window_view
    med = np.median(sliding_window_view(np.pad(res, 5, mode="edge"), 11), axis=1); rr = res / (med + 0.5)
    # scdet score (reference only)
    txt = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-i", SRC, "-an", "-vf", "scdet=threshold=0:sc_pass=0,metadata=print:file=-",
                          "-f", "null", "-"], capture_output=True, text=True).stdout
    sc = [float(x) for x in re.findall(r"lavfi.scd.score=([\d.]+)", txt)]
    cuts = []
    for i in range(1, len(F)):
        if rr[i] >= RR_MIN and res[i] >= RES_MIN and res[i] == res[max(1, i - 2):i + 3].max():
            kind = "angle/scene change" if res[i] >= 15 else "jump cut (same set-up)"
            cuts.append(dict(frame=i, time=round(i / FPS, 4), tc=f"{int(i / FPS // 60):02d}:{i / FPS % 60:06.3f}", kind=kind,
                             residual=round(res[i], 2), ratio=round(rr[i], 2), scdet=round(sc[i], 2) if i < len(sc) else None,
                             confidence="high" if res[i] >= 6 else "medium"))
    near = [dict(frame=int(i), ratio=round(rr[i], 2)) for i in np.argsort(-rr)[:60] if 2.0 <= rr[i] < RR_MIN]
    out = dict(source="local_refs/gatsby/gatsby_src.mov", fps=FPS, frames=len(F),
               note="time = start of the first frame of the new shot (frame / 30). Verified by eye on contact sheets. "
                    "'medium' = small single-frame jump in an otherwise static set-up (trimmed take); still a hard splice.",
               cuts=cuts, near_misses_checked=near)
    json.dump(out, open(os.path.join(HERE, "cuts.json"), "w"), indent=1)
    print(len(cuts), "cuts:", [c["frame"] for c in cuts])


def click_half():
    u, sr = sf.read(os.path.join(ROOT, "shorts", "aura", "audio", "sfx", "click_user.wav"), dtype="float64")
    if u.ndim > 1: u = u.mean(1)
    assert sr == SR
    x = resample_poly(u, 2, 1)                # 2x as many samples at the same rate = 50% speed, one octave down
    n = len(x); f_in, f_out = int(0.002 * SR), int(0.015 * SR)
    x[:f_in] *= np.linspace(0, 1, f_in); x[-f_out:] *= np.linspace(1, 0, f_out)
    x = x / np.abs(x).max() * 0.89
    on = int(np.argmax(np.abs(x) >= 0.3 * np.abs(x).max()))   # the press transient
    os.makedirs(os.path.join(HERE, "audio"), exist_ok=True)
    sf.write(os.path.join(HERE, "audio", "click_half.wav"), x.astype(np.float32), SR, subtype="FLOAT")
    return x, on


def film_audio48():
    p = os.path.join(WORK, "film48.wav")
    if not os.path.exists(p):
        ff("-y", "-i", SRC, "-vn", "-af", "aresample=48000:resampler=soxr:precision=28", "-c:a", "pcm_f32le", p)
    return sf.read(p, dtype="float64")[0]


def sfx():
    cuts = json.load(open(os.path.join(HERE, "cuts.json")))["cuts"]
    x, on = click_half(); film = film_audio48(); mono = film.mean(1)
    n = int(round(FILM_FRAMES / FPS * SR)); trk = np.zeros((max(n, len(film)), 2))
    hop = int(0.05 * SR); pw = np.array([np.mean(mono[i:i + hop] ** 2) for i in range(0, len(mono) - hop, hop)]) + 1e-12
    act = pw[pw > np.percentile(pw, 60)]; glob_speech = 10 * np.log10(act.mean())
    t60 = x[on:on + int(0.06 * SR)]; click_rms = 10 * np.log10(np.mean(t60 ** 2))
    placed = []
    for c in cuts:
        t = c["frame"] / FPS; k = int(t / 0.05)
        win = pw[max(0, k - 40):k + 40]; top = np.sort(win)[-max(1, len(win) // 4):]   # loudest quarter of +-2 s = speech
        sp = 10 * np.log10(top.mean())
        sp = max(sp, glob_speech - 6)          # quiet spot: never drop the click to nothing
        g_db = sp - CLICK_DB_BELOW - click_rms; g = 10 ** (g_db / 20)
        i0 = int(round(t * SR)) - on
        L = min(len(x), len(trk) - max(i0, 0))
        trk[max(i0, 0):max(i0, 0) + L] += (x[max(0, -i0):max(0, -i0) + L] * g)[:, None]
        placed.append(dict(frame=c["frame"], time=round(t, 4), sample=int(round(t * SR)), gain_db=round(g_db, 2),
                           local_speech_db=round(sp, 2), click_rms_db=round(click_rms + g_db, 2)))
    trk = trk[:n]
    sf.write(os.path.join(WORK, "clicks_film.wav"), trk.astype(np.float32), SR, subtype="FLOAT")
    json.dump(dict(transient_offset_s=on / SR, click_len_s=len(x) / SR, db_below_speech=CLICK_DB_BELOW, clicks=placed),
              open(os.path.join(HERE, "clicks.json"), "w"), indent=1)
    print(len(placed), "clicks; transient at", round(on / SR, 4), "s into click_half.wav; peak", round(np.abs(trk).max(), 3))


if __name__ == "__main__":
    {"detect": detect, "sfx": sfx}[sys.argv[1] if len(sys.argv) > 1 else "sfx"]()
