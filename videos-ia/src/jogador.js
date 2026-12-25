// Jogador com o modelo e os movimentos do próprio jogo: membros retos, cabeça que olha, skin 64x64.
import * as THREE from 'three';
import { Geo, P } from './atores.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
const leitor=(d,W)=>(w,h,dd,u,v)=>(f,x,y)=>{ const [a,b]={f:[u+dd+x,v+dd+y],t:[u+dd+w+dd+x,v+dd+y],d:[u+dd+w+x,v+dd+y],e:[u+x,v+dd+y],c:[u+dd+x,v+y],b:[u+dd+w+x,v+dd-1-y]}[f]; const i=(b*W+a)*4; if(d[i+3]<100) return null; const k=d[i+3]===254?1.55:1; return [d[i]/255*k,d[i+1]/255*k,d[i+2]/255*k]; };
// skin de 64 ou 128: devolve a cor do pixel e, na de 128, os 4 pedaços quando são diferentes entre si
const leitorSkin=d=>{const W=Math.sqrt(d.length/4),q=W/64;return (w,h,dd,u,v)=>{const pos=(f,x,y)=>({f:[u+dd+x,v+dd+y],t:[u+dd+w+dd+x,v+dd+y],d:[u+dd+w+x,v+dd+y],e:[u+x,v+dd+y],c:[u+dd+x,v+y],b:[u+dd+w+x,v+dd-1-y]}[f]),
  le=(a,b)=>{const i=(b*W+a)*4;if(d[i+3]<100)return null;const k=d[i+3]===254?1.55:1;return [d[i]/255*k,d[i+1]/255*k,d[i+2]/255*k];};
  const cor=(f,x,y)=>{const [a,b]=pos(f,x,y);return le(a*q,b*q);};if(q===2)cor.sub=(f,x,y)=>{const [a,b]=pos(f,x,y),v=f==='b'?[1,0]:[0,1],S=[le(a*2,b*2+v[0]),le(a*2+1,b*2+v[0]),le(a*2,b*2+v[1]),le(a*2+1,b*2+v[1])];return S.some(c=>!c)||S.every(c=>c.every((t,i)=>t===S[0][i]))?null:S;};return cor;};};
