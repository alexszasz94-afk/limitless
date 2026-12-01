#!/bin/bash
# usage: montage.sh <i> ; uses out/g<i>.mp4, original audio of ref<i>, captions out/c<i>a.png / c<i>b.png
cd "$(dirname "$0")/.."
i=$1
case $i in 1) R=ref; T=11.5;; 2) R=ref2; T=10.83;; 3) R=ref3; T=10.17;; 4) R=ref4; T=12.17;; 5) R=ref5; T=11.42;; esac
G=out/g$i.mp4
L=$(python3 -c "import subprocess as s;f=lambda p:float(s.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout);print(round(min(f('$G'),f('$R/original.mp4'))-0.05,2))")
ffmpeg -v error -y -i $G -i $R/original.mp4 -i out/c${i}a.png -i out/c${i}b.png -filter_complex "[0:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1[v0];[v0][2:v]overlay=0:0:enable='lt(t,$T)'[v1];[v1][3:v]overlay=0:0:enable='gte(t,$T)'[v];[1:a]atrim=0:$L,asetpts=PTS-STARTPTS,afade=t=out:st=$(echo "$L-0.3"|bc):d=0.3[a]" -map "[v]" -map "[a]" -t $L -c:v libx264 -profile:v high -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out/puffy-v$i.mp4 && echo "out/puffy-v$i.mp4 $L s"
