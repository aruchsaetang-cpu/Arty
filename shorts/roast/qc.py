#!/usr/bin/env python3
"""QC for the graded Roast clips. 'before' = original converted HLG->SDR with the same chain as the grader input.
Writes shorts/roast/qc/*.png contact sheets, qc/metrics.json and QC_REPORT.md."""
import json, os, sys, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grade as g

HERE = os.path.dirname(os.path.abspath(__file__))
QC = f'{HERE}/qc'
SAMPLE_FPS = 2
TW, TH = 480, 270


def frames_before(clip):
    return list(g.read_frames(f'{g.RAW}/IMG_{clip}.MOV', fps=SAMPLE_FPS, size=(TW * 2, TH * 2)))


def frames_after(clip):
    """graded mp4 -> same sampling; decoded as plain bt709 SDR (no tonemap)."""
    p = f'{g.OUT}/IMG_{clip}_graded.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-i', p, '-an', '-vf', f'fps={SAMPLE_FPS},scale={TW * 2}:{TH * 2}:flags=area:in_color_matrix=bt709:in_range=tv,format=gbrp16le',
           '-f', 'rawvideo', '-pix_fmt', 'gbrp16le', '-']
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10 ** 8)
    n = TW * 2 * TH * 2 * 2 * 3
    out = []
    while True:
        b = pr.stdout.read(n)
        if len(b) < n:
            break
        a = np.frombuffer(b, np.uint16).reshape(3, TH * 2, TW * 2).astype(np.float32) / 65535
        out.append(np.ascontiguousarray(a[[2, 0, 1]].transpose(1, 2, 0)))
    pr.wait()
    return out


def clip_metrics(frames):
    ys, faces, hues, hi, lo, sat, lm = [], [], [], [], [], [], []
    for f in frames:
        Y = g.luma(f)
        ys.append(Y.mean()); hi.append((Y > 0.97).mean() * 100); lo.append((Y < 0.02).mean() * 100)
        hsv = cv2.cvtColor(f, cv2.COLOR_RGB2HSV); sat.append(hsv[..., 1].mean())
        b = g.detect_face(cv2.resize(f, (TW, TH), interpolation=cv2.INTER_AREA))
        if b is None:
            continue
        b = tuple(v * 2 for v in b)
        s = g.face_stats(f, b)
        if s:
            faces.append(s)
            hues.append(s['hue'])
    med = lambda k: float(np.median([s[k] for s in faces])) if faces else float('nan')
    return dict(meanY=float(np.mean(ys)), p1=float(np.percentile(np.concatenate([[v] for v in ys]), 1)), clipped_pct=float(np.mean(hi)),
                crushed_pct=float(np.mean(lo)), sat=float(np.mean(sat)), faceY=med('Y'), faceL=med('L'), faceA=med('a'), faceB=med('b'),
                skin_hue=float(np.median(hues)) if hues else float('nan'), nfaces=len(faces))


def flicker(clip, path, hlg):
    """frame-to-frame mean luma delta at full frame rate, 480x270."""
    if hlg:
        gen = g.read_frames(path, size=(TW, TH))
    else:
        cmd = ['ffmpeg', '-v', 'error', '-i', path, '-an', '-vf', f'scale={TW}:{TH}:flags=area:in_color_matrix=bt709:in_range=tv,format=gbrp16le',
               '-f', 'rawvideo', '-pix_fmt', 'gbrp16le', '-']
        def gen_():
            pr = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10 ** 8); n = TW * TH * 6
            while True:
                b = pr.stdout.read(n)
                if len(b) < n:
                    break
                a = np.frombuffer(b, np.uint16).reshape(3, TH, TW).astype(np.float32) / 65535
                yield a[[2, 0, 1]].transpose(1, 2, 0)
        gen = gen_()
    m = np.array([g.luma(f).mean() for f in gen])
    d = np.abs(np.diff(m))
    # flicker = high-frequency luma energy: delta of delta (removes real motion drift)
    dd = np.abs(np.diff(m, 2))
    return dict(mean_dY=float(d.mean()), max_dY=float(d.max()), hf_ddY=float(dd.mean()), n=len(m))


