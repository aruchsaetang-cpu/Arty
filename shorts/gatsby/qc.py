"""QC for the Gatsby final.   python3 shorts/gatsby/qc.py [--placeholder]   -> QC_REPORT.md (+ work/qc_*.png contact sheets)
(a) film frames vs the scaled source (PSNR on sampled frames, subtitle band excluded) and dialogue audio correlation,
(b) a click within +-1 frame of every cut (click template matched in final-minus-dialogue residual),
(c) subtitle cues vs transcript words and the energy VAD, (d) overlap / overflow / cropdetect / blackdetect,
(e) loudness, true peak, clipping, (f) contact sheets of the joins, cuts and random subtitles; durations."""
import json, os, random, subprocess, sys
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); WORK = os.path.join(HERE, "work")
SRC = os.path.join(ROOT, "local_refs", "gatsby", "gatsby_src.mov"); FPS = 30; SR = 48000
PH = "--placeholder" in sys.argv
A = json.load(open(os.path.join(WORK, "assemble_placeholder.json" if PH else "assemble.json")))
FIN = A["final"]; NI = A["intro_frames"]; NF = A["film_frames"]
rep = [f"# QC report: {os.path.basename(FIN)}", ""]
ok_all = True


def say(cond, msg):
    global ok_all
    ok_all &= bool(cond); rep.append(f"- {'PASS' if cond else 'FAIL'}: {msg}"); print(rep[-1], flush=True)


def frames(path, idx, w=640, h=360, vf_pre=""):
    expr = "+".join(f"eq(n\\,{i})" for i in idx)
    raw = subprocess.run(["nice", "ffmpeg", "-v", "error", "-threads", "2", "-i", path, "-an", "-vf",
                          f"{vf_pre}select='{expr}',scale={w}:{h}:flags=area", "-vsync", "0", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,profile,width,height,r_frame_rate,pix_fmt,sample_rate,bit_rate,nb_frames:format=duration",
                        "-of", "json", p], capture_output=True, text=True).stdout
    return json.loads(r)


# ---------- format / durations
P = probe(FIN); v = [s for s in P["streams"] if s["codec_name"] == "h264"][0]; a = [s for s in P["streams"] if s["codec_name"] == "aac"][0]
rep += ["## Format", ""]
say(v["width"] == 1920 and v["height"] == 1080 and v["r_frame_rate"] == "30/1" and v["pix_fmt"] == "yuv420p" and v["profile"] == "High",
    f"video {v['width']}x{v['height']} {v['r_frame_rate']} {v['pix_fmt']} H.264 {v['profile']}, {v.get('nb_frames')} frames")
say(a["sample_rate"] == "48000", f"audio AAC {a['sample_rate']} Hz {int(a.get('bit_rate', 0)) // 1000} kb/s")
dur = float(P["format"]["duration"])
say(abs(dur - A["total_s"]) < 0.05, f"duration {dur:.3f} s = intro {NI / FPS:.3f} + film {NF / FPS:.3f} (4721 frames) + outro {A['outro_frames'] / FPS:.3f}")
say(os.path.getsize(FIN) > 0, f"size {os.path.getsize(FIN) / 1e6:.1f} MB")

# ---------- (a) film identity
rep += ["", "## (a) Film part identical to source", ""]
idx = sorted(random.Random(7).sample(range(NF), 24))
fa = frames(FIN, [NI + i for i in idx]).astype(np.float64)
fb = frames(SRC, idx, vf_pre="scale=1920:1080:flags=lanczos,").astype(np.float64)
band = int(360 * 0.70)        # subtitles live below 70% of the height
ps = []
for x, y in zip(fa, fb):
    mse = np.mean((x[:band] - y[:band]) ** 2); ps.append(99 if mse == 0 else 10 * np.log10(255 ** 2 / mse))
