#!/bin/bash
# gera prontos/ep02.mp4 (precisa de CFM e ADORN, ver README)
set -euo pipefail
cd "$(dirname "$0")"; : "${CFM:?defina CFM}" "${ADORN:?defina ADORN}"
t=trabalho/ep02; mkdir -p $t/voz $t/video prontos
[ -f $t/voz/k.json ] || python3 src/voz.py episodios/ep02.json $t/voz
node src/casa/render.mjs episodios/ep02.json $t/voz $t/video
python3 src/casa/som.py $t/voz $t/video/tempo.json $t/som.wav
bash src/juntar.sh $t/video $t/som.wav prontos/ep02.mp4
