// A Terra feita de blocos: cada cubinho é um bloco do jogo escolhido pela cor, pela altura e pela água do mapa real.
import * as THREE from 'three';
export const RAIO=72;
// onde as mãos encostam (e onde as Terras batem): ali o chão tem camadas por dentro, para os blocos poderem afundar
export const CONTATO={tA:[.866,0,-.5],tB:[-.3746,0,-.9272]};
const perto=(x,y,z,r=17)=>Object.values(CONTATO).some(c=>Math.hypot(x-c[0]*RAIO,y-c[1]*RAIO,z-c[2]*RAIO)<r);
const h3=(x,y,z)=>{const s=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5453;return s-Math.floor(s);};
const ru=(x,y,z)=>{const f=Math.floor,i=f(x),j=f(y),k=f(z),s=t=>t*t*(3-2*t),u=s(x-i),v=s(y-j),w=s(z-k),m=(a,b,q)=>a+(b-a)*q;return m(m(m(h3(i,j,k),h3(i+1,j,k),u),m(h3(i,j+1,k),h3(i+1,j+1,k),u),v),m(m(h3(i,j,k+1),h3(i+1,j,k+1),u),m(h3(i,j+1,k+1),h3(i+1,j+1,k+1),u),v),w);};
function monta(solido,bloco,cam,terra){ const N=RAIO+10,p=[],n=[],u=[],c=[],e=[],I=[],D=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],T=2*N+1,S=new Uint8Array(T**3),id=(x,y,z)=>(x+N)+T*((y+N)+T*(z+N));
  for(let z=-N;z<=N;z++)for(let y=-N;y<=N;y++)for(let x=-N;x<=N;x++)if(solido(x,y,z))S[id(x,y,z)]=1;
  for(let z=1-N;z<N;z++)for(let y=1-N;y<N;y++)for(let x=1-N;x<N;x++){ if(!S[id(x,y,z)])continue; let b=null; for(const d of D){ if(S[id(x+d[0],y+d[1],z+d[2])]&&!(terra&&perto(x,y,z)&&x*x+y*y+z*z>(RAIO-5)**2))continue; if(d[0]*x+d[1]*y+d[2]*z<-2&&x*x+y*y+z*z<(RAIO+3)**2&&!perto(x,y,z))continue; b??=bloco(x,y,z); const a=d[1]?[1,0,0]:[-d[2],0,d[0]].map(Math.abs),o=d[1]?[0,0,1]:[0,1,0],q=p.length/3; for(const [i,j] of [[0,0],[0,1],[1,1],[1,0]]){p.push(x+d[0]*.5+(i-.5)*a[0]+(j-.5)*o[0],y+d[1]*.5+(i-.5)*a[1]+(j-.5)*o[1],z+d[2]*.5+(i-.5)*a[2]+(j-.5)*o[2]);n.push(...d);u.push(i,1-j,cam['minecraft:'+b[0]]);c.push(b[1],b[2],b[3],b[4]||0);e.push(x,y,z);} I.push(q,q+1,q+2,q,q+2,q+3); } }
  const g=new THREE.BufferGeometry(),A=(k,v,s)=>g.setAttribute(k,new THREE.Float32BufferAttribute(v,s));A('position',p,3);A('normal',n,3);A('aUv',u,3);A('aCor',c,4);A('aCen',e,3);g.setIndex(I);return g; }
