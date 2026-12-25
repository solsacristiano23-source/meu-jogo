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
  const topo=(x,z)=>{const y=h(x,z),d=Math.max(Math.abs(h(x+1,z)-h(x-1,z)),Math.abs(h(x,z+1)-h(x,z-1)));if(y>neve+rl(x,z,14)*10&&d<5)return 'mc:snow';if(d>=4||y>neve-6&&d>=2)return 'mc:stone';return d<3&&rl(x+90,z,9)>.80?'mc:coarse_dirt':'mc:grass_block_top';},cor=(x,z)=>{const k=rl(x,z,40),b=.96+.08*hash(x,5,z);return gramado.map((v,i)=>v*(GR[1][i]+(GR[2][i]-GR[1][i])*k)*b);};
  for(let z=z0;z<z1;z++)for(let x=x0;x<x1;x++){ if(fora(x,z))continue; const y=h(x,z),t=topo(x,z),G=c.pedaco(x,z),o={mole:1,G,cor:t==='mc:grass_block_top'?cor(x,z):[1,1,1]}; c.cx(t,x,y-1,z,x+1,y,z+1,{...o,f:'u'});
    { const L=G.c.length,qs=(a,b)=>{const p=h(x+a,z)>y,q=h(x,z+b)>y;return OC[p&&q?3:p+q+(h(x+a,z+b)>y)];};[[-1,-1],[-1,1],[1,1],[1,-1]].forEach(([a,b],i)=>{const k=qs(a,b);for(let e=0;e<3;e++)G.c[L-16+i*4+e]*=k;}); }
    for(const [k,a,b] of [['e',1,0],['w',-1,0],['s',0,1],['n',0,-1]]){const n=h(x+a,z+b);if(n>=y)continue;const s=t==='mc:grass_block_top'?'mc:grass_block_side':t,q=(n1,y0,y1)=>c.cx(n1,x,y0,z,x+1,y1,z+1,{mole:1,G,f:k,cor:[.86,.86,.86]}),pe=(y0,y1)=>{const L=G.c.length,s=w=>1-.5*Math.min(1,(y-w)/Math.max(1,y-n));[y1,y0,y0,y1].forEach((w,i)=>{for(let e=0;e<3;e++)G.c[L-16+i*4+e]*=s(w);});};q(s,y-1,y);pe(y-1,y);if(n<y-1){const m=Math.max(n,y-3);q(/stone|snow/.test(t)?'mc:stone':'mc:dirt',m,y-1);pe(m,y-1);if(n<m){q('mc:stone',n,m);pe(n,m);}}} } }
// árvores no formato do jogo: carvalho/bétula com copa 5x5, 5x5, 3x3 e cruz; pinheiro com discos que alternam
const TR={oak:'mc:oak_log',birch:'mc:birch_log',spruce:'mc:spruce_log'};
export function arvore(c,x,y,z,tipo,alt){ const G=c.pedaco(x,z),i0=G.c.length/4,lv=`mc:${tipo}_leaves`,v=.86+.2*hash(x,8,z),o={mole:1,G,f:'nsewud',cor:[v,v,v*.95]},cx=(r,a,b,q=0)=>{c.cx(lv,x-r,y+a,z-r+q,x+r+1,y+b,z+r+1-q,o);if(q)c.cx(lv,x-r+q,y+a,z-r,x+r+1-q,y+b,z+r+1,{...o,f:'ns'});}; c.cx(TR[tipo],x,y,z,x+1,y+alt,z+1,{mole:1,G,f:'nsew'});
  if(tipo==='spruce'){ const n=alt+1,b=2+Math.floor(hash(z,2,x)*2);let r=0,m=1,q=0;for(let k=n;k>=b;k--){cx(r,k,k+1,r>0?1:0);if(r>=m){r=q;q=1;m=Math.min(m+1,3);}else r++;} }
  else { cx(2,alt-3,alt-1,hash(x,3,z)<.6?1:0);cx(1,alt-1,alt,0);cx(1,alt,alt+1,1); }
  // dentro e embaixo da copa é mais escuro
  for(let i=i0;i<G.c.length/4;i++){const X=G.p[i*3]-x-.5,Y=G.p[i*3+1]-y,Z=G.p[i*3+2]-z-.5,k=Math.max(.42,Math.min(1.08,.36+.62*Math.min(1,Y/(alt+1))+.05*Math.hypot(X,Z)));for(let e=0;e<3;e++)G.c[i*4+e]*=k;} }
export function floresta(c,{A,x0,x1,z0,z1,dens=.5,fora,tipo,neve=70}){ let n=0; for(let z=z0;z<z1;z+=5)for(let x=x0;x<x1;x+=5){ const X=x+Math.floor(hash(x,1,z)*4),Z=z+Math.floor(hash(z,2,x)*4),y=A(X,Z); if(fora(X,Z)||hash(X,6,Z)>dens*su((rl(X,Z,30)-.28)/.34)||Math.abs(A(X+1,Z)-A(X-1,Z))+Math.abs(A(X,Z+1)-A(X,Z-1))>5||y>neve)continue; const t=tipo?tipo(X,Z,y):rl(X+200,Z,45)>.5||y>28?'spruce':hash(X,9,Z)<.18?'birch':'oak';arvore(c,X,y,Z,t,t==='spruce'?7+Math.floor(hash(X,4,Z)*4):4+Math.floor(hash(X,4,Z)*3));n++; } return n; }
