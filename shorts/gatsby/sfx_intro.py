"""Sound for the GATSBY FUNERAL intro = the reference video's own audio, aligned to the title hit (main()).
The synth helpers below are used by sfx_outro.py (48 kHz stereo).
  python3 shorts/gatsby/sfx_intro.py  -> shorts/gatsby/out/intro.wav
Sync (frames, 30 fps, see timing.py): sub rise in the black -> BOOM on HIT (title cut-in) ->
whoosh ZOOM0..LAND (zoom-out) -> soft impact + shimmer tail on LAND -> fade to silence by FADE1."""
import os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from timing import INTRO, t

SR = 48000
rng = np.random.default_rng(3)


def lp(x, fc, order=4): return sosfilt(butter(order, fc, "low", fs=SR, output="sos"), x)
def hp(x, fc, order=4): return sosfilt(butter(order, fc, "high", fs=SR, output="sos"), x)
def bp(x, lo, hi, order=2): return sosfilt(butter(order, [lo, hi], "band", fs=SR, output="sos"), x)


def place(buf, sig, t0, pan=0.0):
    i = int(round(t0 * SR)); n = min(len(sig), buf.shape[0] - i)
    if n <= 0: return
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    if sig.ndim == 1:
        buf[i:i + n, 0] += sig[:n] * l * 1.414; buf[i:i + n, 1] += sig[:n] * r * 1.414
    else:
        buf[i:i + n] += sig[:n]


def reverb_ir(sec=2.5, decay=2.2, bright=4000):
    n = int(sec * SR); tt = np.arange(n) / SR
    ir = np.stack([lp(rng.normal(0, 1, n), bright) * np.exp(-tt * 6.9 / decay) for _ in range(2)], 1)
    ir[:int(0.012 * SR)] = 0
    return ir / np.sqrt((ir ** 2).sum(0))


def reverb(sig, ir, wet=0.35):
    st = np.stack([sig, sig], 1) if sig.ndim == 1 else sig
    w = np.stack([fftconvolve(st[:, c], ir[:, c])[:len(st)] for c in range(2)], 1)
    return st * (1 - wet) + w * wet


def boom(dur=2.4, f0=62, f1=30, amp=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-tt * 5)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-tt * 1.9) * (1 - np.exp(-tt * 400))
    sub = np.sin(ph * 0.5) * np.exp(-tt * 1.2) * 0.5 * (1 - np.exp(-tt * 200))
    crack = lp(rng.normal(0, 1, n), 2500) * np.exp(-tt * 28) * 0.55
    thump = lp(rng.normal(0, 1, n), 180) * np.exp(-tt * 9) * 1.2
    return np.tanh((body + sub + crack + thump) * 1.3) * amp


def whoosh(dur, peak_at, f_hi=6000, f_lo=300, amp=0.6):
    n = int(dur * SR); tt = np.arange(n) / SR; x = tt / dur
    noise = rng.normal(0, 1, n)
    out = np.zeros(n); seg = 1024
    for i in range(0, n, seg):   # time-varying band (sweep high -> low)
        fc = f_hi * (f_lo / f_hi) ** min(1, x[i] / 0.9)
        out[i:i + seg] = bp(noise[max(0, i - 4096):i + seg], fc * 0.6, min(fc * 1.6, SR / 2 - 100))[-len(out[i:i + seg]):]
    env = np.where(tt < peak_at, (tt / peak_at) ** 1.5, np.exp(-(tt - peak_at) * 5.0))
    return out * env * amp


def shimmer(dur=3.0, amp=0.18, base=880.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = np.zeros(n)
    for k, (m, a) in enumerate([(1, 1), (2.76, 0.6), (5.4, 0.45), (8.93, 0.3), (1.5, 0.5), (3.01, 0.35)]):
        s += a * np.sin(2 * np.pi * base * m * tt + rng.uniform(0, 6)) * np.exp(-tt * (1.2 + 0.4 * k))
    s *= (1 + 0.25 * np.sin(2 * np.pi * 6.5 * tt)) * (1 - np.exp(-tt * 60))
    air = hp(rng.normal(0, 1, n), 6000) * np.exp(-tt * 2.0) * 0.25
    return (s / 3 + air) * amp


def write(path, buf):
    peak = np.abs(buf).max(); target = 10 ** (-1.5 / 20)
    buf = buf * (target / peak)
    pcm = (np.clip(buf, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print("wrote", path, f"{len(buf) / SR:.3f}s peak -1.5 dBFS")


REF = os.path.join(HERE, "..", "..", "local_refs", "gatsby", "ref.mp4")   # user's reference (local only)
REF_HIT = 0.636     # measured: strongest low-band onset of the reference sound (spectral flux, 5 ms hop)
REF_PRE = 0.326     # measured: earlier transient (the reference's cut to black)


def load_ref():
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", REF, "-vn", "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def main():
    """The intro uses the reference video's own sound (user request), placed unchanged (no speed/pitch change)
    so its main hit lands on the title cut-in frame HIT; picture timing was retimed to the sound."""
    T = INTRO
    buf = np.zeros((int(round(T["N"] / 30 * SR)), 2))
    ref = load_ref()
    off = t(T["HIT"]) - REF_HIT                      # 1.200 - 0.636 = 0.564 s
    n = len(ref); tt = np.arange(n) / SR
    env = np.clip(tt / 0.02, 0, 1) * np.clip((tt[-1] - tt) / 0.40, 0, 1) ** 1.5   # 20 ms in, 0.4 s tail fade
    place(buf, ref * env[:, None], off)
    print(f"ref placed at {off:.3f}s: hit {off + REF_HIT:.3f}s = frame {(off + REF_HIT) * 30 + 1:.2f}, "
          f"ends {off + n / SR:.3f}s = frame {(off + n / SR) * 30 + 1:.1f}")
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    pcm = (np.clip(buf, -1, 1) * 32767).astype(np.int16)     # gain unchanged (ref peak is about -5.5 dBFS)
    import wave
    with wave.open(os.path.join(HERE, "out", "intro.wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print("peak dBFS", round(20 * np.log10(np.abs(buf).max()), 2))


if __name__ == "__main__":
    main()
