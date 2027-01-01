#!/bin/bash
# Monta tudo que o projeto baixa de fora. Pode rodar de novo: só refaz o que falta.
set -euo pipefail
cd "$(dirname "$0")"; F=$PWD/fontes; mkdir -p "$F"
for c in node npm python3 ffmpeg curl git; do command -v $c >/dev/null || { echo "falta instalar: $c"; exit 1; }; done
python3 -c "import numpy,scipy,PIL,edge_tts" 2>/dev/null || pip install numpy scipy pillow edge-tts || pip install --break-system-packages numpy scipy pillow edge-tts
[ -d "$F/npm/node_modules/game-sound-effects" ] || { mkdir -p "$F/npm"; (cd "$F/npm"; [ -f package.json ] || npm init -y >/dev/null; npm install --no-audit --no-fund --ignore-scripts three@0.188.0 minecraft-assets@1.19.0 skinview3d@3.4.2 @fontsource/pixelify-sans@5.3.1 game-sound-effects@0.2.5); }
# mods de móveis (versões exatas usadas até aqui)
mod(){ [ -d "$F/$1/.git" ] && [ -n "$(ls "$F/$1" 2>/dev/null)" ] && return; rm -rf "$F/$1"; git init -q "$F/$1"; git -C "$F/$1" fetch -q --depth 1 "https://github.com/$2" "$3"; git -C "$F/$1" checkout -q FETCH_HEAD; }
mod cfm MrCrayfish/MrCrayfishFurnitureMod 98ec3bc83b7aff5247da395d9411fde6b43e2350
mod adorn Juuxel/Adorn bf725968f65369602ca278d561af4c7cf8617180
[ -f skins/jogadores/sunny.png ] || python3 src/skins_jogadores.py skins/jogadores
node -e "require('playwright')" 2>/dev/null || { echo "falta o Playwright com Chromium: npm i -g playwright && npx playwright install chromium (e export NODE_PATH=\$(npm root -g))"; exit 1; }
echo "TUDO PRONTO. Teste: ./video.sh ep10_en exemplo && ./video.sh ep10_en fotos 4 .3 1,10 20,38 && abra trabalho/ep10_en/fotos.jpg"
