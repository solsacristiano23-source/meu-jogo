# Vídeos: perguntas para as IAs, em Minecraft

`./fazer.sh ep01` gera `prontos/ep01.mp4` (1080x1920, 30 fps). Precisa de Node com Playwright/Chromium, Python 3 e ffmpeg.

Novo episódio com a mesma situação (um creeper chega e explode): copie `episodios/ep01.json`, troque as falas e rode com o novo nome.
O título, os textos de "morte" e os gestos ficam em `src/filme.js` (`interfaceTela`, `ATO`) e `src/timeline.mjs` (`MORTE`).

- `voz.py` vozes e tempo de cada palavra. `pitch` (tom) e `rate` (ritmo) de cada personagem ficam no JSON.
- `mundo.js` terreno e luz. `atores.js` personagens. `motor.js` shaders. `filme.js` câmera e atuação. `som.py` música e efeitos.

Texturas: jogo Minecraft (Mojang), baixadas pelo pacote npm `minecraft-assets`; não ficam neste repositório.
Paródia: as falas são inventadas. Não é um produto oficial de Minecraft.

## Versão nova: só jogadores (imagens)

`node src/imagens.mjs pasta` gera os quadros de `src/cenas.js`: sem texto, com o painel de logos e um círculo vermelho em quem fala.

- `skins/*.png` skins 64x64 desenhadas por `src/skins.py`; servem no próprio Minecraft. `jogador.js` é o modelo e os movimentos.
- Narrador: só a voz (Antônio), nunca aparece em cena; enquanto ele fala, nenhuma logo fica marcada.
- Personalidades: Grok é o fodão que protege a galera; Claude age como uma pessoa normal; DeepSeek é patriota; ChatGPT é animado e tem plano para tudo; Gemini é curioso e confia em tudo que pesquisa.
- `logos/` marcas das empresas (pacote npm `@lobehub/icons-static-svg`).

## Episódio 2: "A porta às 3 da manhã" (`src/casa/`)

`./fazer2.sh` gera `prontos/ep02.mp4`. Antes, baixe os dois mods de decoração e aponte as pastas:

- `CFM` = `src/main/resources/assets/cfm` de https://github.com/MrCrayfish/MrCrayfishFurnitureMod (GPL v3)
- `ADORN` = raiz de https://github.com/Juuxel/Adorn (MIT)

Os modelos dos mods são lidos dessas pastas e não ficam neste repositório. Ponha o crédito dos dois na descrição do vídeo.

- `modelos.mjs` lê modelos de bloco (jogo e mods). `luz.js` luz de interiores e noite. `props.js` celular, TV, cama, cadeado, ábaco, ring light...
- `porta.js` casas, atuação e câmera, presas às palavras da fala. `tempo.mjs` duração. `som.py` trilha e efeitos.
- `node src/casa/render.mjs ep voz saida --foto takes` tira uma foto de cada cena, para conferir antes de renderizar.
