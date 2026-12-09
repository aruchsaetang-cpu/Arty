#!/usr/bin/env python3
"""Cinematic light + colour grade for the Roast clips.

Source is iPhone HLG HDR (HEVC 10-bit bt2020/arib-std-b67). Pipeline:
  ffmpeg (HLG -> SDR bt709, 16-bit planar RGB) -> numpy grade -> ffmpeg x264 (+ original audio, stream copy)

Stages (CLI):
  python grade.py prep            analyse all clips, closed-loop calibrate per-clip exposure / WB / skin tint
  python grade.py render [IMG..]  render clips (parallel); default all
  python grade.py preview         hard-cut concat preview in script order
Originals are only ever read.
"""
import json, os, subprocess, sys, glob
import numpy as np
import cv2

ROOT = '/home/user/Arty/local_refs/roast'
RAW = f'{ROOT}/raw'
OUT = f'{ROOT}/graded'
PARAMS = f'{OUT}/params.json'
MODELS = ROOT
SCRIPT_ORDER = ['3434', '3435', '3437', '3438', '3439', '3440', '3442', '3443', '3444', '3445', '3446', '3447']
ALL = ['3432'] + SCRIPT_ORDER
W, H, FPS = 1920, 1080, 30

# HLG -> SDR bt709, 16-bit planar RGB gamma-encoded. Used for BOTH grade input and QC "before".
HLG2SDR = ('zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.3:peak=6:desat=0,'
           'zscale=t=bt709:m=bt709:r=pc,format=gbrp16le')

# ---------------------------------------------------------------- look constants
MEAN_Y_TARGET = 0.62       # frame mean luma target (consistent exposure across cuts)
FACE_Y_TARGET = 0.60      # face luma (gamma) after grade
FLOOR, CEIL = 0.035, 0.985  # lifted black floor ~3.5 %, clean white ceiling
KEY_AMT, FILL_AMT, BG_DARK, VIGNETTE = 0.14, 0.12, 0.10, 0.10
BG_DESAT, RIM_AMT, BLOOM_AMT = 0.12, 0.035, 0.10
SKIN_PULL = 0.92           # how far each clip's skin chroma is pulled to the common target


# ---------------------------------------------------------------- IO
def decode_cmd(path, fps=None, size=None):
    vf = (f'fps={fps},' if fps else '') + HLG2SDR[:-len('format=gbrp16le')]
    if size:
        vf += f'scale={size[0]}:{size[1]}:flags=area,'
    vf += 'format=gbrp16le'
    return ['ffmpeg', '-v', 'error', '-i', path, '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'gbrp16le', '-']


def read_frames(path, fps=None, size=None):
    w, h = size or (W, H)
    cmd = decode_cmd(path, fps, size)
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10 ** 8)
    n = w * h * 2
    while True:
        buf = p.stdout.read(n * 3)
        if len(buf) < n * 3:
            break
        a = np.frombuffer(buf, np.uint16).reshape(3, h, w).astype(np.float32) * (1 / 65535)
        yield np.ascontiguousarray(a[[2, 0, 1]].transpose(1, 2, 0))  # gbrp planes are G,B,R -> HWC RGB float 0..1
    p.stdout.close(); p.wait()


# ---------------------------------------------------------------- detectors
_det = {}


def detectors():
    if not _det:
        import mediapipe as mp
        from mediapipe.tasks import python as mpp
        from mediapipe.tasks.python import vision
        _det['mp'] = mp
        _det['face'] = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(
            base_options=mpp.BaseOptions(model_asset_path=f'{MODELS}/face.tflite'), min_detection_confidence=0.4))
        _det['seg'] = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=mpp.BaseOptions(model_asset_path=f'{MODELS}/selfie.tflite'),
            output_confidence_masks=True, output_category_mask=False))
        _det['haar'] = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    return _det


def to_u8(img):
    return np.ascontiguousarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8))


def detect_face(small):
    """largest face box (x,y,w,h) in px of `small` (float RGB), or None."""
    d = detectors(); mp = d['mp']
    u8 = to_u8(small)
    r = d['face'].detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=u8))
    best = None
    for det in r.detections:
        b = det.bounding_box
        if best is None or b.width * b.height > best[2] * best[3]:
            best = (b.origin_x, b.origin_y, b.width, b.height)
    if best is None:
        g = cv2.cvtColor(u8, cv2.COLOR_RGB2GRAY)
        f = d['haar'].detectMultiScale(g, 1.1, 5, minSize=(30, 30))
        if len(f):
            best = tuple(int(v) for v in max(f, key=lambda r: r[2] * r[3]))
    return best


