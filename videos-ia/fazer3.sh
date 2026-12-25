#!/bin/bash
# gera prontos/ep03.mp4 (precisa de CFM, ADORN, MUSICA e SONS, ver README)
set -euo pipefail
cd "$(dirname "$0")"; : "${CFM:?defina CFM}" "${ADORN:?defina ADORN}" "${MUSICA:?arquivo da música}" "${SONS:?pasta sounds do pacote game-sound-effects}"
ep=ep03; J=episodios/$ep.json; t=trabalho/$ep; mkdir -p $t/guia $t/crua $t/voz $t/video prontos
[ -f $t/guia/x.json ] || python3 src/voz.py $J $t/guia
[ -f $t/crua/x.json ] || GEMINI_CHAVES="${GEMINI_CHAVES:?arquivo com as chaves do Google AI Studio}" python3 src/voz_gemini.py $J $t/guia $t/crua
python3 src/casa/aperta.py $J $t/crua $t/voz   # tira pausas longas e acelera um pouco
node src/casa/render.mjs $J $t/voz $t/video
python3 src/casa/arranjo.py "$MUSICA" $t/video/tempo.json $t/musica.wav x 2.3048 .118 18.566   # compasso, início e melhor parte da música, em segundos
vira=$(python3 -c "import json;print(next(e['t'] for e in json.load(open('$t/video/tempo.json'))['ev'] if e['tipo']=='edit'))")
python3 src/casa/som.py $t/voz $t/video/tempo.json $t/som.wav $t/musica.wav "$SONS" "$vira" --nivel .5
bash src/juntar.sh $t/video $t/som.wav prontos/$ep.mp4
