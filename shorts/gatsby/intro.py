"""GATSBY FUNERAL - intro title (2D motion graphics over a black-toned film shot), after the reference:
black -> dark scene fades in -> title cuts in ENORMOUS (sliced by the frame) -> fast ease-out zoom-out with
motion blur -> tiny overshoot -> hold with glow / sheen -> dip to black (film starts after).
  python3 shorts/gatsby/sfx_intro.py && python3 shorts/gatsby/intro.py   -> shorts/gatsby/out/intro.mp4
  python3 shorts/gatsby/intro.py --stills 40,48,70                      -> out/stills/
"""
import math, os, sys, time
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import title2d as T2
from timing import INTRO as T

BG_START = 39.0          # film shot: phone call in silhouette against the window (separate copy)

L1 = [("GATSBY", 400, 118, 0.48, -38, 0)]
L2 = [("FUNERAL", 600, 31, 0.95, 70, 120)]


def scale(f):
    """Title scale (1 = settled). Log-space interpolation so the zoom reads like a camera dolly."""
    s_hit, s_z0, s_over = 6.2, 5.4, 0.955
    if f <= T["ZOOM0"]:
        return s_hit + (s_z0 - s_hit) * (f - T["HIT"]) / (T["ZOOM0"] - T["HIT"])
    if f <= T["LAND"]:
        x = (f - T["ZOOM0"]) / (T["LAND"] - T["ZOOM0"])
        e = 1 - (1 - x) ** 4                     # violent start, long soft ease-out
        return math.exp(math.log(s_z0) + (math.log(s_over) - math.log(s_z0)) * e)
    if f <= T["SETTLE"]:
        x = (f - T["LAND"]) / (T["SETTLE"] - T["LAND"]); x = x * x * x * (x * (6 * x - 15) + 10)
        return s_over + (1 - s_over) * x
    return 1 + 0.045 * ((f - T["SETTLE"]) / (T["N"] - T["SETTLE"]))      # slow push-in during the hold


def offset(f):   # starts off-centre (only part of the letters visible) and slides home with the zoom
    if f <= T["ZOOM0"]:
        return (-150.0 - 25 * (f - T["HIT"]) / (T["ZOOM0"] - T["HIT"]), 18.0)
    x = min(1, (f - T["ZOOM0"]) / (T["LAND"] - T["ZOOM0"] + 3)); e = 1 - (1 - x) ** 3
    return (-175.0 * (1 - e), 18.0 * (1 - e))


def gain(f):
    if f < T["BG_IN"] or f >= T["FADE1"]: return 0.0
    up = float(T2.sm((f - T["BG_IN"] + 1) / (T["BG_FULL"] - T["BG_IN"] + 1)))
    dn = 1 - float(T2.sm((f - T["FADE0"]) / (T["FADE1"] - T["FADE0"])))
    return up * dn


def main():
    stills = [int(s) for s in sys.argv[sys.argv.index("--stills") + 1].split(",")] if "--stills" in sys.argv else None
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
    t0 = time.time()
    bg = T2.read_bg(BG_START, T["N"] / 30 + 0.2, T["N"])
    l1, l2 = T2.Lockup(L1), T2.Lockup(L2)
    dust = T2.Dust(170)
    print(f"setup {time.time() - t0:.1f}s", flush=True)
    enc = None if stills else T2.encoder(os.path.join(out, "intro.mp4"), os.path.join(out, "intro.wav"))
    for f in (stills or range(1, T["N"] + 1)):
        g = gain(f)
        if g <= 0 and not stills:
            enc.stdin.write(np.zeros((T2.H, T2.W, 3), np.uint8).tobytes()); continue
        tf = time.time()
        k = (f - 1) / (T["N"] - 1)
        x = T2.grade_black(bg[f - 1], 1.0 + 0.07 * k)
        title_on = f >= T["HIT"]
        if title_on:   # rack the scene out of focus behind the title, and dim it a little
            dof = min(1.0, (f - T["HIT"]) / 6) * 0.75
            small = Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8)).resize((T2.W // 6, T2.H // 6), Image.BILINEAR)
            blur = np.asarray(small.resize((T2.W, T2.H), Image.BICUBIC)).astype(np.float32) / 255
            x = (x * (1 - dof) + blur * dof) * 0.85
        flash = math.exp(-(f - T["HIT"]) / 3.5) if title_on else 0.0
        x = x + T2.shafts_layer(f) * (0.10 + 0.10 * flash) * min(1, g * 1.4)
        s_now = scale(f) if title_on else 6.0
        x = x + dust.layer(f, zoom_px=0.05 * (s_now - 1)) * 0.06
        if title_on:
            nsub = 28 if T["ZOOM0"] - 1 <= f <= T["LAND"] + 1 else (4 if f < T["SETTLE"] else 1)
            a1 = T2.blur_alpha(l1, scale, f, nsub, offset)
            s2 = lambda ff: 1 + (scale(ff) - 1) * 1.28           # second line is "nearer": parallax
            a2 = T2.blur_alpha(l2, s2, f, nsub, offset)
            a = np.clip(a1 + a2, 0, 1)
            s = scale(f); cy = T2.H / 2 + (offset(f)[1] - 38) * s
            sheen = None
            if f >= T["SETTLE"] - 2:
                pos = -600 + (T2.W + 1200) * (f - T["SETTLE"] + 2) / 34
                sheen = np.exp(-((T2._xx + T2._yy * 0.45 - pos) / 70) ** 2)
            col = T2.gold(a, cy, 118 * s, sheen)
            x = x * (1 - a[..., None]) + col * a[..., None]
            x = x + T2.glow(a, 0.28 + 0.3 * flash)
        rgb = T2.finish(x, g)
        if stills:
            os.makedirs(os.path.join(out, "stills"), exist_ok=True)
            Image.fromarray(rgb).save(os.path.join(out, "stills", f"intro_f{f:04d}.png"))
        else:
            enc.stdin.write(rgb.tobytes())
        print(f"frame {f} {time.time() - tf:.2f}s", flush=True)
    if enc:
        enc.stdin.close(); enc.wait(); print("wrote intro.mp4 rc", enc.returncode, f"total {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
