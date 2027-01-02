"""Synthesized sound for the GATSBY FUNERAL outro (48 kHz stereo).
  python3 shorts/gatsby/sfx_outro.py -> shorts/gatsby/out/outro.wav
Low mournful drone from black -> rising air into the reveal -> impact BOOM with a long reverb tail on HIT
(THE END emerges) -> soft minor bell -> everything fades to true silence by FADE1 (picture black there)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from sfx_intro import SR, rng, lp, hp, bp, place, reverb_ir, reverb, boom, shimmer, write
from timing import OUTRO as T, t


def drone(dur, freqs=(55.0, 82.41, 130.81), amp=0.18):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = np.zeros(n)
    for i, f in enumerate(freqs):
        for det in (-0.15, 0.15):
            ph = 2 * np.pi * (f + det) * tt + rng.uniform(0, 6)
            saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
            s += saw / (1 + i)
    s = lp(s, 380) * (1 + 0.15 * np.sin(2 * np.pi * 0.3 * tt))
    return s * amp


def main():
    total = T["N"] / 30
    buf = np.zeros((int(round(total * SR)), 2))
    ir = reverb_ir(4.5, 4.0, 3000)
    hit = t(T["HIT"])
    n = len(buf); tt = np.arange(n) / SR
    d = drone(total) * np.clip(tt / 1.2, 0, 1) ** 2
    place(buf, reverb(d, ir, 0.4), 0.0)
    m = int(hit * SR); tm = np.arange(m) / SR                  # air swell into the reveal
    air = bp(rng.normal(0, 1, m), 1500, 8000) * (tm / hit) ** 4 * 0.12
    air *= np.minimum(1, (hit - tm) / 0.01)
    place(buf, air, 0.0)
    place(buf, reverb(boom(3.5, 55, 28, 1.3), ir, 0.45), hit)
    place(buf, reverb(shimmer(4.0, 0.35, 440.0), ir, 0.6), hit + 0.02, pan=-0.2)
    place(buf, reverb(shimmer(4.0, 0.25, 523.25), ir, 0.65), hit + 0.35, pan=0.25)
    g = np.clip((t(T["FADE1"]) - tt) / (t(T["FADE1"]) - t(T["FADE0"])), 0, 1) ** 1.6
    buf *= g[:, None]
    write(os.path.join(HERE, "out", "outro.wav"), buf)


if __name__ == "__main__":
    main()
