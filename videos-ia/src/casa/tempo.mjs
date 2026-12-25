export const FPS=30;
// edit do final: começa na explosão da música (segundo 103,07) e corta em cima das batidas
export const EDIT={antes:.5,batida:.5368,n:16};
export function montar(ep,pal){ let t=0; const C={},ord=[]; ep.falas.forEach((f,i)=>{ const tk=f.texto.split(/\s+/),pb=pal[f.id]; if(tk.length!==pb.length)throw Error(`${f.id}: ${tk.length} x ${pb.length}`); const ini=t+(i?.3:.9),w=pb.map((p,k)=>({a:ini+p[0],b:ini+p[0]+p[1],s:tk[k].toLowerCase().replace(/[^a-zà-ú]/g,'')})); const c={id:f.id,quem:f.quem,t0:t,fala:ini,fim:w.at(-1).b,w}; c.t1=c.fim+(i===ep.falas.length-1?EDIT.antes+EDIT.batida*EDIT.n+.12:.45); C[f.id]=c;ord.push(c);t=c.t1; }); return {C,ord,dur:t}; }
