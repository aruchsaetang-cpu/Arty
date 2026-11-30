"""Post for the GATSBY intro/outro: bloom, anamorphic streak, vignette, fades, film grain (dither), encode.

  python3 shorts/gatsby/post.py intro   -> shorts/gatsby/out/intro.mp4 (with out/intro.wav)
  python3 shorts/gatsby/post.py outro
  python3 shorts/gatsby/post.py intro --stills 40,60   -> out/stills/intro_fNNNN.png (no encode)
Frames that are not rendered (the black head/tail) are generated here as pure black.
"""
import os, sys, subprocess
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, uniform_filter1d

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from timing import INTRO, OUTRO

W, H = 1920, 1080


def sm(x):
    x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


def fade_intro(f):
    T = INTRO
    if f < T["BG_IN"] or f >= T["FADE1"]: return 0.0
    up = sm((f - T["BG_IN"] + 1) / (T["BG_FULL"] - T["BG_IN"] + 1))
    up = max(up, 1.0 if f >= T["HIT"] else 0.0)   # title cut is a full-level hit
    dn = 1 - sm((f - T["FADE0"]) / (T["FADE1"] - T["FADE0"]))
    return float(up * dn)


def fade_outro(f):
    T = OUTRO
    if f >= T["FADE1"]: return 0.0
    return float(1 - sm((f - T["FADE0"]) / (T["FADE1"] - T["FADE0"])) ** 1.0)


def load(path):
    im = np.asarray(Image.open(path)).astype(np.float32)
    im = im / (65535.0 if im.max() > 255.5 else 255.0)
    if im.shape[:2] != (H, W):
        im = np.stack([np.asarray(Image.fromarray(im[..., c]).resize((W, H), Image.LANCZOS)) for c in range(3)], -1)
    return im[..., :3]


_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = 1 - 0.38 * (((_xx - W / 2) / (W / 2)) ** 2 * 0.8 + ((_yy - H / 2) / (H / 2)) ** 2) ** 1.4
VIG = np.clip(VIG, 0.45, 1)[..., None]


def grade(im, f, kind):
    lum = im @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    hi = np.clip(lum - 0.55, 0, None)[..., None] * im / np.maximum(lum[..., None], 1e-4)
    # bloom: two radii, small downsampled for speed
    small = hi[::4, ::4]
    b1 = gaussian_filter(small, (6, 6, 0)); b2 = gaussian_filter(small, (22, 22, 0))
    bloom = np.kron(b1 * 0.55 + b2 * 0.45, np.ones((4, 4, 1), np.float32))[:H, :W]
    # anamorphic streak (horizontal), warm
    st = uniform_filter1d(uniform_filter1d(np.clip(lum[::4, ::4] - 0.75, 0, None), 90, axis=1), 90, axis=1)
    streak = np.kron(st, np.ones((4, 4), np.float32))[:H, :W, None] * np.array([1.0, 0.82, 0.55], np.float32)
    out = im + bloom * 0.55 + streak * 0.9
    out = out * VIG
    # warm-shadow / cool-black split tone, very light
    out = out * np.array([1.02, 1.0, 0.96], np.float32) + np.array([0.004, 0.004, 0.006], np.float32) * (out.mean(-1, keepdims=True) > 0)
    return out


rng = np.random.default_rng(1)


def finish(im, gain):
    out = im * gain
    # film grain (also dithers dark gradients against banding); scaled down in pure black
    g = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    g = np.kron(g, np.ones((2, 2), np.float32)) * 0.6 + rng.normal(0, 1, (H, W)).astype(np.float32) * 0.4
    lvl = out.mean(-1, keepdims=True)
    amp = (2.2 / 255) * np.clip(lvl * 12, 0, 1) + (0.6 / 255) * (gain > 0)
    out = out + g[..., None] * amp
    return (np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)


def frame_rgb(kind, f):
    T = INTRO if kind == "intro" else OUTRO
    gain = (fade_intro if kind == "intro" else fade_outro)(f)
    p = os.path.join(HERE, f"frames_{kind}", f"f{f:04d}.png")
    if gain <= 0 or not os.path.exists(p):
        if gain > 0: raise SystemExit(f"missing frame {p}")
        return np.zeros((H, W, 3), np.uint8)
    return finish(grade(load(p), f, kind), gain)


def main():
    kind = sys.argv[1]
    T = INTRO if kind == "intro" else OUTRO
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
    if "--stills" in sys.argv:
        os.makedirs(os.path.join(out, "stills"), exist_ok=True)
        for f in map(int, sys.argv[sys.argv.index("--stills") + 1].split(",")):
            Image.fromarray(frame_rgb(kind, f)).save(os.path.join(out, "stills", f"{kind}_f{f:04d}.png"))
        return
    wav = os.path.join(out, f"{kind}.wav")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
           "-i", wav, "-map", "0:v", "-map", "1:a",
           "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-tune", "grain", "-pix_fmt", "yuv420p",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
           "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart",
           os.path.join(out, f"{kind}.mp4")]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(1, T["N"] + 1):
        p.stdin.write(frame_rgb(kind, f).tobytes())
    p.stdin.close(); p.wait()
    print("wrote", cmd[-1], "rc", p.returncode)


if __name__ == "__main__":
    main()
