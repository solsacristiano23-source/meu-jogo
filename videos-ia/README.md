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

- `skins/*.png` skins 64x64 (as IAs vêm de `src/skins2.py skins`, com as logos em relevo; ladrão e vovó, de `src/skins.py`; as primeiras das IAs estão em `skins/v1`); servem no próprio Minecraft. `jogador.js` é o modelo e os movimentos.
- Narrador: só a voz (Antônio), nunca aparece em cena; enquanto ele fala, nenhuma logo fica marcada.
- Personalidades: Grok é o fodão que protege a galera; Claude age como uma pessoa normal; DeepSeek é patriota; ChatGPT é animado e tem plano para tudo; Gemini é curioso e confia em tudo que pesquisa.
- `logos/` marcas das empresas (pacote npm `@lobehub/icons-static-svg`).

## Episódio 2: "A porta às 3 da manhã" (`src/casa/`)

`./fazer2.sh` gera `prontos/ep02.mp4`. Antes, baixe e aponte:

- `CFM` = `src/main/resources/assets/cfm` de https://github.com/MrCrayfish/MrCrayfishFurnitureMod (GPL v3)
- `ADORN` = raiz de https://github.com/Juuxel/Adorn (MIT)
- `MUSICA` = arquivo da música de fundo (não fica neste repositório)
- `SONS` = `public/sounds` do pacote npm `game-sound-effects` (gravações CC0)

Arquivos:

- `../voz_gemini.py` vozes do Google AI Studio (`vozesGemini` no JSON: voz, jeito de falar e ritmo). As chaves ficam num arquivo fora do projeto, apontado por `GEMINI_CHAVES`. Plano grátis: 10 falas por dia, por chave e modelo; o original fica guardado em `*.bruto.npy`.
- `../skins.py` desenha as skins, com sombreado e dobras de roupa.
- `ator.js` simula um jogador: aceleração, cabeça antes do corpo, colisão com blocos, braços com peso, objetos carregados.
- `cenarios.js` rua e casas. `porta.js` direção: o que cada um faz em cada tomada e a câmera, presos às palavras da fala.
- `luz.js` luz, sombra, céu e física das plantas (vento, entortar com quem passa, voltar balançando). Planta só nasce onde não encosta em nada. `props.js` objetos. `modelos.mjs` lê os modelos do jogo e dos mods. `ceu.py` monta o céu.
- `som.py` vozes, música e efeitos gravados. Nenhum efeito é sintetizado.

Conferir antes de renderizar (`node src/casa/render.mjs ep voz saida ...`):

- `--foto 5,12.3` fotos nesses segundos. `--valida 0-30` acusa quem entra em bloco. `--valida piscas` acusa faces que piscam (casas, objetos e personagens). `--valida dentro` acusa objeto dentro de objeto.

Créditos para a descrição do vídeo:

- Lua: "FullMoon2010", Gregory H. Revera, CC BY-SA 3.0 (Wikimedia Commons)
- Retrato: "Xi Jinping 2019", Vice-Presidência da República, CC BY 2.0 (Wikimedia Commons)
- Móveis: MrCrayfish's Furniture Mod (GPL v3) e Adorn (MIT). Mapa de estrelas: three-globe (MIT)

## Edit do final e som
- `EDIT` em `src/casa/tempo.mjs` (batida, quantidade) e `edit()`/`efeito()` em `src/casa/porta.js`: cortes na batida, câmera lenta, zoom, brilho nos olhos. A explosão da música (segundo 103,07) cai no começo dela.
- `src/casa/som.py`: todas as vozes saem no mesmo volume e a música fica em volume fixo, sem reagir às falas.

## Outro idioma e legenda
- `episodios/ep02_en.json`: versão em inglês. `idioma: en` troca o pedido de voz, `marcas` liga cada palavra que comanda a animação à palavra equivalente, `legenda: true` mostra uma palavra por vez (Montserrat, licença OFL em `midia/`).
- `./fazer2.sh ep02_en` gera `prontos/ep02_en.mp4`.

## Foto do canal
- `node src/canal.mjs quadrada.png redonda.png` (com `MODULOS`).