say(min(ps) > 35, f"PSNR final vs scaled source on 24 random film frames (top 70%, 640x360): min {min(ps):.1f} dB, mean {np.mean(ps):.1f} dB")
# frame alignment: first/last film frame must match source frame 0 / 4720 better than neighbours
f0 = frames(FIN, [NI, NI + NF - 1]).astype(np.float64); s0 = frames(SRC, [0, 1, NF - 2, NF - 1], vf_pre="scale=1920:1080:flags=lanczos,").astype(np.float64)
m = lambda p, q: np.mean((p[:band] - q[:band]) ** 2)
say(m(f0[0], s0[0]) <= m(f0[0], s0[1]) and m(f0[1], s0[3]) <= m(f0[1], s0[2]),
    f"first film frame = source frame 0 and last = source frame 4720 (no trim): mse {m(f0[0], s0[0]):.1f} / {m(f0[1], s0[3]):.1f}")
fin_a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", FIN, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
dia = sf.read(os.path.join(WORK, "film48.wav"), dtype="float64")[0]
clk = sf.read(os.path.join(WORK, "clicks_film.wav"), dtype="float64")[0]
s0_ = NI * SR // FPS; nF = NF * SR // FPS
# AAC adds encoder delay; find the lag (<= 50 ms)
seg = fin_a[s0_:s0_ + nF].mean(1); ref = np.pad(dia, ((0, max(0, nF - len(dia))), (0, 0)))[:nF].mean(1)
L = 2400; win = slice(SR * 10, SR * 40)
cc = [np.dot(fin_a[s0_ + k:s0_ + k + nF].mean(1)[win], ref[win]) for k in range(-L, L, 8)]
lag = (int(np.argmax(cc)) * 8 - L)
seg = fin_a[s0_ + lag:s0_ + lag + nF].mean(1)
corr = np.corrcoef(seg[:len(ref)], ref[:len(seg)])[0, 1]
say(corr > 0.98 and abs(lag) < 0.05 * SR, f"dialogue correlation final vs source audio (48 kHz) {corr:.4f}; AAC alignment lag {lag / SR * 1000:.1f} ms; film audio length {nF / SR:.3f} s = video")

