// Terreno: as alturas (midia/mundo_*.png) saíram do gerador de mundo do próprio Minecraft 1.21.9, rodado com a biblioteca deepslate.
import { hash } from '../mundo.js';
const cl=x=>Math.min(1,Math.max(0,x)),su=x=>{x=cl(x);return x*x*(3-2*x);};
const rl=(x,z,s)=>{const X=x/s,Z=z/s,i=Math.floor(X),j=Math.floor(Z),u=su(X-i),v=su(Z-j),m=(a,b,k)=>a+(b-a)*k;return m(m(hash(i,s,j),hash(i+1,s,j),u),m(hash(i,s,j+1),hash(i+1,s,j+1),u),v);};
// px: mapa 256x256; (x0,z0): onde fica o canto dele no cenário; sem buraco de caverna fundo
export const mapa=(px,x0,z0)=>{const g=(i,j)=>px[(Math.min(255,Math.max(0,j))*256+Math.min(255,Math.max(0,i)))*4];return (x,z)=>{const i=Math.floor(x-x0),j=Math.floor(z-z0),v=[g(i-3,j),g(i+3,j),g(i,j-3),g(i,j+3),g(i,j)].sort((a,b)=>a-b);return Math.max(g(i,j),v[2]-3);};};
const OC=[1,.74,.55,.40];   // luz suave do jogo: canto com vizinho mais alto escurece
const GR=[[1,1,1],[.92,1.0,.82],[1.12,1.02,.86]];
// A(x,z)=altura do chão; fora(x,z)=não desenhar aqui; pedra(x,z)=altura a partir da qual a neve aparece
export function chao(c,{A,x0,x1,z0,z1,fora=()=>false,neve=70,gramado=[1,1,1]}){ const W=x1-x0+2,H=new Int16Array(W*(z1-z0+2)),h=(x,z)=>H[(z-z0+1)*W+x-x0+1]; for(let z=z0-1;z<=z1;z++)for(let x=x0-1;x<=x1;x++)H[(z-z0+1)*W+x-x0+1]=A(x,z);
  const topo=(x,z)=>{const y=h(x,z),d=Math.max(Math.abs(h(x+1,z)-h(x-1,z)),Math.abs(h(x,z+1)-h(x,z-1)));if(y>neve+rl(x,z,14)*10&&d<5)return 'mc:snow';if(d>=4||y>neve-6&&d>=2)return 'mc:stone';return 'mc:grass_block_top';},cor=(x,z)=>{const k=rl(x,z,40),b=.96+.08*hash(x,5,z);return gramado.map((v,i)=>v*(GR[1][i]+(GR[2][i]-GR[1][i])*k)*b);};
  for(let z=z0;z<z1;z++)for(let x=x0;x<x1;x++){ if(fora(x,z))continue; const y=h(x,z),t=topo(x,z),G=c.pedaco(x,z),o={mole:1,G,cor:t==='mc:grass_block_top'?cor(x,z):[1,1,1]}; c.cx(t,x,y-1,z,x+1,y,z+1,{...o,f:'u'});
    { const L=G.c.length,qs=(a,b)=>{const p=h(x+a,z)>y,q=h(x,z+b)>y;return OC[p&&q?3:p+q+(h(x+a,z+b)>y)];};[[-1,-1],[-1,1],[1,1],[1,-1]].forEach(([a,b],i)=>{const k=qs(a,b);for(let e=0;e<3;e++)G.c[L-16+i*4+e]*=k;}); }
    for(const [k,a,b] of [['e',1,0],['w',-1,0],['s',0,1],['n',0,-1]]){const n=h(x+a,z+b);if(n>=y)continue;const s=t==='mc:grass_block_top'?'mc:grass_block_side':t,q=(n1,y0,y1,co=[.86,.86,.86])=>c.cx(n1,x,y0,z,x+1,y1,z+1,{mole:1,G,f:k,cor:co}),pe=(y0,y1)=>{const L=G.c.length,s=w=>1-.5*Math.min(1,(y-w)/Math.max(1,y-n));[y1,y0,y0,y1].forEach((w,i)=>{for(let e=0;e<3;e++)G.c[L-16+i*4+e]*=s(w);});};const verde=s==='mc:grass_block_side'&&n>=y-4;if(verde)q(t,n,y,o.cor.map(v=>v*({e:.70,w:.70,s:.84,n:.84})[k]));else q(s,y-1,y);pe(verde?n:y-1,y);if(!verde&&n<y-1){const m=Math.max(n,y-3);q(/stone|snow/.test(t)?'mc:stone':'mc:dirt',m,y-1);pe(m,y-1);if(n<m){q('mc:stone',n,m);pe(n,m);}}} } }
