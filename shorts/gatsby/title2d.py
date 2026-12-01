"""2D motion-graphics engine for the GATSBY FUNERAL intro/outro (numpy + Pillow + ffmpeg, seconds per frame).
Background = a dark-graded ("black tone") copy of a film shot; title = supersampled text masks with
transform-based zoom, sub-frame motion blur, glow, light shafts, dust motes, vignette, grain, fades."""
import os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "local_refs", "gatsby", "gatsby_src.mov")
FONT = os.path.join(HERE, "fonts", "JosefinSans-{}.ttf")
W, H = 1920, 1080
CHAMP_TOP = np.array([1.00, 0.95, 0.84], np.float32)     # ivory-champagne
CHAMP_BOT = np.array([0.88, 0.72, 0.47], np.float32)     # deeper gold


def sm(x):
    x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


# ------------------------------------------------------------------ background
def read_bg(start, dur, n, slow=1.0):
    """n frames of 1920x1080 float RGB from the film (separate decode; the film file is untouched)."""
    vf = f"setpts={slow}*PTS,{'framerate=30' if slow > 1 else 'fps=30'},scale={W}:{H}:flags=lanczos"
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", SRC, "-vf", vf,
           "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    if len(fr) < n:
        fr = np.concatenate([fr, np.repeat(fr[-1:], n - len(fr), 0)])
    return fr


_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r2 = ((_xx - W / 2) / (W / 2)) ** 2 * 0.75 + ((_yy - H / 2) / (H / 2)) ** 2
VIG = np.clip(1 - 0.62 * _r2 ** 1.25, 0.12, 1)[..., None].astype(np.float32)


