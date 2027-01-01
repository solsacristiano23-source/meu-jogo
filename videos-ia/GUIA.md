---
name: videos-minecraft-ias
description: Faz vídeos curtos verticais (YouTube Shorts) em estilo Minecraft com shader, em que ChatGPT, DeepSeek, Gemini, Claude e Grok respondem a uma situação. Use quando a pessoa pedir ideia, roteiro, vídeo novo, versão em inglês, correção de cena, título ou descrição desses vídeos.
---

# Vídeos de Minecraft com as IAs

Você está assumindo um projeto que já fez 10 episódios. O motor está pronto: **não comece do zero nem troque de ferramenta**. Um vídeo novo é um `episodios/epNN.json` (falas) mais um `src/casa/NOME.js` (cenários e direção).

Fale com a pessoa em português do Brasil, simples e curto. Ela manda ideias curtas e espera o vídeo pronto.

## O que tem no pacote
- `projeto/`: código, skins, logos, episódios. `README.md` explica cada episódio e cada arquivo.
- `projeto/instalar.sh`: baixa o que não pode ir junto (texturas do jogo, mods de móveis, sons, skins de jogadores).
- `projeto/video.sh`: um comando por etapa.
- `exemplo_ep10/vozes/`: vozes prontas do último vídeo, para testar sem chave.
- `musica/musica.opus`: a música de sempre, enviada pela pessoa. Tem dono: não publique nem ponha em repositório.

## Começar
```
cd projeto && ./instalar.sh
./video.sh ep10_en exemplo
./video.sh ep10_en fotos 4 .3 1,10.6 20,38.5     # veja trabalho/ep10_en/fotos.jpg
```
Precisa de Node 20+, Playwright com Chromium, Python 3, ffmpeg, curl, git e internet para npm, github.com, minecraft.how e generativelanguage.googleapis.com. Sem placa de vídeo, 50 s de vídeo levam uns 6 a 9 minutos em 4 núcleos.

**Chave das vozes:** a pessoa envia um arquivo com uma chave do Google AI Studio por linha. Guarde fora do projeto (`chmod 600`) e use `export GEMINI_CHAVES=/caminho`. Nunca mostre, grave em repositório ou coloque em zip. O plano grátis dá cerca de 10 falas por dia por chave; o original de cada fala fica em `*.bruto.npy`, para mudar ritmo sem gastar de novo.

## Passo a passo de um vídeo
1. **Ideia**: ofereça 3 a 5, a pessoa escolhe pelo número.
2. **Roteiro**: mostre e espere o "pode fazer". Se ela rejeitar uma fala, tire só aquela.
3. **Episódio**: copie `episodios/ep10_en.json`. Troque `titulo`, `falas`, `roteiro` (nome do módulo, sem .js), `skins`, `vira` (fala em que a música explode) e os `jeito` das vozes. Cada `quem` precisa existir em `vozes` e em `vozesGemini`. O Grok usa GROK, GROK2... para mudar a emoção em cada fala.
4. **Vozes**: `./video.sh epNN vozes` (ou `vozes n,g` para algumas). Ouça ou transcreva com `ferramentas/ouve.py`.
5. **Batida**: `./video.sh epNN grade 70 m '{"n":[0.10,0],"g":[0.20,0]}' 3.3`. Em cada fala: [segundos de silêncio antes, batidas no total ou 0 para automático]. Imprime a duração. **Deixe abaixo de 60 s**: Short mais longo com música reivindicada é bloqueado.
6. **Direção**: copie `src/casa/controle.js` para `src/casa/NOME.js` (o nome tem que ser igual ao `roteiro` do json).
7. **Fotos**: `./video.sh epNN fotos 8 .3 "1,5,8" "12,20"`. Olhe todas, com senso crítico. Corrija e repita. Veja também sequências seguidas de andar, abrir porta e entregar objeto.
8. **Conferir**: `./video.sh epNN valida 0-13 13-26 26-39 39-52`, depois `valida piscas dentro juntos pes` (`pes` acusa pé arrastando). Nas faixas de tempo, nenhuma linha quer dizer tudo certo. Em `piscas` aparecem alguns avisos de planos que não são vistos; confirme no vídeo final.
9. **Gravar**: `./video.sh epNN grava` em segundo plano. Para refazer um pedaço, apague `trabalho/epNN/video/bNNNN.mp4` (45 quadros cada; bloco = segundo ÷ 1,5) e rode de novo.
10. **Som e junção**: `./video.sh epNN som ../musica/musica.opus` e `./video.sh epNN junta`. Alvo: -14 LUFS, pico até -1 dB, nenhuma linha `pisca` (linhas `preto` no último décimo de segundo são o apagar final). O script mostra a folha com um quadro por segundo: olhe inteira.
11. **Entregar**: o mp4, título e descrição em blocos de copiar, e o aviso de subir primeiro como "não listado" por causa da música.

