#!/bin/bash
# gera prontos/ep02.mp4 (precisa de CFM, ADORN, MUSICA e SONS, ver README)
set -euo pipefail
cd "$(dirname "$0")"; : "${CFM:?defina CFM}" "${ADORN:?defina ADORN}" "${MUSICA:?arquivo da música}" "${SONS:?pasta sounds do pacote game-sound-effects}"
ep=${1:-ep02}; t=trabalho/$ep; mkdir -p $t/voz $t/video prontos
mkdir -p $t/guia; [ -f $t/guia/k.json ] || python3 src/voz.py episodios/$ep.json $t/guia   # só dá o tempo das palavras
[ -f $t/voz/k.json ] || GEMINI_CHAVES="${GEMINI_CHAVES:?arquivo com as chaves do Google AI Studio}" python3 src/voz_gemini.py episodios/$ep.json $t/guia $t/voz
node src/casa/render.mjs episodios/$ep.json $t/voz $t/video   # retoma de onde parou; apague um bloco bNNNN.mp4 para refazê-lo
python3 src/casa/som.py $t/voz $t/video/tempo.json $t/som.wav "$MUSICA" "$SONS"
bash src/juntar.sh $t/video $t/som.wav prontos/$ep.mp4