// árvores no formato do jogo: carvalho/bétula com copa 5x5, 5x5, 3x3 e cruz; pinheiro com discos que alternam
const TR={oak:'mc:oak_log',birch:'mc:birch_log',spruce:'mc:spruce_log'};
// folhas fofas: dois planos cruzados saindo de cada bloco da beirada da copa
export function tufo(c,G,lv,x,y,z,cor,cx=x+.5,cz=z+.5){ const cam=c.c[lv.replace(/^mc:/,'minecraft:')],r=.74+.12*hash(x,y,z),g=hash(z,x,y)*.7,X=x+.5+(hash(x,y+3,z)-.5)*.2,Z=z+.5+(hash(x,y+5,z)-.5)*.2,Y=y+.5; const N=[X-cx,0,Z-cz],l=Math.hypot(N[0],N[2])||1;N[0]*=.55/l;N[2]*=.55/l;N[1]=.835;
  for(const a of [g+.785,g+2.356]){const u=Math.cos(a)*r,v=Math.sin(a)*r,o=G.p.length/3,q=[[X-u,Y+r,Z-v],[X-u,Y-r,Z-v],[X+u,Y-r,Z+v],[X+u,Y+r,Z+v]];for(const p of q){G.p.push(...p);G.n.push(...N);G.c.push(...cor,0);}G.u.push(0,0,cam,0,1,cam,1,1,cam,1,0,cam);G.i.push(o,o+1,o+2,o,o+2,o+3);} }
export function arvore(c,x,y,z,tipo,alt){ const G=c.pedaco(x,z),i0=G.c.length/4,lv=`mc:${tipo}_leaves`,v=.86+.2*hash(x,8,z),o={mole:1,G,f:'nsewud',cor:[v,v,v*.95]},cop=[],cx=(r,a,b,q=0)=>{cop.push([r,a,b,q]);c.cx(lv,x-r,y+a,z-r+q,x+r+1,y+b,z+r+1-q,o);if(q)c.cx(lv,x-r+q,y+a,z-r,x+r+1-q,y+b,z+r+1,{...o,f:'ns'});}; c.cx(TR[tipo],x,y,z,x+1,y+alt,z+1,{mole:1,G,f:'nsew'});
  if(tipo==='spruce'){ const n=alt+1,b=2+Math.floor(hash(z,2,x)*2);let r=0,m=1,q=0;for(let k=n;k>=b;k--){cx(r,k,k+1,r>0?1:0);if(r>=m){r=q;q=1;m=Math.min(m+1,3);}else r++;} }
  else { cx(2,alt-3,alt-1,hash(x,3,z)<.6?1:0);cx(1,alt-1,alt,0);cx(1,alt,alt+1,1); }
  { const F=(r,a,b,q)=>{for(let h=a;h<b;h++)for(let i=-r;i<=r;i++)for(let j=-r;j<=r;j++){if(Math.max(Math.abs(i),Math.abs(j))<r&&h<b-1||(q&&Math.abs(i)===r&&Math.abs(j)===r&&r>0))continue;tufo(c,G,lv,x+i,y+h,z+j,o.cor,x+.5,z+.5);}}; for(const k of cop)F(...k); }
  // dentro e embaixo da copa é mais escuro
  for(let i=i0;i<G.c.length/4;i++){const X=G.p[i*3]-x-.5,Y=G.p[i*3+1]-y,Z=G.p[i*3+2]-z-.5,k=Math.max(.42,Math.min(1.08,.36+.62*Math.min(1,Y/(alt+1))+.05*Math.hypot(X,Z)));for(let e=0;e<3;e++)G.c[i*4+e]*=k;} }
export function floresta(c,{A,x0,x1,z0,z1,dens=.5,fora,tipo,neve=70}){ let n=0; for(let z=z0;z<z1;z+=5)for(let x=x0;x<x1;x+=5){ const X=x+Math.floor(hash(x,1,z)*4),Z=z+Math.floor(hash(z,2,x)*4),y=A(X,Z); if(fora(X,Z)||hash(X,6,Z)>dens*su((rl(X,Z,30)-.28)/.34)||Math.abs(A(X+1,Z)-A(X-1,Z))+Math.abs(A(X,Z+1)-A(X,Z-1))>5||y>neve)continue; const t=tipo?tipo(X,Z,y):rl(X+200,Z,45)>.5||y>28?'spruce':hash(X,9,Z)<.18?'birch':'oak';arvore(c,X,y,Z,t,t==='spruce'?7+Math.floor(hash(X,4,Z)*4):4+Math.floor(hash(X,4,Z)*3));n++; } return n; }