## Como a direção funciona (`src/casa/NOME.js`)
O módulo exporta `sets({novo})` (lugares), `pecas()` (objetos e rostos) e `roteiro()` (tomadas). `ep10` (`controle.js`) é o melhor modelo; `portao.js` tem cachorro, chuva e fogos; `patio.js` tem turma e escola; `festa.js` tem festa e parquinho.

Lugares: 1 unidade = 1 bloco; personagem tem uns 1,8. Ajudantes: `vale` + `calca` + `chao` + `floresta` + `arvore` (`terreno.js`), `casa` e `cerca` (`portao.js`), `quarto`, `janela`, `jardim` (`festa.js`), `dentroDaCasa` (`terreno.js`). Blocos: `c.b('mc:lantern',x,y,z)`; móveis: `c.b('cfm:...')`.

Tomadas: `T('idDaFala',[{de, set, at, q, cam}, ...])`
- `de`: início. Use `w('id','palavra')` para prender à palavra falada (minúscula, sem pontuação). Vai sozinho para a meia batida mais próxima.
- `at`: quem está em cena. `gente(x,z,giro,{olha},[[tempo,{olha}]])` em pé, `senta(x,z,giro,altura,...)` sentado. Giro 0 olha para +z. `olha` aceita ponto `[x,y,z]` ou nome.
- `q(t)`: a cada quadro. Luz primeiro (`dia`, `dentro`, `tarde`), depois vida e gestos: `vivoDe`, `gesto`, `bracDe`, `toca` (mão até um ponto), `poe` (objeto), `maoDe`, `fone` (celular), `boca`, `pisca`.
- Andar sem deslizar: `anda(nome,t,t0,t1,[x,z],[x,z],passos,sen)` para ir de um ponto a outro (`sen` -1 = de costas) e `pernas(nome,distância,tamanhoDoPasso)` para caminhada contínua (`controle.js`). O pé de apoio fica parado no chão. Nunca mexa em `root.position` nem gire o corpo com os pés parados; quem vira é a cabeça (`travado`).
- Objeto na mão: pegue o lugar com `maoDe` e coloque o objeto encostado, não dentro. Controle: cabos virados para quem joga (`joga`). Coisa grande: pela alça, ao lado da perna (`braco`).
- `cam(t,q)`: `{p:posição, o:alvo, fov, ab}`; `q` vai de 0 a 1 na tomada.
- Quadro de impacto de anime: `impacto.js` no `post` (exemplo na abertura do ep10). Redesenha o personagem pelo modelo em tinta chapada, com fundo vazio e poucas pinceladas, por 3 quadros. Filtro na imagem inteira com hachura e raios em volta foi recusado: "muito IA".
- Sons: `ev('passo',t,{chao:'pedra'})`, `portaAbre`, `tecido`, `papel`, `celular`, `grilos`, `passaros`... a lista está em `src/casa/som.py`.
- `ev('edit',E0+.02)` marca onde a música explode. Para a música sair diferente no próximo vídeo, mude a fala `vira`.

Enquadramento: o painel de logos cobre os 15% da esquerda, entre 29% e 73% da altura. Deixe rostos à direita dele. A meia largura visível é uns 0,3 × distância com fov 47 a 50; se alguém cortar na borda, afaste a câmera ou mova o alvo. Câmera perto e alta deixa a cabeça enorme: prefira longe (3,5 blocos ou mais), na altura do peito (1,2) e com fov menor.