export function jogador(px,mat){
  const L=leitorSkin(px), M=g=>new THREE.Mesh(g.fim(),mat), root=new THREE.Group(), corpo=new THREE.Group(); root.add(corpo); root.scale.setScalar(.9375);
  const J=(x,y,z=0)=>{const j=new THREE.Group();j.position.set(x*P,y*P,z*P);corpo.add(j);return j;};
  const parte=(j,w,h,d,topo,u,v,u2,v2,rel=.45,dz=0)=>{ j.add(M(new Geo().caixa(w,h,d,topo,L(w,h,d,u,v)))); j.add(M(new Geo().caixa(w,h,d,topo,L(w,h,d,u2,v2),rel))); for(const m of j.children)if(m.isMesh)m.position.z=dz*P; return j; };
  const cab=parte(J(0,24),8,8,8,8,0,0,32,0,.55), tor=parte(J(0,24),8,12,4,0,16,16,16,32,.5), bd=parte(J(-6,22),4,12,4,2,40,16,40,32,.38), be=parte(J(6,22),4,12,4,2,32,48,48,48,.38), pd=parte(J(-1.95,12),4,12,4,0,0,16,0,32,.42,.04), pe=parte(J(1.95,12),4,12,4,0,16,48,0,48,.33);
  const mao=b=>{const m=new THREE.Group();m.position.set(0,-9.5*P,0);b.add(m);return m;}, md=mao(bd),me=mao(be);
  return { root,corpo,cab,md,me,bd,be,tor,pd,pe,
    /* o: passo(fase) ritmo(0..1) agacha golpe(0..1) escudo pulo olhar[yaw,pitch] corre */
    pose({passo=0,ritmo=0,agacha=0,golpe=0,escudo=0,olhar=[0,0],segura=[0,0],braco,bracoE,t=0,sentado=0}={}){
      const s=Math.sin(passo),r=.9*ritmo; pd.rotation.set(s*r*1.2,0,0); pe.rotation.set(-s*r*1.2,0,0); bd.rotation.set(-s*r-(segura[0]?.31:0),0,-.05-Math.cos(t*1.8)*.03); be.rotation.set(s*r-(segura[1]?.31:0),0,.05+Math.cos(t*1.8)*.03);
      tor.rotation.set(0,0,0); cab.position.set(0,24*P,0); tor.position.set(0,24*P,0); bd.position.set(-6*P,22*P,0); be.position.set(6*P,22*P,0); pd.position.z=pe.position.z=0; pd.position.y=pe.position.y=12*P;
      if(golpe){ const g=Math.sin(golpe*Math.PI),k=Math.sin((1-(1-golpe)**4)*Math.PI); tor.rotation.y=-Math.sin(Math.sqrt(golpe)*Math.PI*2)*.2; bd.rotation.x-=k*1.2+g*.6; bd.rotation.y+=tor.rotation.y*2; bd.rotation.z+=g*.4; }
      if(escudo) be.rotation.set(-.95,-.5*escudo,0);
      if(sentado){ pd.rotation.set(-1.45,.2,.05); pe.rotation.set(-1.45,-.2,-.05); }
      if(braco) bd.rotation.set(...braco); if(bracoE) be.rotation.set(...bracoE);
      if(agacha){ tor.rotation.x=.5; cab.position.y=(24-4.2)*P; tor.position.y=(24-3.2)*P; bd.position.y=be.position.y=(22-3.2)*P; pd.position.z=pe.position.z=-4*P; bd.rotation.x-=.4; be.rotation.x-=.4; pd.position.y=pe.position.y=(12-.2)*P; }
      cab.rotation.set(clamp(olhar[1],-1.2,1.2),clamp(olhar[0],-1.1,1.1),0,'YXZ'); } };
}
// item 16x16 vira peça em relevo de 1 px; diagonal = espada/ferramenta
export function item(px,mat,{diagonal=false,escala=1}={}){ const g=new Geo(),ok=(x,y)=>x>=0&&y>=0&&x<16&&y<16&&px[(y*16+x)*4+3]>100;
  for(let y=0;y<16;y++)for(let x=0;x<16;x++) if(ok(x,y)){ const i=(y*16+x)*4; const ox=diagonal?3:8, oy=diagonal?3:3; g.cubo((x-ox)*P,(15-y-oy)*P,-.5*P,(x+1-ox)*P,(16-y-oy)*P,.5*P,[px[i]/255,px[i+1]/255,px[i+2]/255]); }
  const m=new THREE.Mesh(g.fim(),mat),r=new THREE.Group(); if(diagonal) m.rotation.z=Math.PI/4; r.add(m); r.scale.setScalar(escala); return r; }
export function escudo(px,W,mat){ const g=new Geo(),L=leitor(px,W); g.caixa(12,22,1,11,L(12,22,1,0,0)); g.cubo(-1*P,-3*P,-6*P,1*P,3*P,-.5*P,[.35,.25,.15]); return new THREE.Mesh(g.fim(),mat); }
export function bandeira(mat){ const r=new THREE.Group(),g=new Geo(); g.cubo(-1*P,0,-1*P,1*P,58*P,1*P,[.55,.42,.26]); g.cubo(-1.6*P,58*P,-1.6*P,1.6*P,61*P,1.6*P,[.95,.75,.2]); r.add(new THREE.Mesh(g.fim(),mat));
  const E=['...Y....y..','...Y.......','YYYYYYY...y','.YYYYY.....','..YYY.....y','.YY.YY.....','.Y...Y..y..']; const cols=[]; for(let x=0;x<30;x++){ const c=new Geo(); for(let y=0;y<20;y++){ const e=E[y-2]?.[x-2]; const cor=e==='Y'||e==='y'?[1,.84,.15]:[.84-.05*((x*7+y*3)%3),.07,.09]; c.cubo(0,(56-y)*P,-.5*P,1*P,(57-y)*P,.5*P,cor);} const m=new THREE.Mesh(c.fim(),mat); m.position.x=(1+x)*P; r.add(m); cols.push(m); }
  r.vento=t=>cols.forEach((m,x)=>{const a=x/30;m.position.z=Math.sin(x*.32-t*5)*a*3.2*P;m.position.y=-a*a*1.6*P+Math.sin(x*.2-t*4)*a*.6*P;}); return r; }