def person_mask(small):
    d = detectors(); mp = d['mp']
    r = d['seg'].segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=to_u8(small)))
    m = r.confidence_masks[-1].numpy_view().astype(np.float32)
    m = cv2.resize(m, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_LINEAR)
    return m


# ---------------------------------------------------------------- measurement
def luma(v):
    return v[..., 0] * 0.2126 + v[..., 1] * 0.7152 + v[..., 2] * 0.0722


def face_stats(img, box):
    """median Y', Lab(a,b) over skin pixels. Lower core (cheeks/nose/mouth); if that is mostly mask/cloth
    (face covering) fall back to the upper core (forehead/temples)."""
    x, y, w, h = box
    res = []
    for (fx0, fx1, fy0, fy1) in ((0.22, 0.78, 0.30, 0.80), (0.25, 0.75, 0.04, 0.34)):
        x0, x1 = max(int(x + fx0 * w), 0), int(x + fx1 * w)
        y0, y1 = max(int(y + fy0 * h), 0), int(y + fy1 * h)
        roi = img[y0:y1, x0:x1]
        if roi.size == 0:
            continue
        ycc = cv2.cvtColor(to_u8(roi), cv2.COLOR_RGB2YCrCb)
        skin = (ycc[..., 1] > 133) & (ycc[..., 1] < 175) & (ycc[..., 2] > 77) & (ycc[..., 2] < 130)
        Y = luma(roi)
        skin &= (Y > 0.12) & (Y < 0.97)
        frac = skin.mean()
        if skin.sum() < 40:
            continue
        lab = cv2.cvtColor(roi.astype(np.float32), cv2.COLOR_RGB2Lab)
        hsv = cv2.cvtColor(roi.astype(np.float32), cv2.COLOR_RGB2HSV)[..., 0]
        hh = hsv[skin]; hh = np.where(hh > 180, hh - 360, hh)
        r = dict(hue=float(np.median(hh)), Y=float(np.median(Y[skin])), L=float(np.median(lab[..., 0][skin])),
                 a=float(np.median(lab[..., 1][skin])), b=float(np.median(lab[..., 2][skin])), frac=float(frac))
        res.append(r)
    if not res:
        return None
    if len(res) == 2 and (res[0]['frac'] < 0.45 or res[0]['Y'] > res[1]['Y'] + 0.10):
        return res[1]  # lower face is covered by a (white) mask: measure forehead/temples
    return res[0]


def white_ref(img, mask=None):
    """mean RGB (gamma) of bright, low-saturation, unclipped pixels (white shirts / walls)."""
    Y = luma(img)
    mx, mn = img.max(2), img.min(2)
    sat = (mx - mn) / np.maximum(mx, 1e-3)
    ok = (Y > np.percentile(Y, 80)) & (Y < 0.96) & (sat < 0.22)
    if ok.sum() < 200:
        return None
    return img[ok].mean(0)


# ---------------------------------------------------------------- the grade
def curve(v):
    """filmic: soft highlight shoulder, gentle S contrast, lifted floor, clean ceiling."""
    v = np.maximum(v, 0)
    sh = 0.78
    over = v > sh
    v = np.where(over, sh + (1 - sh) * np.tanh((v - sh) / (1 - sh)), v)  # roll-off > 78 %
    s = v * v * (3 - 2 * v)
    v = v + 0.30 * (s - v)  # contrast about the mid, toe stays open (slope 0.7 at black)
    return FLOOR + (CEIL - FLOOR) * v


class State:
    def __init__(self, P):
        self.P = P; self.m = None; self.box = None
        self.box = np.array(P['box'], np.float32)  # in normalised units (x,y,w,h)/(W,H)
        self.n = 0


def gk(img, sigma):
    return cv2.GaussianBlur(img, (0, 0), sigma)


def up(m, h, w):
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR)