// ---------- regras de cenário para todo vídeo ----------
// rua que faz curva e some atrás do morro (nunca mostra o fim do mapa). reta = metade do trecho reto; devolve a altura do terreno e onde a rua passa
export function vale({z:zr,reta=30,curva=.02,lado=-1,livre=7,alto=22,centro=[0,0],raio=30}){ const rua=x=>zr+lado*curva*Math.max(0,Math.abs(x)-reta)**2,larg=x=>Math.hypot(1,2*curva*Math.max(0,Math.abs(x)-reta));
  const A=(x,z)=>{const dr=Math.abs(z-rua(x))/larg(x),d=Math.max(0,Math.hypot((x-centro[0])*.8,z-centro[1])-raio),k=su((dr-livre)/16),fe=su((Math.abs(x)-reta-14)/26);return Math.round(k*Math.min(alto,d*.36)*Math.max(.5+.38*Math.sin(x*.07+1)*Math.sin(z*.06+2)+.24*rl(x,z,23),.72*fe));};
  return {A,rua,larg,perto:(x,z,m)=>Math.abs(z-rua(x))/larg(x)<m}; }
export function calca(c,v,{x0,x1,meia=1.7,piso='mc:smooth_stone',guia='mc:polished_andesite',cor=[.92,.88,.8]}){ for(let x=x0;x<x1;x++){const z=v.rua(x+.5),w=meia*v.larg(x+.5),a=Math.abs(v.rua(x+1)-v.rua(x))>1e-6?1:0,z0=a?Math.floor(z-w):z-w,z1=a?Math.ceil(z+w):z+w;c.cx(piso,x,-.5,z0,x+1,.03,z1,{f:'u',mole:1,cor});for(const [p,q] of [[z0-.2,z0],[z1,z1+.2]])c.cx(guia,x,-.5,p,x+1,.05,q,{f:a?'unsew':'uns',mole:1});} }
// casa por dentro, vista da janela: sala escura com estante, mesa, abajur aceso e cortina estreita. Nada de parede clara colada no vidro
export function dentroDaCasa(c,{x0,x1,z0,z1,alt=4,janelas=[],cort,par='mc:spruce_planks'}){ const P=(t,a,b,d,e,f,g,k,o={})=>c.cx(t,a,b,d,e,f,g,{mole:1,cor:[k*1.12,k*.92,k*.74],...o}),e=.02;
  P(par,x0,0,z0,x1,alt,z0+e,.30,{f:'s'});P(par,x0,0,z0,x0+e,alt,z1,.24,{f:'e'});P(par,x1-e,0,z0,x1,alt,z1,.24,{f:'w'});P('mc:oak_planks',x0,0,z0,x1,e,z1,.30,{f:'u'});P('mc:dark_oak_planks',x0,alt-e,z0,x1,alt,z1,.16,{f:'d'});
  janelas.forEach((x,i)=>{const m=x+.5;P('mc:bookshelf',m-1,0,z0+e,m+1,2.9,z0+.6,.46,{f:'sew'});P('mc:dark_oak_planks',m-1.05,2.9,z0+e,m+1.05,3.0,z0+.66,.40,{f:'sewud'});
    const t=z1-2.3,q=m+(i%2?.22:-.22);P('mc:oak_planks',q-.55,.92,t-.4,q+.55,1.0,t+.4,.55);for(const a of [-.48,.40])for(const b of [-.34,.26])P('mc:oak_planks',q+a,0,t+b,q+a+.08,.92,t+b+.08,.45);
    P('mc:dark_oak_planks',q-.05,1,t-.05,q+.05,1.3,t+.05,.5);c.cx('mc:white_wool',q-.17,1.3,t-.17,q+.17,1.62,t+.17,{mole:1,cor:[1.0,.52,.20],gl:.55});
    if(cort)for(const [a,b,k] of [[-.10,.05,.55],[.05,.17,.42],[.83,.95,.42],[.95,1.10,.55]])c.cx(cort,x+a,1.03,z1+.12+(k>.5?0:.04),x+b,3.0,z1+.18+(k>.5?0:.04),{mole:1,cor:[k,k,k]});}); }