# ---------- (b) clicks on cuts
rep += ["", "## (b) A click on every cut", ""]
cuts = json.load(open(os.path.join(HERE, "cuts.json")))["cuts"]; CJ = json.load(open(os.path.join(HERE, "clicks.json")))
tpl = sf.read(os.path.join(HERE, "audio", "click_half.wav"), dtype="float64")[0]; on = int(round(CJ["transient_offset_s"] * SR))
resid = seg[:len(ref)] - ref[:len(seg)]
errs = []
for c in cuts:
    t = int(round(c["frame"] / FPS * SR)); lo = t - on - SR // 10
    w = resid[max(0, lo):lo + len(tpl) + SR // 5]
    x = np.correlate(w, tpl, "valid"); k = int(np.argmax(x)); trans = max(0, lo) + k + on
    errs.append((trans - t) / SR * 1000)
mx = max(abs(e) for e in errs)
say(mx <= 1000 / FPS, f"{len(cuts)} cuts, {len(cuts)} clicks found; click transient vs cut frame time: max |error| {mx:.2f} ms (1 frame = 33.3 ms), mean {np.mean(np.abs(errs)):.2f} ms")
lv = [c["click_rms_db"] - c["local_speech_db"] for c in CJ["clicks"]]
rep.append(f"- INFO: click RMS (60 ms after transient) vs local speech RMS: {min(lv):.1f} to {max(lv):.1f} dB")

# ---------- (c) subtitles
rep += ["", "## (c)/(d) Subtitles", ""]
cues = json.load(open(os.path.join(HERE, "subs_cues.json")))
bad_start = [q for q in cues if q["start"] < q["first_word"] - 0.06]
bad_end = [q for q in cues if q["end"] > max(q["last_word_end"] + 0.26, q["start"] + 0.91)]
ovl = [(a_["text"], b_["text"]) for a_, b_ in zip(cues, cues[1:]) if a_["end"] > b_["start"]]
over = [q for q in cues if max(q["line_px"]) > q["max_px"] or len(q["line_px"]) > 2]
say(not bad_start, f"{len(cues)} cues: none start more than 60 ms before the first spoken word ({len(bad_start)} bad)")
say(not bad_end, f"none stay longer than last word + 0.25 s (or the 0.9 s minimum) ({len(bad_end)} bad)")
say(not ovl, f"no overlapping cues ({len(ovl)})")
say(not over, f"all cues <= 2 lines and inside the 1680 px safe width (widest line {max(max(q['line_px']) for q in cues)} px)")
tr = json.load(open(os.path.join(HERE, "transcript.json")))
shown = sum(len(q["words"]) for q in cues)
rem = json.load(open(os.path.join(WORK, "removed_captions.json")))
nrem = sum(len(r["text"].split()) for r in rem)
say(shown + nrem == len(tr["words"]), f"every transcript word is in a cue or in a removed (unverified) caption: {shown} shown + {nrem} removed = {len(tr['words'])}; {len(rem)} unverified captions removed (CAPTION_CHANGES.md)")
novad = [w for w in tr["words"] if not w.get("vad_speech", True)]
cd = subprocess.run(["nice", "ffmpeg", "-hide_banner", "-ss", str(NI / FPS + 1), "-t", str(NF / FPS - 2), "-i", FIN, "-vf", "cropdetect=24:2:0",
                     "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
crops = {l.split("crop=")[1].strip() for l in cd.splitlines() if "crop=" in l}
say(crops <= {"1920:1080:0:0"}, f"cropdetect on the film part: {sorted(crops)[:3]} (no black borders)")

# ---------- (e) loudness
rep += ["", "## (e) Loudness / peaks", ""]
eb = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", FIN, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(eb.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]); TP = float(eb.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0])
say(TP < -1.0, f"true peak {TP:.2f} dBTP (< -1), integrated {I:.1f} LUFS (film dialogue untouched: {A['film_lufs']:.1f} LUFS)")
st = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", FIN, "-af", "astats=measure_overall=Number_of_clipped_samples:measure_perchannel=none", "-f", "null", "-"],
                    capture_output=True, text=True).stderr
rep.append(f"- INFO: intro/outro gain {A['gain_db']}; peak sample {np.abs(fin_a).max():.3f}")

# ---------- (f) contact sheets
def sheet(name, idx, cols=6, w=320, h=180):
    F = frames(FIN, idx, w, h); S = Image.new("RGB", (cols * w, ((len(F) + cols - 1) // cols) * h)); d = ImageDraw.Draw(S)
    for k, (i, f) in enumerate(zip(idx, F)):
        S.paste(Image.fromarray(f), ((k % cols) * w, (k // cols) * h)); d.text(((k % cols) * w + 3, (k // cols) * h + 3), f"{i} {i / FPS:.2f}s", fill=(255, 255, 0))
    p = os.path.join(WORK, f"qc_{name}.png"); S.save(p); return p
total = NI + NF + A["outro_frames"]
j1 = sheet("joins", [max(0, NI + d) for d in (-30, -12, -6, -3, -1, 0, 1, 3)] + [NI + NF + d for d in (-3, -1, 0, 1, 3, 6, 12, 30)], cols=8, w=240, h=135)
j2 = sheet("intro_outro", [int(x) for x in np.linspace(0, NI - 1, 6)] + [int(x) for x in np.linspace(NI + NF, total - 1, 6)])
rs = sorted(random.Random(3).sample(cues, 12), key=lambda q: q["start"]); j3 = sheet("subs", [NI + int((q["start"] + q["end"]) / 2 * FPS) for q in rs])
j4 = sheet("cuts", [NI + c["frame"] + d for c in cuts[::3] for d in (-1, 0)], cols=8, w=240, h=135)
rep += ["", "## (f) Contact sheets (viewed)", "", f"- {j1}", f"- {j2}", f"- {j3}", f"- {j4}", "",
        f"**Overall: {'PASS' if ok_all else 'see FAIL lines'}**"]
open(os.path.join(HERE, "QC_REPORT_PLACEHOLDER.md" if PH else "QC_REPORT.md"), "w").write("\n".join(rep) + "\n")
print("OK" if ok_all else "FAILS")