def process(frame, P, st=None, temporal=True):
    """frame: float RGB gamma 0..1 (any size). returns graded float RGB gamma."""
    h, w = frame.shape[:2]
    sw, sh_ = 480, 270
    small = cv2.resize(frame, (sw, sh_), interpolation=cv2.INTER_AREA)
    # --- subject analysis (low-res, temporally smoothed)
    m = person_mask(small)
    if st is not None and temporal and st.m is not None:
        m = 0.55 * st.m + 0.45 * m
    if st is not None:
        st.m = m
    fb = detect_face(small)
    if st is not None:
        if fb is not None:
            nb = np.array([fb[0] / sw, fb[1] / sh_, fb[2] / sw, fb[3] / sh_], np.float32)
            st.box = 0.8 * st.box + 0.2 * nb if st.n else nb
        st.n += 1
        box = st.box
    else:
        box = np.array([fb[0] / sw, fb[1] / sh_, fb[2] / sw, fb[3] / sh_], np.float32) if fb else np.array(P['box'], np.float32)
    cx, cy = (box[0] + box[2] / 2) * sw, (box[1] + box[3] / 2) * sh_
    fw, fh = box[2] * sw, box[3] * sh_
    yy, xx = np.mgrid[0:sh_, 0:sw].astype(np.float32)
    ms = gk(m, 3)        # soft subject
    ml = gk(m, 22)       # very soft subject (falloff)
    sd = P['key_side']   # +1 key from right, -1 from left
    # key: large soft ellipse high on the window side of the face
    kx, ky = cx + sd * 0.8 * fw, cy - 0.5 * fh
    K = np.exp(-(((xx - kx) / (2.4 * fw)) ** 2 + ((yy - ky) / (2.8 * fh)) ** 2) * 0.5)
    ls = luma(small)
    Lb = gk(ls, 7)
    # local highlight / shadow recovery on a very soft base layer
    rec = 1 - 0.22 * np.clip((Lb - 0.68) / 0.3, 0, 1) + 0.30 * np.clip((0.28 - Lb) / 0.28, 0, 1)
    key = 1 + KEY_AMT * K * (0.25 + 0.75 * ms)
    fill = 1 + FILL_AMT * (1 - K) * ml * np.clip((0.55 - Lb) / 0.55, 0, 1)
    bgd = 1 - BG_DARK * (1 - ml)
    vig = 1 - VIGNETTE * np.clip(np.hypot((xx - sw / 2) / (sw / 2), (yy - sh_ / 2) / (sh_ / 2)) - 0.55, 0, 1)
    G = (rec * key * fill * bgd * vig).astype(np.float32)
    # rim: thin warm edge on the key-opposite... facing window side silhouette, only where light
    mb = gk(m, 2.0)
    shift = int(round(sd * 0.012 * sw))
    rim = np.clip(mb - np.roll(mb, shift, axis=1), 0, 1)
    rim = gk(rim, 2.5) * np.clip(K * 1.3, 0, 1) * np.clip((Lb - 0.15) / 0.4, 0, 1)
    ycc = cv2.cvtColor(to_u8(small), cv2.COLOR_RGB2YCrCb)
    skin = ((ycc[..., 1] > 138) & (ycc[..., 1] < 178) & (ycc[..., 2] > 75) & (ycc[..., 2] < 128)).astype(np.float32)
    skin *= np.clip((0.80 - ls) / 0.2, 0, 1)   # white shirts / walls are not skin
    skin = np.clip(gk(skin, 2) * 1.6, 0, 1)
    # --- full-res work in linear light
    lin = cv2.pow(frame, 2.2)
    lin *= (np.array(P['gain'], np.float32) * P['exp_g'])[None, None, :]
    # subject lift ("key"): tone-weighted so bright shirts / walls are not pushed into clipping
    wl = np.clip((0.88 - gk(ls, 1.5)) / 0.5, 0, 1)
    Gs = 1 + (P['exp_s'] - 1) * gk(m, 6) * wl
    lin *= up(Gs.astype(np.float32), h, w)[..., None]
    sg = np.array(P['skin_gain'], np.float32) - 1
    lin *= 1 + up(skin * np.clip(0.35 + 0.65 * ms, 0, 1), h, w)[..., None] * sg[None, None, :]
    lin *= up(G, h, w)[..., None]
    lin += (up(rim, h, w) * RIM_AMT)[..., None] * np.array([1.0, 0.86, 0.66], np.float32)
    v = cv2.pow(lin, 1 / 2.2)
    v = curve(v)
    # --- bloom: highlight glow on bright sources only (windows), away from the subject
    lv = luma(cv2.resize(v, (sw, sh_), interpolation=cv2.INTER_AREA))
    src = np.clip((lv - 0.90) / 0.08, 0, 1) ** 1.5
    bloom = (gk(src, 5) * 0.5 + gk(src, 16) * 0.5) * (1 - 0.7 * ms)
    v += (up(bloom, h, w) * BLOOM_AMT)[..., None] * np.array([1.0, 0.97, 0.90], np.float32)
    # --- colour: vibrance protecting skin, bg desat, warm highlights / cool shadows
    mx, mn = small.max(2), small.min(2)
    s = (mx - mn) / np.maximum(mx, 1e-3)
    S = 1 + 0.16 * (1 - s) * (1 - skin) - 0.03 * skin
    S *= 1 - BG_DESAT * (1 - ml)
    S = up(S.astype(np.float32), h, w)[..., None]
    y = luma(v)[..., None]
    v = y + (v - y) * S
    y = luma(v)
    wh = np.clip(y, 0, 1) ** 2
    sh = (1 - np.clip(y, 0, 1)) ** 2
    v[..., 0] += 0.012 * wh - 0.004 * sh
    v[..., 2] += -0.016 * wh + 0.010 * sh
    return np.clip(v, 0, 1)


