#!/bin/bash
# uso: fin.sh carpeta salida.mp4
set -e;cd $1;ls out/[0-9]*.mp4 | sort | sed "s#^#file '$PWD/#;s#\$#'#" > out/list.txt
ffmpeg -v error -y -f concat -safe 0 -i out/list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest "$2"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$2"