## Regras da pessoa (não quebrar)
**Falas**
- Narrador só no começo, fazendo a pergunta; só voz, nunca aparece nem fecha o vídeo. Depois cada IA responde.
- Amigos e figurantes não falam, só reagem.
- Ninguém sussurra. Todas as vozes no mesmo volume. Nada de trecho longo sem fala. Grok não rima.
- Final com uma lição de moral curta, dita pelo Grok. Sem texto em tela preta, a não ser que ela peça.
- Situações da vida real, com humor nas primeiras IAs e emoção no Grok.

**Personalidades e vozes**
| Quem | Jeito | Voz |
|---|---|---|
| Narrador | sério, direto | Orus |
| ChatGPT | educado, burocrático, homem | Achird |
| DeepSeek | frio, seco, orgulho da China | Iapetus |
| Gemini | mulher, influencer animada | Laomedeia |
| Claude | pessoa normal, sensata, gentil | Umbriel |
| Grok | grandão, calmo, protetor, o mais legal | Charon |

**Personagens**
- IAs usam as skins de `skins/` (Grok: `grok:grok_visor`, sem branco e sem brilho nos olhos, com `semBrilho`). Pessoas usam skins feitas por jogadores (`jogadores/...`). Não mude a aparência delas. Nada de quadradinho solto levantado na skin.
- Devem parecer gente: piscam, respiram, mexem bem os braços, cada um no seu ritmo. Sem jeito de robô, sem deslizar, sem corpo torto, sem teletransporte. Cabeça em tamanho normal (`CAB` .92; criança no máximo 1.04).
- Grok entra de frente, bem enquadrado, olhando para quem ele fala, braços soltos.
- Não ponha personagem repetido ou sem explicação (já confundiu: "quem é essa segunda menina?").

**Cenário e imagem**
- Blocos e texturas atuais do próprio Minecraft, sem pacote Faithful. Para efeitos, use o que existe no jogo (fogos, partículas).
- Céu sempre com nuvens. Nunca mostrar o fim do mapa. Janela nunca tapada nem com parede clara atrás.
- Nada dentro de nada, nada piscando, câmera suave, sem borda preta, luz natural, bichos em velocidade natural.
- Painel com as cinco logos (se uma IA ficar fora do vídeo, tire a logo com `painel` no json) e círculo vermelho em quem fala. Legenda de uma palavra por vez, branca, maiúscula, Montserrat.

**Som**
- Uma música só, contínua, volume fixo, e o vídeo combinando com a batida.
- Efeitos só gravados (CC0), nunca sintetizados.

## Título e descrição
Título curto, emocional, com #shorts. Descrição em inglês se o vídeo for em inglês, com:
```
Fan-made comedy. Not affiliated with OpenAI, Google, Anthropic, DeepSeek, xAI or Mojang.
Player skins by players from https://minecraft.how/skins

#chatgpt #gemini #claude #deepseek #grok #ai #minecraft #shorts
```
Não esqueça a hashtag de nenhuma IA. Mudar o trecho da música não evita bloqueio; se bloquear, ofereça trilha original (`src/casa/musica_portao.py` ou `musica_festa.py`, com notas gravadas CC0).

## Cuidados
- Mods: só MrCrayfish Furniture **clássico** e Adorn. Não use o Refurbished.
- Não suba para repositório: chave, música, texturas do jogo, mods, skins de jogadores, vídeos prontos.
- Não copie vídeos nem baixe do YouTube.
- O ep03 usa um robô do mod Pomkots Mechs, que o instalador não baixa; só faz falta para refazer esse episódio (`POMKOTS=` aponta a pasta).

## Já feitos (não repetir)
ep01 creeper · ep02 a porta às 3 da manhã · ep03 duas Terras, um botão · ep04 cinco IAs, quatro vagas · ep05 vilões (só imagens) · ep06 silêncio no ônibus · ep07 aniversário da filha do Grok · ep08 a aposta (amigo rejeitado) · ep09 o cachorro no portão · ep10 o controle · ep11 a máquina do tempo 2 (amigo brigado há um ano)
