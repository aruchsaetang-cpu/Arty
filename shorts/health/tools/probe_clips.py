"""A. Inspect every raw clip: ffprobe facts -> clips.json, 16 kHz mono wav for Whisper, low-res SDR proxy, contact sheet.
Resumable (skips outputs that exist).   python3 shorts/health/tools/probe_clips.py"""
import glob, json, os, subprocess
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(HERE, "../../local_refs/health/raw")
WORK = os.path.join(HERE, "../../local_refs/health/work")      # git-ignored intermediates
os.makedirs(WORK, exist_ok=True)
# HLG (arib-std-b67, bt2020) -> SDR bt709. Same chain as the final render (render_cuts.py).
TONEMAP = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=203,format=gbrpf32le,"
           "zscale=p=bt709,tonemap=mobius:param=0.35:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")

def probe(f):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    a = [s for s in j["streams"] if s["codec_type"] == "audio"]
    rot = 0
    for sd in v.get("side_data_list", []):
        if "rotation" in sd: rot = sd["rotation"]
    rot = int(v.get("tags", {}).get("rotate", rot))
    num, den = map(int, v["avg_frame_rate"].split("/"))
    return dict(file=os.path.basename(f), w=v["width"], h=v["height"], rotation=rot, codec=v["codec_name"],
                pix_fmt=v["pix_fmt"], transfer=v.get("color_transfer"), r_fps=v["r_frame_rate"], avg_fps=round(num / den, 3),
                nb_frames=int(v.get("nb_frames", 0)), dur=float(j["format"]["duration"]),
                audio=[dict(codec=s.get("codec_name", "unknown"), ch=s.get("channels"), sr=s.get("sample_rate")) for s in a],
                created=j["format"].get("tags", {}).get("com.apple.quicktime.creationdate"))

def run(cmd):
    subprocess.run(cmd, check=True)

out = []
for f in sorted(glob.glob(os.path.join(RAW, "*.MOV"))):
    info = probe(f); out.append(info); b = info["file"][:-4]
    wav = os.path.join(WORK, b + "_16k.wav")
    if not os.path.exists(wav):
        run(["ffmpeg", "-v", "error", "-y", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", "16000", wav])
    wav48 = os.path.join(WORK, b + "_48k.wav")
    if not os.path.exists(wav48):
        run(["ffmpeg", "-v", "error", "-y", "-i", f, "-map", "0:a:0", "-c:a", "pcm_f32le", "-ar", "48000", wav48])
    prox = os.path.join(WORK, b + "_proxy.mp4")
    if not os.path.exists(prox):
        run(["nice", "-n", "19", "ffmpeg", "-v", "error", "-y", "-threads", "2", "-i", f, "-map", "0:v:0", "-map", "0:a:0",
             "-vf", "fps=10,scale=640:-2:flags=bilinear," + TONEMAP, "-c:v", "libx264", "-preset", "veryfast", "-crf", "24",
             "-c:a", "aac", "-b:a", "96k", prox + ".tmp.mp4"])
        os.replace(prox + ".tmp.mp4", prox)
    sheet = os.path.join(WORK, b + "_sheet.jpg")
    if not os.path.exists(sheet):
        n = 24; step = max(info["dur"] / n, 0.1)
        run(["ffmpeg", "-v", "error", "-y", "-i", prox, "-vf",
             f"fps=1/{step:.3f},scale=320:-2,drawtext=text='%{{pts\\:hms}}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=6x4",
             "-frames:v", "1", sheet])
    print(info["file"], info["w"], "x", info["h"], "rot", info["rotation"], info["avg_fps"], "fps", f'{info["dur"]:.1f}s', flush=True)
json.dump(out, open(os.path.join(HERE, "clips.json"), "w"), indent=1)