def sheet(clip, bf, af, path):
    n = min(len(bf), len(af)); idx = np.linspace(0, n - 1, min(5, n)).astype(int)
    rows = []
    for tag, fr in (('before', bf), ('after', af)):
        r = [cv2.resize(fr[i], (320, 180), interpolation=cv2.INTER_AREA) for i in idx]
        im = (np.concatenate(r, 1) * 255).astype(np.uint8)
        cv2.putText(im, tag, (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
        rows.append(im)
    out = np.concatenate(rows, 0)
    cv2.putText(out, f'IMG_{clip}', (6, 360 - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
    cv2.imwrite(path, cv2.cvtColor(out, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_PNG_COMPRESSION, 9])


def main(clips):
    os.makedirs(QC, exist_ok=True)
    mpath = f'{QC}/metrics.json'
    M = json.load(open(mpath)) if os.path.exists(mpath) else {}
    mid = {}
    for c in clips:
        bf, af = frames_before(c), frames_after(c)
        M[c] = dict(before=clip_metrics(bf), after=clip_metrics(af),
                    flick_before=flicker(c, f'{g.RAW}/IMG_{c}.MOV', True), flick_after=flicker(c, f'{g.OUT}/IMG_{c}_graded.mp4', False))
        sheet(c, bf, af, f'{QC}/IMG_{c}_before_after.png')
        mid[c] = (bf[len(bf) // 2], af[len(af) // 2])
        print(c, json.dumps({k: {kk: round(vv, 3) if isinstance(vv, float) else vv for kk, vv in v.items()} for k, v in M[c].items() if k in ('after',)}), flush=True)
    json.dump(M, open(mpath, 'w'), indent=1)
    if set(g.ALL) <= set(M):
        overall(M)


def overall(M):
    cells = []
    for c in g.ALL:
        pb = f'{QC}/IMG_{c}_before_after.png'
        im = cv2.imread(pb)
        h, w = im.shape[:2]
        mid = im[:, w // 5 * 2:w // 5 * 3]  # middle sample, before over after
        cv2.putText(mid, c, (4, 346), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
        cells.append(mid)
    cols = 7
    while len(cells) % cols:
        cells.append(np.zeros_like(cells[0]))
    rows = [np.concatenate(cells[i:i + cols], 1) for i in range(0, len(cells), cols)]
    big = np.concatenate(rows, 0)
    big = cv2.resize(big, (big.shape[1] * 2 // 3, big.shape[0] * 2 // 3), interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{QC}/overall_before_after.png', big, [cv2.IMWRITE_PNG_COMPRESSION, 9])
    report(M)


def lab_delta(a, b):
    return [abs(a[k] - b[k]) for k in ('faceL', 'faceA', 'faceB')]


def report(M):
    L = ['# Roast grade QC report', '',
         'Source: iPhone HLG HDR HEVC 10-bit (bt2020/arib-std-b67), tone-mapped to SDR bt709 (mobius) then graded. "before" = same SDR conversion, ungraded.',
         'Face metrics = median over skin pixels in cheek/nose core of the detected face. Y = Rec.709 luma of gamma values (0-1). Clipped = luma > 0.97, crushed = luma < 0.02.', '',
         '## Per clip (before -> after)', '',
         '| clip | meanY | faceY | face L* | face a* | face b* | skin hue (HSV deg) | clipped % | crushed % | mean dY/frame | HF flicker ddY |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
    for c in g.ALL:
        b, a = M[c]['before'], M[c]['after']
        fb, fa = M[c]['flick_before'], M[c]['flick_after']
        f = lambda k, d=3: f'{b[k]:.{d}f} -> {a[k]:.{d}f}'
        L.append(f"| {c} | {f('meanY')} | {f('faceY')} | {f('faceL', 1)} | {f('faceA', 1)} | {f('faceB', 1)} | {f('skin_hue', 1)} | {f('clipped_pct', 2)} | {f('crushed_pct', 2)} | {fb['mean_dY']:.4f} -> {fa['mean_dY']:.4f} | {fb['hf_ddY']:.4f} -> {fa['hf_ddY']:.4f} |")
    L += ['', '## Cut-to-cut face deltas, script order (after grade; before in brackets)', '', '| cut | dL* | da* | db* | dFaceY | dMeanY |', '|---|---|---|---|---|---|']
    mx = np.zeros(3)
    for p, q in zip(g.SCRIPT_ORDER[:-1], g.SCRIPT_ORDER[1:]):
        da = lab_delta(M[p]['after'], M[q]['after']); db = lab_delta(M[p]['before'], M[q]['before'])
        mx = np.maximum(mx, da)
        L.append(f"| {p} -> {q} | {da[0]:.1f} ({db[0]:.1f}) | {da[1]:.1f} ({db[1]:.1f}) | {da[2]:.1f} ({db[2]:.1f}) | {abs(M[p]['after']['faceY'] - M[q]['after']['faceY']):.3f} ({abs(M[p]['before']['faceY'] - M[q]['before']['faceY']):.3f}) | {abs(M[p]['after']['meanY'] - M[q]['after']['meanY']):.3f} ({abs(M[p]['before']['meanY'] - M[q]['before']['meanY']):.3f}) |")
    L += ['', f'Max cut delta after grade: dL*={mx[0]:.1f}, da*={mx[1]:.1f}, db*={mx[2]:.1f}.', '']
    open(f'{HERE}/QC_REPORT.md', 'w').write('\n'.join(L))
    print('\n'.join(L))


if __name__ == '__main__':
    main(sys.argv[1:] or g.ALL)