## Música própria
- `musica.py tempo.json TR808WAV ORQUESTRA saida.wav` compõe a trilha presa à batida da edit, uma levada só do começo ao fim. Gravações: TR-808 (npm `@fluid-music/tr-808`) e orquestra VSCO-2-CE, CC0 (npm `@minicut/music-samples-1` e `-2`). Mixar com `som.py ... saida.wav SONS <segundo da edit> --edit 3.6 --nivel .35`.
- Short com mais de 1 minuto e música reivindicada é bloqueado pelo YouTube, mesmo que só um trecho use a música. `som.py --musica-em k` faz a música entrar só nesse personagem.
- Vocal sem letra: vogais em `midia/vocal`, afinadas na melodia dentro de `musica.py` (precisa de `pip install pyworld setuptools`).

## ep03: Duas Terras, um botão
- `episodios/ep03.json`: falas, ordem do painel, ritmo da edit e ajustes de cada voz (`aperta`). `src/casa/incursao.js`: cenários (terraço, Muralha, espaço, nuvens) e direção.
- `./fazer3.sh` gera `prontos/ep03.mp4`. A música é do usuário e não fica no repositório.
- `episodios/ep03_en.json`: versão em inglês. `marcas` liga cada deixa da direção à palavra em inglês; o celular troca de idioma por `idioma`; `gente` aponta os movimentos da rua montados para esse tempo.
- Texturas dos blocos: pacote [Faithful 64x](https://faithfulpack.net) ([licença](https://faithfulpack.net/license)), lido de `FAITHFUL=.../textures/block`; sem ele, usa as do jogo. O pacote não fica no repositório e o crédito com link vai na descrição do vídeo. Lateral gramada, folhas fofas e água animada seguem a ideia dos mods Better Grass e Better Leaves.
- `midia/terra.jpg`: Blue Marble (NASA, domínio público), via pacote `three-globe`.

## ep04: Cinco IAs, quatro vagas
- `episodios/ep04.json`: falas e ritmo das duas edits. `src/casa/nave.js`: cidade, plataforma, nave de quatro bancos e direção.
- O vazio que apaga o mundo bloco por bloco fica no shader (`VAZ` em `src/casa/luz.js`) e usa as rachaduras do próprio jogo (`destroy_stage`). `S.vaz` diz até onde ele chegou; `S.racha` racha blocos do chão.
- `src/casa/arranjo_nave.py`: escolhe os trechos da música do usuário (ela não fica no repositório) e põe as duas explosões nas duas edits. Depois: `som.py ... --pronta`.
- Texturas: Faithful 64x, https://faithfulpack.net (crédito obrigatório na descrição).
- `episodios/ep04_en.json`: versão em inglês (`marcas` liga cada deixa à palavra em inglês; `idioma` troca a tela da live). `src/casa/pausas.py` aperta ou abre as pausas de uma fala gravada.
- `episodios/ep05.json` + `src/casa/herois.js`: "Você lutaria contra os vilões?" (por enquanto só as imagens das cenas). `src/skins3.py skins` desenha vilões, Grok rasgado e hologramas.

## ep06: Agora tem silêncio
- `episodios/ep06.json` + `src/casa/onibus.js`: rua que se repete, ônibus, balcão, praia, mar e ilha. O barco e o papagaio são os modelos do jogo.
- `src/skins4.py skins`: o menino e o homem do ônibus. Em `skins2.py`, `assenta` impede pixel solto levantado: só peça inteira fica em relevo, e as logos são estampa.
- `src/casa/arranjo_onibus.py musica tempo.json arr.wav` e depois `som.py ... arr.wav sons --pronta`. O evento `mudo` corta tudo, menos a voz.
- `"prova":1` no json mostra só as skins, de frente e de costas.
- `src/skins_jogadores.py skins/jogadores`: baixa as skins feitas por jogadores (minecraft.how) e põe só a logo na tela das IAs. São dos autores, então ficam fora do repositório; rode antes de renderizar.
- O evento `grito` usa `grito.mp3` da pasta de vozes (a boca segue o campo `grito` do json) e some com a subida da câmera.
- Rosto de pixels (`ROSTO` em `onibus.js`): boca em quatro aberturas, pálpebras e sobrancelhas nas cores da skin. `vivo` dá respiração, peso e piscadas ao homem.
- `src/casa/grito.py grito.wav ep.json vozes inicioNao fimNao`: prepara o grito e o "Não!" e grava a abertura da boca no json.
- `episodios/ep06_en.json`: versão em inglês (`marcas` liga cada deixa à palavra em inglês).

## ep07: Sozinha não
- `episodios/ep07.json` + `src/casa/festa.js`: festa vazia, casa da mãe do Grok, parquinho, volta no fim da tarde e o cartão final (`frase` no json). Texturas atuais do próprio jogo (sem `FAITHFUL`).
- As IAs usam as skins daqui (`skins/`); as pessoas usam skins de jogadores (`skins_jogadores.py`). `semBrilho` apaga os olhos acesos de quem estiver na lista.
- Corpo igual ao do jogo: camada de fora com .5 px na cabeça e .25 no resto, braço fino de 3 px reconhecido sozinho.
- Shader (`luz.js`): raios de sol que passam entre as folhas (`S.vol`), luz que rebate com a cor do que está perto e pôr do sol com nuvens (`S.por`).
- `src/casa/grade.py`: faz cada fala terminar numa meia batida da música; em `festa.js`, cortes, pulos, palmas, balanço e passos seguem a mesma batida (`bpm`, `vira`).
- `src/casa/arranjo_festa.py musica tempo.json arr.wav`: música do usuário (fora do repositório), um trecho contínuo, sem emendas, com a explosão quando o Grok abre a porta. Vídeo com menos de 1 minuto por causa do bloqueio de Shorts.
- Alternativa: `src/casa/musica_festa.py tempo.json arr.wav VSCO1 VSCO2`: trilha original com notas gravadas de piano, violoncelo e violinos (VSCO-2-CE, CC0). Depois `som.py ... arr.wav SONS --pronta`.

## ep08: A aposta
- `episodios/ep08.json` + `src/casa/patio.js`: fora no pátio da escola, ideias das IAs (sala, hospital subindo, banco, cantina), aposta inventada pelo Grok, volta pela rua, praça e cartão final. Só o narrador e as IAs falam; a turma e o amigo reagem com o rosto e o corpo.
- Música do usuário (fora do repositório) com `arranjo_festa.py`: a explosão cai na entrada do Grok. `riso.mp3` e `riso1.mp3` ficam na pasta das vozes.

## ep09: The gate (só em inglês)
- `episodios/ep09_en.json` + `src/casa/portao.js`: o cachorro do avô espera no portão, ideias das IAs, Grok na chuva, casaco, banco, bolinha e a espera que muda de dono. O cachorro usa o modelo e a textura do lobo domesticado do jogo (função `cao`: sentado, andando, correndo, deitado, rabo, orelhas, olhar).
- Skin `grok_visor.png`: Grok sem branco nos olhos.
- Música original com notas gravadas CC0: `musica_portao.py tempo.json saida.wav mc1/package/VSCO-2-CE mc2/package/VSCO-2-CE`.

## ep11: Time machine (só em inglês)
- `episodios/ep11_en.json` + `src/casa/tempo.js`: inventaram uma máquina do tempo; quatro IAs voltam ao passado e querem voltar de novo, o Grok se recusa e quebra a máquina com o machado, jantar na casa dele
- música: sai na parte do Grok e volta depois do golpe (evento `musicaFora` em `som.py`); texturas extras pelo campo `ent` do episódio

## ep10: Player two (só em inglês)
- `episodios/ep10_en.json` + `src/casa/controle.js`: dois amigos brigados há um ano, ideias das IAs (pedido de desculpas que desenrola, pingue-pongue, print da conversa, um "hey"), Claude com o videogame velho (fica no lugar do Grok, que não aparece neste), porta do amigo, controle 2 e sofá.
- Abertura: as quatro IAs se revezam a cada meia batida, com "impact frames" desenhados (`src/casa/impacto.js`, usado no `post` da tomada).
- A música é a mesma do ep08/ep09, em outro trecho: `vira` = `m`, então a parte calma entra com o Claude e a explosão cai quando os dois voltam a jogar.

## Regras de cenário (valem para todo vídeo novo)
- Nunca mostrar o fim do mapa: usar `vale` + `calca` (`terreno.js`), que fazem a rua virar atrás do morro com floresta.
- Céu sempre com nuvens, de dia e no pôr do sol (`uCob` em `luz.js`: quanto menor, mais nuvem). Nada de céu liso.
- Janela nunca com bloco ou parede clara atrás: usar `dentroDaCasa`, que monta uma sala escura com estante, mesa, abajur e cortina estreita.
- Bicho e gente andam em velocidade natural (trote do cachorro: 1 a 3 blocos por segundo; corrida: até 7). Ninguém troca de lugar em um piscar de olhos nem entre um corte e outro.