def grade_black(fr, zoom, level=0.42, desat=0.75):
    """Push-in crop + black tone: desaturate, crush blacks, darken, cool shadows / warm highs, heavy vignette."""
    im = Image.fromarray(fr)
    if zoom > 1.0005:
        cw, ch = W / zoom, H / zoom
        im = im.resize((W, H), Image.BICUBIC, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
    x = np.asarray(im).astype(np.float32) / 255
    lum = x @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    x = x * (1 - desat) + lum[..., None] * desat
    x = np.clip((x - 0.06) / 0.94, 0, 1) ** 1.35 * level          # crushed, dark
    tint = np.where(x.mean(-1, keepdims=True) > 0.18, np.array([1.06, 1.0, 0.86]), np.array([0.92, 0.98, 1.06]))
    return (x * tint * VIG).astype(np.float32)


# ------------------------------------------------------------------ text masks
def tracked(draw, xy, text, font, track, fill=255):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + track


def text_width(text, font, track):
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    return sum(d.textlength(c, font=font) for c in text) + track * (len(text) - 1)


def lockup_mask(lines, K):
    """lines: [(text, weight, cap_px, track_em, y_center_px, rules)] in FINAL-size pixels relative to centre.
    Returns L-mode mask at scale K, plus its centre."""
    pad = 40
    widths = []
    for text, wt, cap, tr, yc, rules in lines:
        f = ImageFont.truetype(FONT.format(wt), int(cap * 1.42 * K))
        widths.append(text_width(text, f, tr * cap * K) + (rules * 2 if rules else 0) * K)
    Wm = int(max(widths) + 2 * pad * K); Hm = int(H * 0.6 * K)
    m = Image.new("L", (Wm, Hm), 0); d = ImageDraw.Draw(m)
    cx, cy = Wm / 2, Hm / 2
    for text, wt, cap, tr, yc, rules in lines:
        f = ImageFont.truetype(FONT.format(wt), int(cap * 1.42 * K))
        tw = text_width(text, f, tr * cap * K)
        bb = f.getbbox("H")                                   # cap box -> centre caps exactly on yc
        y = cy + yc * K - (bb[1] + bb[3]) / 2
        tracked(d, (cx - tw / 2, y), text, f, tr * cap * K)
        if rules:   # thin deco rules either side
            th = max(1, int(round(cap * 0.07 * K)))
            gap = cap * 1.0 * K
            for s in (-1, 1):
                x0 = cx + s * (tw / 2 + gap); x1 = x0 + s * rules * K
                d.rectangle([min(x0, x1), cy + yc * K - th / 2, max(x0, x1), cy + yc * K + th / 2], fill=255)
    return m, (cx, cy)


class Lockup:
    def __init__(self, lines, levels=(1.25, 2.5, 5.0, 8.0)):
        self.mips = [(K, *lockup_mask(lines, K)) for K in levels]

    def render(self, s, off=(0.0, 0.0)):
        """Alpha (H,W) float for the lockup scaled by s (1 = final) and shifted by off (final px)."""
        K, m, (cx, cy) = next(((K, m, c) for K, m, c in self.mips if K >= s), self.mips[-1])
        a = s / K                                              # mip px -> output px
        # output (u,v) -> mip (x,y): x = (u - W/2 - off_x*s)/a + cx
        ox, oy = off
        coeffs = (1 / a, 0, cx - (W / 2 + ox * s) / a, 0, 1 / a, cy - (H / 2 + oy * s) / a)
        out = m.transform((W, H), Image.AFFINE, coeffs, resample=Image.BICUBIC)
        return np.asarray(out).astype(np.float32) / 255


def blur_alpha(lock, s_fn, f, n_sub, off_fn):
    """Sub-frame motion blur: average n_sub renders across a 0.5-frame shutter."""
    if n_sub <= 1:
        return lock.render(s_fn(f), off_fn(f))
    acc = np.zeros((H, W), np.float32)
    for i in range(n_sub):
        ff = f + 0.5 * i / (n_sub - 1)
        acc += lock.render(s_fn(ff), off_fn(ff))
    return acc / n_sub


def gold(alpha, center_y, cap_px, sheen=None):
    """Champagne gradient fill by output row around the lockup centre."""
    g = np.clip((_yy[:, :1] - (center_y - cap_px)) / (2 * cap_px), 0, 1)[..., None]
    col = CHAMP_TOP * (1 - g) + CHAMP_BOT * g                      # (H,1,3)
    col = np.broadcast_to(col, (H, W, 3))
    if sheen is not None:
        col = col * (1 + sheen[..., None] * np.array([0.35, 0.3, 0.2], np.float32))
    return col


def glow(alpha, amount, color=(1.0, 0.78, 0.45)):
    sm4 = alpha[::4, ::4]
    b = gaussian_filter(sm4, 5) * 0.6 + gaussian_filter(sm4, 18) * 0.4
    b = np.kron(b, np.ones((4, 4), np.float32))[:H, :W]
    return b[..., None] * np.array(color, np.float32) * amount


# ------------------------------------------------------------------ atmosphere layers
def shafts_layer(f, src=(0.72, -0.25), beams=((0.0, 0.06, 1.0), (0.22, 0.04, 0.7), (-0.25, 0.05, 0.55), (0.42, 0.03, 0.4)),
                 color=(1.0, 0.84, 0.6)):
    """Soft volumetric light shafts from an off-frame source, slowly breathing (quarter res)."""
    h, w = H // 4, W // 4
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    sx, sy = src[0] * w, src[1] * h
    ang = np.arctan2(yy - sy, xx - sx) - np.pi / 2
    dist = np.hypot(xx - sx, yy - sy) / h
    out = np.zeros((h, w), np.float32)
    for i, (a0, wd, amp) in enumerate(beams):
        a = a0 + 0.035 * np.sin(f * 0.035 + i * 1.7)
        out += amp * np.exp(-((ang - a) / wd) ** 2) * (0.75 + 0.25 * np.sin(f * 0.05 + i))
    out *= np.exp(-dist * 0.9) * np.clip(dist * 3, 0, 1)
    out = gaussian_filter(out, 2)
    out = np.kron(out, np.ones((4, 4), np.float32))[:H, :W]
    return out[..., None] * np.array(color, np.float32)


class Dust:
    def __init__(self, n=160, seed=5):
        r = np.random.default_rng(seed)
        self.p = np.c_[r.uniform(0, W, n), r.uniform(0, H, n)]
        self.z = r.uniform(0.2, 1.0, n)                      # depth: 1 = near (big, soft, fast)
        self.v = np.c_[r.uniform(-0.25, 0.35, n), r.uniform(-0.45, -0.05, n)]
        self.ph = r.uniform(0, 6.28, n)

    def layer(self, f, zoom_px=0.0):
        h, w = H // 2, W // 2
        img = np.zeros((h, w), np.float32)
        for (x, y), z, (vx, vy), ph in zip(self.p, self.z, self.v, self.ph):
            px = ((x + vx * f * 2.2 * z + 30 * np.sin(f * 0.02 + ph) * z - W / 2) * (1 + zoom_px * z) + W / 2) % W / 2
            py = ((y + vy * f * 2.2 * z - H / 2) * (1 + zoom_px * z) + H / 2) % H / 2
            ix, iy = int(px), int(py)
            if 0 <= ix < w and 0 <= iy < h:
                img[iy, ix] += (0.5 + 0.5 * np.sin(f * 0.08 + ph * 3)) * (0.6 + z) * 3.0
        img = gaussian_filter(img, 0.8) * 0.6 + gaussian_filter(img, 3.0) * 6.0
        img = np.kron(img, np.ones((2, 2), np.float32))[:H, :W]
        return img[..., None] * np.array([1.0, 0.8, 0.5], np.float32)


# ------------------------------------------------------------------ finish + encode
_rng = np.random.default_rng(11)


def finish(x, gain):
    x = x * gain
    g = _rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    g = np.kron(g, np.ones((2, 2), np.float32)) * 0.7 + _rng.normal(0, 1, (H, W)).astype(np.float32) * 0.3
    lvl = x.mean(-1, keepdims=True)
    amp = (3.0 / 255) * np.clip(lvl * 10, 0.25, 1) * (gain > 0)
    x = x + g[..., None] * amp
    return (np.clip(x, 0, 1) * 255 + 0.5).astype(np.uint8)


def encoder(path_mp4, wav):
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
           "-i", wav, "-map", "0:v", "-map", "1:a",
           "-c:v", "libx264", "-preset", "medium", "-crf", "13", "-tune", "grain", "-pix_fmt", "yuv420p",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
           "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", path_mp4]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)