# ---------------------------------------------------------------- prep: analysis + closed-loop calibration
def sample_frames(clip, n=8):
    """n evenly spaced 960x540 frames of the SDR-converted clip."""
    p = f'{RAW}/IMG_{clip}.MOV'
    fr = list(read_frames(p, fps=2, size=(960, 540)))
    idx = np.linspace(0, len(fr) - 1, min(n, len(fr))).astype(int)
    return [fr[i] for i in idx]


def analyse(clip):
    fr = sample_frames(clip)
    boxes, stats, refs, sides = [], [], [], []
    for f in fr:
        small = cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA)
        b = detect_face(small)
        if b is None:
            continue
        b2 = tuple(v * 2 for v in b)
        st = face_stats(f, b2)
        if st is None:
            continue
        boxes.append(np.array(b2, np.float32) / np.array([960, 540, 960, 540], np.float32)); stats.append(st)
        r = white_ref(f)
        if r is not None:
            refs.append(r)
        m = person_mask(small)
        ls = luma(small); cx = (b[0] + b[2] / 2)
        bgm = m < 0.2
        left = ls[:, :int(cx)][bgm[:, :int(cx)]]; right = ls[:, int(cx):][bgm[:, int(cx):]]
        sides.append((right.mean() if right.size else .5) - (left.mean() if left.size else .5))
    if not stats:
        raise RuntimeError(f'no face in {clip}')
    med = lambda k: float(np.median([s[k] for s in stats]))
    ref = np.median(np.array(refs), 0) if refs else np.array([.8, .8, .8])
    return dict(box=np.median(np.array(boxes), 0).tolist(), faces=len(stats), Y=med('Y'), L=med('L'), a=med('a'), b=med('b'),
                ref=ref.tolist(), key_side=1 if np.median(sides) >= 0 else -1, side_delta=float(np.median(sides)))


