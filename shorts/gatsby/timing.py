"""Frame timing shared by picture (intro.py / outro.py / post.py) and sound (sfx_*.py).
Frames are 1-based at 30 fps: frame f is shown at t = (f - 1) / 30 s."""
FPS = 30

INTRO = dict(
    N=129,        # 4.30 s
    BG_IN=13,     # 0.40 s of pure black, then the haze / light shafts fade in
    BG_FULL=34,
    HIT=37,       # title cuts in at enormous scale (= main boom of the reference sound)
    ZOOM0=47,     # rapid zoom-out starts (ref sound's sweep; 10 frames after the hit, as in the reference)
    LAND=57,      # zoom-out reaches its overshoot
    SETTLE=64,    # lockup settled
    FADE0=100,    # dip to black ...
    FADE1=118,    # ... fully black from here to the end (film starts after)
)

OUTRO = dict(
    N=171,        # 5.70 s
    REVEAL0=16,   # light starts to bloom out of darkness
    HIT=31,       # THE END emerges (impact boom)
    FOCUS1=58,    # rack focus lands on the text
    FADE0=120,    # picture + sound fade ...
    FADE1=162,    # ... to true black + silence
)


def t(f):
    return (f - 1) / FPS
