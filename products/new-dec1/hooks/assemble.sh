#!/bin/bash
# usage: assemble.sh out.mp4 file:start:end:dur ...  (end=0 -> whole clip) -> each piece retimed to dur, 720x1280 24fps, concat, no audio
out=$1; shift; i=0; inputs=(); filt=""; labels=""
for p in "$@"; do IFS=: read f a b d <<< "$p"; L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  [ "$b" = "0" ] && b=$L; F=$(python3 -c "print($d/($b-$a))"); inputs+=(-i "$f")
  filt+="[$i:v]trim=$a:$b,setpts=(PTS-STARTPTS)*$F,scale=720:1280,fps=24,setsar=1,trim=0:$d,setpts=PTS-STARTPTS[v$i];"; labels+="[v$i]"; i=$((i+1)); done
ffmpeg -v error -y "${inputs[@]}" -filter_complex "${filt}${labels}concat=n=$i:v=1[v]" -map "[v]" -c:v libx264 -crf 14 -pix_fmt yuv420p "$out"
echo "$out $(ffprobe -v error -show_entries format=duration -of csv=p=0 $out)"
