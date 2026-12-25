// A Terra feita de blocos: cada cubinho é um bloco do jogo escolhido pela cor, pela altura e pela água do mapa real.
import * as THREE from 'three';
export const RAIO=40;
const h3=(x,y,z)=>{const s=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5453;return s-Math.floor(s);};
const ru=(x,y,z)=>{const f=Math.floor,i=f(x),j=f(y),k=f(z),s=t=>t*t*(3-2*t),u=s(x-i),v=s(y-j),w=s(z-k),m=(a,b,q)=>a+(b-a)*q;return m(m(m(h3(i,j,k),h3(i+1,j,k),u),m(h3(i,j+1,k),h3(i+1,j+1,k),u),v),m(m(h3(i,j,k+1),h3(i+1,j,k+1),u),m(h3(i,j+1,k+1),h3(i+1,j+1,k+1),u),v),w);};
function monta(solido,bloco,cam){ const N=RAIO+7,p=[],n=[],u=[],c=[],e=[],I=[],D=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],T=2*N+1,S=new Uint8Array(T**3),id=(x,y,z)=>(x+N)+T*((y+N)+T*(z+N));
  for(let z=-N;z<=N;z++)for(let y=-N;y<=N;y++)for(let x=-N;x<=N;x++)if(solido(x,y,z))S[id(x,y,z)]=1;
  for(let z=1-N;z<N;z++)for(let y=1-N;y<N;y++)for(let x=1-N;x<N;x++){ if(!S[id(x,y,z)])continue; let b=null; for(const d of D){ if(S[id(x+d[0],y+d[1],z+d[2])])continue; if(d[0]*x+d[1]*y+d[2]*z<-2&&x*x+y*y+z*z<(RAIO+3)**2)continue; b??=bloco(x,y,z); const a=d[1]?[1,0,0]:[-d[2],0,d[0]].map(Math.abs),o=d[1]?[0,0,1]:[0,1,0],q=p.length/3; for(const [i,j] of [[0,0],[0,1],[1,1],[1,0]]){p.push(x+d[0]*.5+(i-.5)*a[0]+(j-.5)*o[0],y+d[1]*.5+(i-.5)*a[1]+(j-.5)*o[1],z+d[2]*.5+(i-.5)*a[2]+(j-.5)*o[2]);n.push(...d);u.push(i,1-j,cam['minecraft:'+b[0]]);c.push(b[1],b[2],b[3],b[4]||0);e.push(x,y,z);} I.push(q,q+1,q+2,q,q+2,q+3); } }
  const g=new THREE.BufferGeometry(),A=(k,v,s)=>g.setAttribute(k,new THREE.Float32BufferAttribute(v,s));A('position',p,3);A('normal',n,3);A('aUv',u,3);A('aCor',c,4);A('aCen',e,3);g.setIndex(I);return g; }
export function blocosDaTerra(cor,rel,cam){ const at=(x,y,z)=>{const r=Math.hypot(x,y,z)||1,la=Math.asin(y/r),lo=((Math.atan2(x,z)/6.28318)%1+1)%1;return (Math.min(255,Math.max(0,Math.floor((.5-la/Math.PI)*256)))*512+Math.floor(lo*512)%512)*4;};
  const agua=i=>rel[i+1]>128,alt=i=>agua(i)?0:1+Math.min(2,Math.floor(Math.max(0,rel[i]-14)/42));
  const terra=monta((x,y,z)=>{const r=Math.hypot(x,y,z);if(r>RAIO+5||r<RAIO-4)return r<RAIO;return r<=RAIO+.2+alt(at(x,y,z));},(x,y,z)=>{ const i=at(x,y,z),r=cor[i],g=cor[i+1],b=cor[i+2],l=(r+g+b)/3,la=Math.abs(y)/Math.hypot(x,y,z),v=.92+.16*h3(x,y,z);
    if(agua(i)&&!(l>170)){ if(g>70&&l>62)return ['light_blue_concrete_powder',.62*v,.95*v,1.05*v]; if(g>38||b>95)return ['blue_concrete_powder',.75*v,1.35*v,1.5*v]; return ['blue_concrete_powder',.55*v,.85*v,1.15*v]; }
    if(l>172||la>.965)return h3(z,x,y)<.12?['packed_ice',1.1*v,1.1*v,1.1*v]:['snow',.8*v,.8*v,.84*v]; if(rel[i]>120)return h3(y,x,z)<.35?['snow',.8*v,.8*v,.84*v]:['stone',1.05*v,v,.95*v];
    if(r>g*1.12&&l>95)return l>135?['sand',1.02*v,v,.95*v]:h3(y,z,x)<.5?['sand',.92*v,.82*v,.7*v]:['red_sand',1.05*v,1.05*v,1.05*v]; if(r>g*1.02&&l>62)return h3(y,z,x)<.45?['coarse_dirt',1.3*v,1.25*v,1.1*v]:['grass_block_top',1.15*v,1.0*v,.7*v];
    return h3(z,y,x)<.22?['moss_block',1.05*v,1.25*v,.8*v]:['grass_block_top',.85*v,1.12*v,.75*v]; },cam);
  const nuvem=monta((x,y,z)=>{const r=Math.hypot(x,y,z);if(r<RAIO+4.6||r>RAIO+5.7)return false;const k=.085;return ru(x*k+9,y*k*1.9+3,z*k+5)*.65+ru(x*k*2.4,y*k*3.2,z*k*2.4)*.35>.64;},()=>['white_wool',.92,.92,.96,1],cam); return {terra,nuvem}; }