def calibrate(clip, an, target_ab):
    """closed loop on real process(): exposure -> face Y target; tint -> face a*/b* pulled to common target."""
    fr = sample_frames(clip)
    ref = np.array(an['ref'], np.float32)
    # white balance from white reference (linear), 70 % strength, capped
    lin = ref ** 2.2
    g = lin.mean() / lin
    g = g ** 0.7
    g = np.clip(g / g[1], 0.88, 1.12)
    P = dict(box=an['box'], key_side=an['key_side'], gain=g.tolist(), skin_gain=[1.0, 1.0, 1.0], exp_g=1.0, exp_s=1.0)
    tgt_a = an['a'] + SKIN_PULL * (target_ab[0] - an['a'])
    tgt_b = an['b'] + SKIN_PULL * (target_ab[1] - an['b'])
    for it in range(18):
        ms = []; mys = []
        for f in fr:
            small = cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA)
            b = detect_face(small)
            if b is None:
                continue
            out = process(f, P, None)
            mys.append(luma(out).mean())
            s = face_stats(out, tuple(v * 2 for v in b))
            if s:
                ms.append(s)
        if not ms:
            break
        mY = float(np.mean(mys)); Y = np.median([s['Y'] for s in ms]); a = np.median([s['a'] for s in ms]); bb = np.median([s['b'] for s in ms])
        es = P['exp_s'] * float(np.clip((FACE_Y_TARGET / Y) ** 1.6, 0.7, 1.4))
        P['exp_s'] = float(np.clip(es, 0.65, 1.8))
        if es != P['exp_s']:   # subject lift saturated (keep the relight natural): global exposure takes the rest
            P['exp_g'] = float(np.clip(P['exp_g'] * (FACE_Y_TARGET / Y) ** 1.2, 0.5, 1.7))
        else:
            P['exp_g'] = float(np.clip(P['exp_g'] * (MEAN_Y_TARGET / mY) ** 1.2, 0.5, 1.7))
        gain = np.array(P['skin_gain'])
        gain[0] *= 1 + 0.010 * np.clip(tgt_a - a, -6, 6)
        gain[2] *= 1 - 0.012 * np.clip(tgt_b - bb, -6, 6)
        gain /= gain[1]
        P['skin_gain'] = np.clip(gain, 0.50, 2.00).tolist()
    P['measured'] = dict(meanY=mY, Y=float(Y), a=float(a), b=float(bb))
    P['pre'] = {k: an[k] for k in ('Y', 'L', 'a', 'b')}
    return P


def prep():
    os.makedirs(OUT, exist_ok=True)
    ans = {c: analyse(c) for c in ALL}
    # common skin chroma target: median across clips, pulled towards a natural, not-orange skin line
    ta = float(np.clip(np.median([a['a'] for a in ans.values()]), 8, 16))
    tb = float(np.clip(np.median([a['b'] for a in ans.values()]), 12, 20))
    print('common target a*,b*', ta, tb)
    params = {c: calibrate(c, ans[c], (ta, tb)) for c in ALL}
    for c in ALL:
        print(c, {k: (np.round(v, 3).tolist() if k in ('gain', 'skin_gain', 'exp_g', 'exp_s') else v) for k, v in params[c].items() if k in ('gain', 'skin_gain', 'exp_g', 'exp_s', 'measured')})
    json.dump(dict(target_ab=[ta, tb], params=params), open(PARAMS, 'w'), indent=1)


# ---------------------------------------------------------------- render
def render(clip):
    P = json.load(open(PARAMS))['params'][clip]
    src = f'{RAW}/IMG_{clip}.MOV'
    dst = f'{OUT}/IMG_{clip}_graded.mp4'
    enc = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gbrp16le', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', src, '-map', '0:v', '-map', '1:a?', '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
           '-c:v', 'libx264', '-profile:v', 'high', '-crf', '15', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709',
           '-color_trc', 'bt709', '-color_range', 'tv', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', dst]
    ep = subprocess.Popen(enc, stdin=subprocess.PIPE)
    st = State(P)
    n = 0
    for fr in read_frames(src):
        o = process(fr, P, st)
        a = (o * 65535 + 0.5).astype(np.uint16)[..., [1, 2, 0]].transpose(2, 0, 1)  # RGB -> G,B,R planes
        ep.stdin.write(np.ascontiguousarray(a).tobytes()); n += 1
    ep.stdin.close(); ep.wait()
    print('done', clip, n, 'frames', flush=True)
    return clip


def preview():
    lst = f'{OUT}/concat.txt'
    open(lst, 'w').write(''.join(f"file 'IMG_{c}_graded.mp4'\n" for c in SCRIPT_ORDER))
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'{OUT}/Roast_graded_preview.mp4'])


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'prep'
    if cmd == 'prep':
        prep()
    elif cmd == 'render':
        clips = [c.replace('IMG_', '') for c in sys.argv[2:]] or ALL
        from multiprocessing import Pool
        with Pool(int(os.environ.get('NPROC', 3))) as pool:
            for _ in pool.imap_unordered(render, clips):
                pass
    elif cmd == 'preview':
        preview()
