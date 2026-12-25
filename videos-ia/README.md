# Vídeos: perguntas para as IAs, em Minecraft

`./fazer.sh ep01` gera `prontos/ep01.mp4` (1080x1920, 30 fps). Precisa de Node com Playwright/Chromium, Python 3 e ffmpeg.

Novo episódio com a mesma situação (um creeper chega e explode): copie `episodios/ep01.json`, troque as falas e rode com o novo nome.
O título, os textos de "morte" e os gestos ficam em `src/filme.js` (`interfaceTela`, `ATO`) e `src/timeline.mjs` (`MORTE`).

- `voz.py` vozes e tempo de cada palavra. `pitch` (tom) e `rate` (ritmo) de cada personagem ficam no JSON.
- `mundo.js` terreno e luz. `atores.js` personagens. `motor.js` shaders. `filme.js` câmera e atuação. `som.py` música e efeitos.

Texturas: jogo Minecraft (Mojang), baixadas pelo pacote npm `minecraft-assets`; não ficam neste repositório.
Paródia: as falas são inventadas. Não é um produto oficial de Minecraft.
