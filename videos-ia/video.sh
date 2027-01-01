#!/bin/bash
# Cada etapa de um vídeo. uso: ./video.sh EPISODIO ETAPA [...]
#   exemplo                      copia as vozes prontas do ep10 (para testar sem chave)
#   vozes [ids]                  grava as falas (precisa de GEMINI_CHAVES=arquivo com uma chave por linha)
#   grade BPM VIRADA JSON CAUDA  prende as falas na batida (ver GUIA)
#   fotos COLUNAS ESCALA "t1,t2" "t3,t4" ...   até 4 grupos, rodam juntos -> trabalho/EP/fotos.jpg
#   valida A-B ...               acusa quem entra em bloco (também: piscas, dentro, juntos, pes); sem linha = tudo certo
#   grava                        renderiza tudo (retoma; apague video/bNNNN.mp4 para refazer 1,5 s)
#   som MUSICA                   mixa vozes, música e efeitos
#   junta                        prontos/EP.mp4 + conferência de piscadas, volume e folha de quadros
set -euo pipefail
cd "$(dirname "$0")"; F=$PWD/fontes; ep=$1; et=$2; shift 2; t=trabalho/$ep; J=episodios/$ep.json; mkdir -p $t/voz $t/ref prontos
export MODULOS=$F/npm/node_modules CFM=$F/cfm/src/main/resources/assets/cfm ADORN=$F/adorn
R="node src/casa/render.mjs $J $t/voz"
case $et in
 exemplo) cp ../exemplo_ep10/vozes/* $t/voz/;;
 vozes) python3 src/voz.py $J $t/ref "$@"; : "${GEMINI_CHAVES:?aponte o arquivo das chaves}"; python3 src/voz_gemini.py $J $t/ref $t/voz "$@";;
 grade) python3 src/casa/grade.py $J $t/voz "$@";;
 fotos) c=$1; e=$2; shift 2; D=$t/fotos; rm -rf $D; mkdir -p $D; i=0
   for g in "$@"; do i=$((i+1)); ($R $D/$i --foto $g --proc 1 --escala $e 2>&1 | cut -c1-500 | head -8; mv $D/$i/f_*.jpg $D/) & done; wait; python3 ferramentas/folha.py $D $t/fotos.jpg $c; echo $t/fotos.jpg;;
 valida) for z in "$@"; do ($R $t/valida$z --valida $z 2>&1 | head -15 | cut -c1-250; echo "fim $z") & done; wait;;
 grava) $R $t/video --proc ${PROC:-4};;
 som) [ -f $t/voz/riso1.mp3 ] || cp ferramentas/riso1.mp3 $t/voz/; python3 src/casa/arranjo_festa.py "$1" $t/video/tempo.json $t/arr.wav; python3 src/casa/som.py $t/voz $t/video/tempo.json $t/som.wav $t/arr.wav $MODULOS/game-sound-effects/public/sounds --pronta;;
 junta) o=prontos/$ep.mp4; bash src/juntar.sh $t/video $t/som.wav $o; ffprobe -v error -show_entries format=duration -of csv=p=0 $o; python3 ferramentas/pisca.py $o
   ffmpeg -hide_banner -i $o -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2; ffmpeg -v error -y -i $o -vf "fps=1,scale=170:-1,tile=13x5" -frames:v 1 $t/folha.jpg; echo "$o  $t/folha.jpg";;
 *) sed -n 2,12p "$0"; exit 1;;
esac
