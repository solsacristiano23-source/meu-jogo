// Mundo de blocos: terreno, vila, lago, árvores + iluminação global assada por raios.
import * as THREE from 'three';
import { LUGAR } from './timeline.mjs';
export const R = 60, H = 46, AGUA = 4;
const N = R * 2, id = (x,y,z) => (x + R) + N * ((z + R) + N * y);
const hash = (x,y,s=0) => { let n = Math.imul(x,374761393) + Math.imul(y,668265263) + Math.imul(s,1274126177); n = Math.imul(n ^ (n >>> 13), 1274126177); return ((n ^ (n >>> 16)) >>> 0) / 4294967296; };
export { hash };
const sm = (a,b,x) => { x = Math.min(1, Math.max(0,(x-a)/(b-a))); return x*x*(3-2*x); };
function noise(x,z,s=0){ const X=Math.floor(x),Z=Math.floor(z),u=sm(0,1,x-X),v=sm(0,1,z-Z);
  return (hash(X,Z,s)*(1-u)+hash(X+1,Z,s)*u)*(1-v)+(hash(X,Z+1,s)*(1-u)+hash(X+1,Z+1,s)*u)*v; }
// nome -> [topo, lado, baixo]
export const TEX = ['grass_top','grass_side','dirt','stone','cobblestone','oak_planks','oak_log','oak_log_top','oak_leaves','spruce_log','spruce_leaves','cherry_log','cherry_leaves','sand','glass','stone_bricks','dirt_path_top','gravel','spruce_planks','short_grass','poppy','dandelion','cornflower','allium','azure_bluet','andesite','spruce_log_top','cherry_log_top','bricks','hay_block_side','hay_block_top','snow','oxeye_daisy','pink_tulip','dirt_path_side','oak_door_bottom','oak_door_top','mossy_cobblestone'];
const L = n => TEX.indexOf(n);
const B = [null,['grass_top','grass_side','dirt'],['dirt'],['stone'],['cobblestone'],['oak_planks'],['oak_log_top','oak_log','oak_log_top'],['oak_leaves'],['spruce_log_top','spruce_log','spruce_log_top'],['spruce_leaves'],['cherry_log_top','cherry_log','cherry_log_top'],['cherry_leaves'],['sand'],['glass'],['stone_bricks'],['dirt_path_top','dirt_path_side','dirt'],['gravel'],['spruce_planks'],['andesite'],['bricks'],['hay_block_top','hay_block_side','hay_block_top'],['snow'],['mossy_cobblestone'],['oak_door_bottom'],['oak_door_top']]
  .map(b => b && [L(b[0]), L(b[1]||b[0]), L(b[2]||b[0])]);
export const BLOCO = B;
const COR = [0,[.33,.5,.18],[.45,.32,.22],[.48,.48,.48],[.45,.45,.45],[.62,.5,.3],[.4,.32,.2],[.22,.4,.12],[.25,.18,.1],[.18,.3,.18],[.3,.18,.2],[.85,.6,.7],[.8,.76,.58],[.6,.7,.7],[.45,.45,.45],[.55,.45,.25],[.5,.48,.47],[.42,.3,.18],[.5,.5,.5],[.55,.35,.28],[.65,.52,.1],[.9,.94,.95],[.38,.44,.33],[.5,.4,.25],[.5,.4,.25]];
const vaza = b => b===7||b===9||b===11||b===13;   // recortados
const world = new Uint8Array(N*N*H);
export const get = (x,y,z) => (x<-R||x>=R||z<-R||z>=R||y>=H) ? 0 : y<0 ? 3 : world[id(x,y,z)];
const set = (x,y,z,b) => { if (x>=-R&&x<R&&z>=-R&&z<R&&y>=0&&y<H) world[id(x,y,z)] = b; };
const plantas = [];
export const alt = new Int16Array(N*N);
const A = (x,z) => alt[(x+R)+N*(z+R)];
export const chao = 7; // altura do piso dos palcos (topo do bloco)