export function blocosDaTerra(cor,rel,cam){ const LA=1024,AL=512,ix=(x,y,z)=>{const r=Math.hypot(x,y,z)||1,la=Math.asin(y/r),lo=((Math.atan2(x,z)/6.28318)%1+1)%1;return (Math.min(AL-1,Math.max(0,Math.floor((.5-la/Math.PI)*AL)))*LA+Math.floor(lo*LA)%LA)*4;};
  const agua=i=>rel[i+1]>128,lum=i=>(cor[i]+cor[i+1]+cor[i+2])/3,gelo=(i,la)=>lum(i)>172||la>.965,seco=i=>cor[i]>cor[i+1]*1.12&&lum(i)>95,meio=i=>cor[i]>cor[i+1]*1.02&&lum(i)>62;
  const mata=(i,la)=>!agua(i)&&!gelo(i,la)&&!seco(i)&&rel[i]<110&&h3(i*.013,la>.8?3:7,i*.0071)<(meio(i)?.10:.38);   // árvores: um bloco de folha a mais
  const solo=i=>agua(i)?0:1+Math.min(5,Math.floor(Math.max(0,rel[i]-14)/26)),alt=(i,la)=>solo(i)+(mata(i,la)?1:0);
  const terra=monta((x,y,z)=>{const r=Math.hypot(x,y,z);if(r>RAIO+8||r<RAIO-1)return r<RAIO;return r<=RAIO+.2+alt(ix(x,y,z),Math.abs(y)/r);},(x,y,z)=>{ const i=ix(x,y,z),R=Math.hypot(x,y,z),la=Math.abs(y)/R,b=cor[i+2],g=cor[i+1],l=lum(i),v=.90+.20*h3(x,y,z),q=h3(z,x,y),fundo=RAIO+.2+alt(i,la)-R;
    if(agua(i)&&l<=170){ if(fundo>1.2)return ['blue_concrete_powder',.40*v,.7*v,1.0*v]; const c=rel[i+2]/255; if(la<.45&&c>.16&&q<.5)return ['prismarine',.9*v,1.25*v,1.3*v]; if(c>.12)return ['light_blue_concrete_powder',.50*v,.86*v,1.05*v]; if(c>.045)return q<.5?['light_blue_concrete_powder',.36*v,.66*v,.95*v]:['blue_concrete_powder',.85*v,1.5*v,1.6*v]; return ['blue_concrete_powder',.60*v,1.05*v,1.35*v]; }
    if(fundo>2.4)return q<.75?['stone',v,v,v]:['andesite',v,v,v]; if(fundo>1.2&&!mata(i,la)&&rel[i]<100&&!gelo(i,la))return seco(i)?['sand',.8*v,.78*v,.72*v]:['dirt',v,v,v];
    if(gelo(i,la))return q<.10?['packed_ice',1.05*v,1.05*v,1.05*v]:q<.16?['blue_ice',v,v,v]:['snow',.8*v,.8*v,.84*v]; if(rel[i]>128)return q<.42?['snow',.8*v,.8*v,.84*v]:q<.8?['stone',1.05*v,v,.97*v]:['andesite',v,v,v]; if(rel[i]>92&&q<.55)return q<.3?['stone',v,v,v]:['gravel',v,v,v];
    if(mata(i,la)&&fundo<1)return la>.72?['spruce_leaves',.95*v,1.05*v,1.0*v]:la<.35?['jungle_leaves',.95*v,1.1*v,.75*v]:['oak_leaves',.95*v,1.05*v,.8*v];
    if(seco(i))return l>135?(q<.8?['sand',1.02*v,v,.95*v]:['sandstone_top',v,v,.95*v]):q<.45?['sand',.95*v,.86*v,.75*v]:q<.8?['red_sand',1.05*v,1.05*v,1.05*v]:['orange_terracotta',v,v,v]; if(meio(i))return q<.30?['coarse_dirt',1.3*v,1.25*v,1.1*v]:q<.42?['podzol_top',1.1*v,1.1*v,1.0*v]:['grass_block_top',1.12*v,1.0*v,.7*v];
    return q<.18?['moss_block',1.05*v,1.25*v,.8*v]:['grass_block_top',.85*v,1.12*v,.75*v]; },cam,true);
  const nuvem=monta((x,y,z)=>{const r=Math.hypot(x,y,z);if(r<RAIO+7.6||r>RAIO+8.9)return false;const k=.048;return ru(x*k+9,y*k*1.9+3,z*k+5)*.60+ru(x*k*2.4,y*k*3.2,z*k*2.4)*.28+ru(x*k*6,y*k*6,z*k*6)*.12>.625;},()=>['white_wool',.92,.92,.96,1],cam); return {terra,nuvem}; }
