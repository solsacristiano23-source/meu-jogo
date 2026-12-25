#!/bin/bash
# uso: ./fazer.sh ep01   -> prontos/ep01.mp4
set -euo pipefail
cd "$(dirname "$0")"; n=$1; t=trabalho/$n; mkdir -p "$t/voz" prontos
[ -n "${MODULOS:-}" ] || [ -d node_modules ] || npm install --ignore-scripts
python3 -c 'import edge_tts,scipy' 2>/dev/null || pip install edge-tts numpy scipy
if [ -z "$(ls "$t/voz")" ] || [ "episodios/$n.json" -nt "$t/voz" ]; then python3 src/voz.py "episodios/$n.json" "$t/voz"; touch "$t/voz"; rm -rf "$t/video"; fi
node src/render.mjs "episodios/$n.json" "$t/voz" "$t/video" --proc "$(nproc)"
python3 src/som.py "episodios/$n.json" "$t/voz" "$t/video/tempo.json" "$t/som.wav"
bash src/juntar.sh "$t/video" "$t/som.wav" "prontos/$n.mp4"
