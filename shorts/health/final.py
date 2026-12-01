"""Composite: intro + body + closing card + outro, alpha PNG graphics, subtitles; encode once; mux both exports.
  python3 shorts/health/final.py [video|mux]"""
import json, os, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__)); O=HERE+"/out"
man=json.load(open(O+"/gfx_manifest.json"))
mode=sys.argv[1] if len(sys.argv)>1 else "all"
if mode in("all","video"):
    ins=["-i",O+"/intro_user.mp4","-i",O+"/body_video.mp4","-i",O+"/close.mp4","-i",O+"/outro.mp4"]
    fc=["[0:v]fps=30,format=yuv420p,setsar=1[a0]","[1:v]fps=30,format=yuv420p,setsar=1[a1]","[2:v]fps=30,format=yuv420p,setsar=1[a2]","[3:v]fps=30,format=yuv420p,setsar=1[a3]","[a0][a1][a2][a3]concat=n=4:v=1:a=0[base]"]
    last="base"
    for k,m in enumerate(man):
        ins+=["-framerate","30","-start_number","1","-i",m["dir"]+"/%04d.png"]
        fc.append(f"[{k+4}:v]format=rgba,setpts=PTS-STARTPTS+{m['start']}/TB[g{k}]")
        fc.append(f"[{last}][g{k}]overlay=x={m['x']}:y={m['y']}:eof_action=pass:format=auto[o{k}]"); last=f"o{k}"
    fc.append(f"[{last}]ass={O}/subs.ass:fontsdir={HERE}/../gatsby/fonts,format=yuv420p[v]")
    cmd=["ffmpeg","-y","-v","error","-stats"]+ins+["-filter_complex",";".join(fc),"-map","[v]","-r","30","-c:v","libx264","-preset","medium","-crf","17","-profile:v","high","-pix_fmt","yuv420p",
        "-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-an",O+"/video_only.mp4"]
    subprocess.run(cmd,check=True)
if mode in("all","mux"):
    for src,dst in(("mix_music","Health_Final.mp4"),("mix_nomusic","Health_Final_No_Music.mp4")):
        subprocess.run(["ffmpeg","-y","-v","error","-i",O+"/video_only.mp4","-i",O+f"/{src}.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-ar","48000","-ac","2","-movflags","+faststart","-shortest",O+"/"+dst],check=True)
    print("exports done")
