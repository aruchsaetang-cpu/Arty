#!/bin/bash
# 1080p30 SDR proxy + 48k stereo wav per clip; resumable
R=/home/user/Arty/local_refs/health/raw; P=/home/user/Arty/local_refs/health/proxy; mkdir -p $P
for f in $R/*.MOV; do b=$(basename $f .MOV)
 [ -f $P/$b.mp4 ] && continue
 nice -n 10 ffmpeg -y -v error -threads 3 -i $f -map 0:v:0 -map 0:a:0 \
  -vf "fps=30,scale=1920:1080:flags=lanczos,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" \
  -c:v libx264 -preset veryfast -crf 14 -c:a pcm_s16le -ar 48000 $P/$b.tmp.mov && mv $P/$b.tmp.mov $P/$b.mov && touch $P/$b.mp4
 echo done $b
done