function altura(x,z){
  let h = 6.2 + noise(x/14,z/14)*2.2 + noise(x/6,z/6,2)*.8;
  const mont = sm(-26,-52,z) , pico = noise(x/17,z/17,5)*.75+noise(x/7,z/7,6)*.25;
  h += mont*(6 + pico*28);
  h += sm(48,60,Math.abs(x))*8*noise(x/9,z/9,8);
  const lx=(x-17)/14, lz=(z+31)/8.5, d=lx*lx+lz*lz; h += (2-h)*sm(1.5,.6,d);          // lago
  const g=sm(9,4,Math.hypot(x+13,(z+27)*1.1)); h += g*5*noise(x/3,z/3,9);              // rochas do Grok
  for (const [px,pz] of Object.values(LUGAR)) { const dx=Math.max(0,Math.abs(x-px)-7), dz=Math.max(0,Math.abs(z-pz+.5)-8.5); h += (chao-h)*sm(5,0,Math.hypot(dx,dz)); }
  if (x>-46&&x<-14&&z>-9&&z<4) h += (chao-h);
  return Math.round(h);
}
function arvore(x,z,tipo,s){
  const y=A(x,z); if (y<=AGUA) return;
  if (tipo==='spruce'){ const h=8+Math.floor(hash(x,z,s)*4);
    for(let i=0;i<h;i++) set(x,y+i,z,8);
    for(let i=2;i<=h+1;i++){ const r=i>h-1?(i>h?0:1):((h-i)%2?1:2)+(i<h*.5?1:0); for(let a=-r;a<=r;a++)for(let b=-r;b<=r;b++) if((Math.abs(a)+Math.abs(b)<=r+.5)&&!get(x+a,y+i,z+b)) set(x+a,y+i,z+b,9);} return; }
  const c=tipo==='cherry', h=c?6:5+Math.floor(hash(x,z,s)*2), f=c?11:7, rx=c?3.9:2.9, ry=c?2.4:2.5;
  for(let i=0;i<h;i++) set(x,y+i,z,c?10:6);
  for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)for(let k=-3;k<=3;k++){ const d=(a*a+b*b)/(rx*rx)+k*k/(ry*ry)+hash(x+a,z+b,k+20)*.35; if(d<1.05&&!get(x+a,y+h+k,z+b)) set(x+a,y+h+k,z+b,f); }
  if(c) for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++) if(Math.hypot(a,b)<4&&hash(x+a,z+b,77)<.18){ let q=y+h-1; while(q>y+2&&!get(x+a,q,z+b)) q--; if(get(x+a,q+1,z+b)===11) set(x+a,q,z+b,11);}
}
function casa(x,z,w,d,par,tel){
  const y=chao;
  for(let a=0;a<w;a++)for(let b=0;b<d;b++){ set(x+a,y-1,z+b,4); for(let k=0;k<5;k++){ const q=(a===0||a===w-1), p=(b===0||b===d-1);
    if(q&&p) set(x+a,y+k,z+b,6); else if(q||p) set(x+a,y+k,z+b,k===0?4:par); } }
  const m=Math.floor(w/2);
  set(x+m,y,z+d-1,23); set(x+m,y+1,z+d-1,24);
  for(const o of [-2,2]) for(const k of [1,2]) if(m+o>0&&m+o<w-1) set(x+m+o,y+k,z+d-1,13);
  for(let b=2;b<d-2;b++) { set(x,y+2,z+b,13); set(x+w-1,y+2,z+b,13); }
  for(let i=0;i<=m+1;i++) for(let b=-1;b<=d;b++){ const yy=y+4+i; for(const xx of [x-1+i,x+w-i]) set(xx,yy,z+b,tel); if(b===0||b===d-1) for(let xx=x+i;xx<x+w-i;xx++) if(!get(xx,yy,z+b)) set(xx,yy,z+b,par); }
  for(let k=5;k<10;k++) set(x+1,y+k,z+1,19);
}
export function gerar(){
  for(let x=-R;x<R;x++)for(let z=-R;z<R;z++){ const h=altura(x,z); alt[(x+R)+N*(z+R)]=h;
    const pedra = h>13+noise(x/4,z/4,3)*4 || (Math.hypot(x+13,z+27)<9&&noise(x/3,z/3,9)>.42&&h>chao);
    for(let y=0;y<h;y++) set(x,y,z, y<h-4?3 : h<=AGUA+1?(y===h-1?12:2) : pedra?(hash(x>>1,z>>1,y>>1)<.25?18:hash(x,z,y)<.08?22:3) : y===h-1?(h>27?21:1):2);
    if(h>26) set(x,h-1,z,21);
  }
  casa(-39,-7,9,8,5,17); casa(-24,-8,8,7,17,4); casa(-49,-4,7,7,5,17);
  for(let x=-46;x<4;x++) for(let k=0;k<3;k++){ const z=5+k+Math.round(Math.sin(x/6)*1.2); if(get(x,A(x,z)-1,z)===1&&hash(x,z,4)<.9) set(x,A(x,z)-1,z,15); }
  for(const [x,y,z] of [[-34,0,2],[-33,0,2],[-33,1,2],[-22,0,1]]) set(x,chao+y,z,20);
  const livre=(x,z,m)=>Object.values(LUGAR).every(([px,pz])=>!(Math.abs(x-px)<m+3&&z>pz-11&&z<pz+11));
  for(const [x,z,t] of [[39,-22,'cherry'],[51,-20,'cherry'],[45,-27,'cherry'],[55,-19,'cherry'],[35,-20,'cherry'],[24,2,'oak'],[38,3,'oak'],[31,-3,'oak'],[-7,-3,'oak'],[8,-2,'oak'],[-20,-19,'spruce'],[-3,-23,'spruce'],[-22,-27,'spruce'],[-3,-28,'spruce'],[9,-19,'oak'],[-17,1,'oak'],[-40,8,'oak'],[-19,11,'oak']]) arvore(x,z,t,1);
  for(let i=0;i<260;i++){ const x=Math.floor(hash(i,1,40)*112-56), z=Math.floor(hash(i,2,40)*108-54); const a=A(x,z);
    if(!livre(x,z,8)||a<=AGUA+1||a>19||get(x,a-1,z)!==1||(x>-52&&x<-13&&z>-12&&z<9)) continue;
    let perto=false; for(let a1=-3;a1<=3&&!perto;a1++)for(let b=-3;b<=3;b++) if([6,8,10].includes(get(x+a1,a,z+b))) perto=true;
    if(!perto) arvore(x,z, x>33&&z<2?'cherry': z<-14?'spruce':'oak',i); }
  for(let x=-R+1;x<R-1;x++)for(let z=-R+1;z<R-1;z++){ const y=A(x,z); if(get(x,y-1,z)!==1||get(x,y,z)) continue;
    const palco=Object.values(LUGAR).some(([px,pz])=>Math.abs(x+.5-px)<2.6&&z>pz-9.5&&z<pz+7), frente=Object.values(LUGAR).some(([px,pz])=>Math.abs(x+.5-px)<4&&z>pz-.6&&z<pz+8)||Object.values(LUGAR).some(([px,pz])=>Math.abs(x+.5-px)<8&&Math.abs(z+.5-pz+.6)<2.2); if(frente||(palco&&hash(x,z,54)<.72)) continue;
    const r=hash(x,z,50), n=noise(x/5,z/5,51), flor=Math.hypot(x-30,z-10)<13?.34:.045;
    const F=['poppy','dandelion','cornflower','allium','azure_bluet','oxeye_daisy','pink_tulip'];
    if(r<flor) plantas.push([x,y,z,L(F[Math.floor(noise(x/4,z/4,52)*3.5+hash(x,z,53)*3.4)%7])]);
    else if(r<flor+.16+n*.42) plantas.push([x,y,z,L('short_grass')]); }
}
export const SOL = new THREE.Vector3(.62,.62,.52).normalize();
// ---- luz: raios em hemisfério, por vértice ----
const DIR=[]; for(let i=0;i<40;i++){ const u=(i+.5)/40, r=Math.sqrt(u), p=i*2.39996; DIR.push([r*Math.cos(p),r*Math.sin(p),Math.sqrt(1-u)]); }
const FACE=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];
export function malha(crateras){
  const some=(x,y,z)=>{ for(const c of crateras){ const dx=x+.5-c[0],dy=(y+.5-c[1])*1.25,dz=z+.5-c[2]; if(dx*dx+dy*dy+dz*dz < c[3]*c[3]*(.75+.4*hash(x,z,y+90))) return true;} return false; };
  const g=crateras.length ? (x,y,z)=>{ const b=get(x,y,z); return b&&some(x,y,z)?0:b; } : get;
  const raio=(ox,oy,oz,dx,dy,dz,max)=>{ let x=Math.floor(ox),y=Math.floor(oy),z=Math.floor(oz); const sx=dx>0?1:-1,sy=dy>0?1:-1,sz=dz>0?1:-1,ix=Math.abs(1/dx),iy=Math.abs(1/dy),iz=Math.abs(1/dz);
    let tx=(dx>0?x+1-ox:ox-x)*ix, ty=(dy>0?y+1-oy:oy-y)*iy, tz=(dz>0?z+1-oz:oz-z)*iz;
    for(let i=0;i<max;i++){ const b=g(x,y,z); if(b&&b!==13&&!(vaza(b)&&i===0)) return b; if(tx<ty&&tx<tz){x+=sx;tx+=ix;}else if(ty<tz){y+=sy;ty+=iy;}else{z+=sz;tz+=iz;} if(y>=H) return 0; } return 0; };
  const cache=new Map();
  const luz=(x,y,z,f)=>{ const k=((x+R)*131+(z+R))*50*6+y*6+f; let v=cache.get(k); if(v) return v;
    const n=FACE[f]; let r=0,gg=0,b=0, w=0; const ax=n[0]?2:0, up=n[1]!==0, cx=x+n[0]*.04, cy=y+n[1]*.04, cz=z+n[2]*.04;
    // quatro pontos ao redor do vértice, só os que estão no ar
    const T=[]; for(const a of [-.12,.12]) for(const c of [-.12,.12]){ const p=n[0]?[cx,cy+a,cz+c]:n[1]?[cx+a,cy,cz+c]:[cx+a,cy+c,cz]; const q=g(Math.floor(p[0]),Math.floor(p[1]),Math.floor(p[2])); T.push(q&&!vaza(q)?null:p); }
    for(let i=0;i<40;i++){ const p=T[i&3]; w++; if(!p) continue; const d=DIR[i]; const D=n[0]?[d[2]*n[0],d[0],d[1]]:n[1]?[d[0],d[2]*n[1],d[1]]:[d[0],d[1],d[2]*n[2]];
      const h=raio(p[0],p[1],p[2],D[0]||1e-6,D[1]||1e-6,D[2]||1e-6,18);
      if(!h){ if(D[1]>-.05){ const e=Math.max(0,D[1]); r+=.62-.22*e; gg+=.72-.12*e; b+=.86+.14*e; } else {r+=.16;gg+=.2;b+=.1;} }
      else { const c=COR[h]; r+=c[0]*.34; gg+=c[1]*.32; b+=c[2]*.28; } }
    let sol=0; for(const p of T) if(p&&n[0]*SOL.x+n[1]*SOL.y+n[2]*SOL.z>0&&!raio(p[0],p[1],p[2],SOL.x,SOL.y,SOL.z,44)) sol+=.25;
    v=[r/w,gg/w,b/w,sol]; cache.set(k,v); return v; };
  const mk=()=>({p:[],n:[],u:[],l:[],i:[]}), S=mk(), C=mk(), W=mk();
  const quad=(G,vs,n,layer,Ls,sway)=>{ const o=G.p.length/3; const UV=[[0,1],[1,1],[1,0],[0,0]];
    vs.forEach((v,k)=>{ G.p.push(...v); G.n.push(...n); G.u.push(UV[k][0],UV[k][1],layer,sway?sway[k]:0); G.l.push(...Ls[k]); });
    const s=q=>Ls[q][0]+Ls[q][1]+Ls[q][3]; if(s(0)+s(2)>s(1)+s(3)) G.i.push(o,o+1,o+2,o,o+2,o+3); else G.i.push(o+1,o+2,o+3,o+1,o+3,o); };
  const V=[ [[1,0,1],[1,0,0],[1,1,0],[1,1,1]], [[0,0,0],[0,0,1],[0,1,1],[0,1,0]], [[0,1,1],[1,1,1],[1,1,0],[0,1,0]], [[0,0,0],[1,0,0],[1,0,1],[0,0,1]], [[0,0,1],[1,0,1],[1,1,1],[0,1,1]], [[1,0,0],[0,0,0],[0,1,0],[1,1,0]] ];
  for(let y=0;y<H;y++)for(let z=-R;z<R;z++)for(let x=-R;x<R;x++){ const b=g(x,y,z);
    if(!b){ if(y===AGUA-1&&y>=A(x,z)) quad(W,V[2].map(v=>[x+v[0],y+.86,z+v[2]]),[0,1,0],0,[0,1,2,3].map(()=>[.7,.8,.95,1])); continue; }
    if(!vaza(b)&&g(x+1,y,z)&&g(x-1,y,z)&&g(x,y+1,z)&&g(x,y-1,z)&&g(x,y,z+1)&&g(x,y,z-1)&&![x+1,x-1].some(q=>vaza(g(q,y,z)))&&![y+1,y-1].some(q=>vaza(g(x,q,z)))&&![z+1,z-1].some(q=>vaza(g(x,y,q)))) continue;
    for(let f=0;f<6;f++){ const n=FACE[f],o=g(x+n[0],y+n[1],z+n[2]); if(o&&(!vaza(o)||(o===b))) continue; if(f===3&&y===0) continue;
      if((x===-R&&f===1)||(x===R-1&&f===0)||(z===R-1&&f===4)||(z===-R&&f===5)) continue;
      const vs=V[f].map(v=>[x+v[0],y+v[1],z+v[2]]), folha=b===7||b===9||b===11;
      quad(vaza(b)?C:S,vs,n,B[b][f===2?0:f===3?2:1],vs.map(v=>luz(v[0],v[1],v[2],f)),folha?[.25,.25,.25,.25]:null); } }
  for(const [x,y,z,l] of plantas){ if(some(x,y-1,z)||some(x,y,z)) continue; const li=luz(x,y,z,2),lj=luz(x+1,y,z+1,2),m=li.map((q,i)=>(q+lj[i])/2), low=m.map((q,i)=>i<3?q*.62:q);
    const ox=(hash(x,z,60)-.5)*.35, oz=(hash(x,z,61)-.5)*.35, a=.08,c=.92;
    for(const [p,q] of [[[a,a],[c,c]],[[c,a],[a,c]]]) quad(C,[[x+p[0]+ox,y,z+p[1]+oz],[x+q[0]+ox,y,z+q[1]+oz],[x+q[0]+ox,y+1,z+q[1]+oz],[x+p[0]+ox,y+1,z+p[1]+oz]],[0,1,0],l,[low,low,m,m],[0,0,1,1]); }
  const geo=G=>{ const q=new THREE.BufferGeometry(); q.setAttribute('position',new THREE.Float32BufferAttribute(G.p,3)); q.setAttribute('normal',new THREE.Float32BufferAttribute(G.n,3)); q.setAttribute('aUv',new THREE.Float32BufferAttribute(G.u,4)); q.setAttribute('aLuz',new THREE.Float32BufferAttribute(G.l,4)); q.setIndex(G.i); return q; };
  return { solido:geo(S), corte:geo(C), agua:geo(W), tri:(S.i.length+C.i.length)/3 };
}
