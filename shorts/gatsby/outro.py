"""GATSBY FUNERAL - outro: "THE END" only, over a black-toned slow-motion copy of the late film shot
(Gatsby lying on the table). From black -> text emerges from light with a rack focus -> slow push-in ->
picture fades to true black (sound to silence) over the last ~1.5 s.
  python3 shorts/gatsby/sfx_outro.py && python3 shorts/gatsby/outro.py   -> shorts/gatsby/out/outro.mp4
  python3 shorts/gatsby/outro.py --stills 20,40,90                      -> out/stills/
"""
import math, os, sys, time
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import title2d as T2
from timing import OUTRO as T

BG_START, SLOW = 90.65, 2.5     # body on the table, half speed (separate copy)
LINE = [("THE END", 300, 92, 0.62, 0, 0)]


def gain(f):
    if f >= T["FADE1"]: return 0.0
    up = float(T2.sm(f / 30.0))                                   # from black
    dn = 1 - float(T2.sm((f - T["FADE0"]) / (T["FADE1"] - T["FADE0"])))
    return up * dn


def main():
    stills = [int(s) for s in sys.argv[sys.argv.index("--stills") + 1].split(",")] if "--stills" in sys.argv else None
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
    t0 = time.time()
    bg = T2.read_bg(BG_START, T["N"] / 30 / SLOW + 0.2, T["N"], slow=SLOW)
    lock = T2.Lockup(LINE, levels=(1.25, 2.0))
    dust = T2.Dust(140, seed=9)
    enc = None if stills else T2.encoder(os.path.join(out, "outro.mp4"), os.path.join(out, "outro.wav"))
    for f in (stills or range(1, T["N"] + 1)):
        g = gain(f)
        if g <= 0 and not stills:
            enc.stdin.write(np.zeros((T2.H, T2.W, 3), np.uint8).tobytes()); continue
        tf = time.time()
        k = (f - 1) / (T["N"] - 1)
        x = T2.grade_black(bg[f - 1], 1.04 + 0.08 * k, level=0.30, desat=0.85)
        # scene slides out of focus as the text racks in
        dof = float(T2.sm((f - T["HIT"]) / (T["FOCUS1"] - T["HIT"]))) * 0.8
        if dof > 0:
            small = Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8)).resize((T2.W // 6, T2.H // 6), Image.BILINEAR)
            blur = np.asarray(small.resize((T2.W, T2.H), Image.BICUBIC)).astype(np.float32) / 255
            x = (x * (1 - dof) + blur * dof) * (1 - 0.25 * dof)
        flash = math.exp(-(f - T["HIT"]) / 9.0) if f >= T["HIT"] else 0.0
        pre = float(T2.sm((f - T["REVEAL0"]) / (T["HIT"] - T["REVEAL0"]))) if f < T["HIT"] else 1.0
        x = x + T2.shafts_layer(f, src=(0.3, -0.3)) * (0.07 + 0.22 * flash + 0.12 * pre * (f < T["HIT"]))
        x = x + dust.layer(f, zoom_px=0.04 * k) * 0.06
        if f >= T["REVEAL0"]:
            s = 0.955 + 0.075 * T2.sm(k * 1.1)                     # slow push-in
            a = lock.render(s)
            rf = 1 - float(T2.sm((f - T["HIT"] + 3) / (T["FOCUS1"] - T["HIT"] + 3)))   # rack focus onto the text
            if rf > 0.01:
                a = gaussian_filter(a[::2, ::2], 1 + 14 * rf)
                a = np.kron(a, np.ones((2, 2), np.float32))[:T2.H, :T2.W]
            reveal = float(T2.sm((f - T["REVEAL0"]) / (T["HIT"] + 12 - T["REVEAL0"])))
            a = a * reveal
            sheen = None
            if T["FOCUS1"] <= f <= T["FOCUS1"] + 45:
                pos = -500 + (T2.W + 1000) * (f - T["FOCUS1"]) / 45
                sheen = np.exp(-((T2._xx + T2._yy * 0.45 - pos) / 80) ** 2) * 0.8
            col = T2.gold(a, T2.H / 2, 92 * s, sheen)
            x = x * (1 - a[..., None]) + col * a[..., None]
            x = x + T2.glow(a, 0.3 + 1.2 * flash + 0.6 * pre * (f < T["HIT"]))
        rgb = T2.finish(x, g)
        if stills:
            os.makedirs(os.path.join(out, "stills"), exist_ok=True)
            Image.fromarray(rgb).save(os.path.join(out, "stills", f"outro_f{f:04d}.png"))
        else:
            enc.stdin.write(rgb.tobytes())
        print(f"frame {f} {time.time() - tf:.2f}s", flush=True)
    if enc:
        enc.stdin.close(); enc.wait(); print("wrote outro.mp4 rc", enc.returncode, f"total {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
