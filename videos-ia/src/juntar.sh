#!/bin/bash
# junta blocos + som: juntar.sh pastaVideo som.wav saida.mp4
set -euo pipefail
d=$(realpath "$1"); for f in "$d"/b*.mp4; do echo "file '$f'"; done > "$d/lista.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$d/lista.txt" -i "$2" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
