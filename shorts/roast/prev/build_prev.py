# Roast preview, direction 1 "Trial of Nick Carraway" (~20s). usage: python build_prev.py
import subprocess, os
G='/home/user/Arty/local_refs/roast/graded/IMG_%d_graded.mp4'
OUT='/home/user/Arty/local_refs/roast/prev'; os.makedirs(OUT,exist_ok=True)
TITLE=1.3
# (clip, start, end, [(text, t0, t1)]) ; ^word^ = highlight
SEG=[(3434,0,5.15,[("I think you keep saying",0,1.4),("you ^DON'T JUDGE^ people,",1.6,2.7),("but you spend an entire ^BOOK^",2.85,4.34),("^JUDGING EVERYONE^",4.34,5.15)]),
(3435,0,4.0,[("Excuse me,",0,1.2),("I'm ^NOT JUDGING,^",1.8,2.6),("I'm just ^OBSERVING.^",3.04,4.0)]),
(3437,0,7.9,[("Observing,",0,1.1),("you moved to ^NEW YORK^",1.46,2.6),("to work in ^FINANCE,^",2.7,3.7),("but somehow you became",3.88,5.5),("^GATSBY^",5.5,6.02),("^PERSONAL RELATIONSHIP ASSISTANT.^",6.02,7.9)]),
(3447,3.8,5.95,[("and that's exactly",3.92,4.58),("^YOUR PROBLEM,^",4.58,5.4),("^NICK.^",5.52,5.95)])]
def ts(t): h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
ev=[];t=TITLE;parts=[];dur=0
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,Inter Display Black,86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,6,2,2,80,80,110,1
Style: Ttl,Inter Display Black,120,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,0,0,5,80,80,40,1
Style: Sub,Inter Display Black,44,&H0000D7FF,&H0000D7FF,&H00000000,&H00000000,0,0,0,0,100,100,14,0,1,0,0,5,80,80,40,1
Style: Stamp,Inter Display Black,170,&H003030E0,&H003030E0,&H00FFFFFF,&H00000000,0,0,0,0,100,100,4,-6,1,8,0,5,80,80,40,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ev.append(f"Dialogue: 0,{ts(0.15)},{ts(TITLE)},Ttl,,0,0,60,,{{\\fad(250,200)}}THE TRIAL OF\\NNICK CARRAWAY")
ev.append(f"Dialogue: 0,{ts(0.5)},{ts(TITLE)},Sub,,0,0,0,,{{\\pos(960,820)\\fad(300,200)}}EXHIBIT A")
for i,(c,a,b,caps) in enumerate(SEG):
    p=f"{OUT}/seg{i}.mp4"
    subprocess.run(["ffmpeg","-y","-v","error","-ss",str(a),"-t",str(b-a),"-i",G%c,"-vf","fps=30,scale=1920:1080,format=yuv420p","-c:v","libx264","-crf","18","-preset","veryfast","-c:a","aac","-ar","48000","-ac","2",p],check=True)
    parts.append(p)
    for tx,t0,t1 in caps:
        t0-=a;t1-=a
        tx=tx.replace("^","\x01");segs=tx.split("\x01")
        out="".join((f"{{\\c&H0000D7FF&}}{s}{{\\c&HFFFFFF&}}" if k%2 else s) for k,s in enumerate(segs))
        ev.append(f"Dialogue: 0,{ts(t+t0)},{ts(t+t1)},Cap,,0,0,0,,{{\\fad(60,60)}}{out}")
    t+=b-a
total=t
ev.append(f"Dialogue: 1,{ts(total-1.3)},{ts(total)},Stamp,,0,0,0,,{{\\fad(80,0)\\frz-6\\t(0,150,\\fscx100\\fscy100)\\fscx140\\fscy140}}GUILTY")
open(f"{OUT}/cap.ass","w").write(hdr+"\n".join(ev)+"\n")
# title card
subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi","-i",f"color=c=0x0b0b0d:s=1920x1080:r=30:d={TITLE}","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t",str(TITLE),"-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac",f"{OUT}/title.mp4"],check=True)
open(f"{OUT}/list.txt","w").write("".join(f"file '{x}'\n" for x in [f"{OUT}/title.mp4"]+parts))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"{OUT}/list.txt","-c:v","libx264","-crf","18","-preset","veryfast","-c:a","aac","-ar","48000",f"{OUT}/cat.mp4"],check=True)
# music bed + sfx
af=(""
 f"aevalsrc='0.5*sin(2*PI*55*t)+0.35*sin(2*PI*82.4*t)+0.2*sin(2*PI*110.5*t)':s=48000:d={total},lowpass=f=300,tremolo=f=0.15:d=0.4,aformat=channel_layouts=stereo,volume=0.07,afade=t=in:d=1.5,afade=t=out:st={total-1.5}:d=1.5[bed];"
 f"aevalsrc='0.9*sin(2*PI*45*t)*exp(-5*t)':s=48000:d=1.2,volume=0.55,adelay=100|100[hit1];"
 f"aevalsrc='0.9*sin(2*PI*38*t)*exp(-4*t)+0.3*sin(2*PI*90*t)*exp(-9*t)':s=48000:d=1.3,volume=0.6,adelay={int((total-1.3)*1000)}|{int((total-1.3)*1000)}[hit2];"
 f"[0:a][bed]amix=inputs=2:duration=first:normalize=0[a1];[a1][hit1]amix=inputs=2:duration=first:normalize=0[a2];[a2][hit2]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8[aout]")
subprocess.run(["ffmpeg","-y","-v","error","-i",f"{OUT}/cat.mp4","-filter_complex",af,"-vf",f"ass={OUT}/cap.ass:fontsdir=/home/user/Arty/shorts/gatsby/fonts","-map","0:v","-map","[aout]","-c:v","libx264","-crf","18","-preset","veryfast","-c:a","aac","-b:a","192k","-t",str(total),f"{OUT}/Roast_preview_20s.mp4"],check=True)
print(total)
