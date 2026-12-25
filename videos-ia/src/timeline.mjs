// Monta a linha do tempo a partir das falas gravadas. Compartilhada por imagem e som.
export const FPS = 30;
export const LUGAR = { HOST:[0.5,10.5], CHATGPT:[-29.5,12.5], GEMINI:[30.5,14.5], GROK:[-13.5,-15.5], DEEPSEEK:[16.5,-13.5], CLAUDE:[45.5,-11.5] };
export const MORTE = {
  CHATGPT:'ChatGPT explodiu no passo 2 de 12', GEMINI:'Gemini explodiu fazendo carinho num Creeper',
  GROK:'Grok descobriu que não era só barulho', DEEPSEEK:'DeepSeek pensou por 47 s (tinha 5)',
  CLAUDE:'Claude explodiu pedindo desculpas' };
export function montar(ep, palavras) {
  let t = 0; const cenas = [], ev = [];
  ep.falas.forEach((f, i) => {
    const toks = f.texto.split(/\s+/), pb = palavras[f.id];
    if (toks.length !== pb.length) throw Error(`${f.id}: ${toks.length} palavras x ${pb.length} tempos`);
    const ini = t + 0.3, w = pb.map((p, k) => ({ a: ini + p[0], b: ini + p[0] + p[1], s: toks[k] }));
    const fim = w.at(-1).b, ia = f.quem !== 'HOST', c = { id:f.id, quem:f.quem, t0:t, fala:ini, fim, w, n:i };
    if (ia || f.id === 'h2') {
      const corta = f.texto.endsWith('...');
      c.pavio = corta ? fim - 0.75 : fim - 0.1;
      c.bum = c.pavio + (corta ? 0.95 : 1.15);
      c.t1 = c.bum + (ia ? 1.7 : 0.12);
    } else c.t1 = fim + 0.25;
    ev.push({ tipo:'fala', id:f.id, t:ini }, { tipo:'corte', t });
    if (c.bum) ev.push({ tipo:'pavio', t:c.pavio, fim:c.bum }, { tipo:'bum', t:c.bum, final:!ia });
    if (ia) ev.push({ tipo:'chat', t:c.bum + 0.45 });
    cenas.push(c); t = c.t1;
  });
  cenas.push({ id:'fim', quem:'FIM', t0:t, t1:t + 3 });
  return { cenas, ev, dur:t + 3 };
}
