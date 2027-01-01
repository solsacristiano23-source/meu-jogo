// Fogos de artifício do Minecraft: mesmas texturas (particle/spark_*, flash, firework_rocket), formas, velocidade, atrito e rastro do jogo.
import {THREE,D,px,V} from './porta.js';
import {hash} from '../mundo.js';
const CAP=36000,TI=20,lin=v=>Math.pow(v/255,2.2),cor=h=>[h>>16&255,h>>8&255,h&255].map(lin);
export const TINTA={vermelho:0xB3312C,verde:0x3B511A,azul:0x253192,roxo:0x7B2FBE,ciano:0x287697,rosa:0xD88198,lima:0x41CD34,amarelo:0xDECF2A,azulclaro:0x6689D3,magenta:0xC354CD,laranja:0xEB8844,branco:0xF0F0F0,ceu:0x3AB3DA,pink:0xF0609A};
const ESTRELA=[[0,1],[.3455,.309],[.9511,.309],[.3796,-.1265],[.6122,-.8041],[0,-.3592]],CREEPER=[[0,.2],[.2,.2],[.2,.6],[.6,.6],[.6,.2],[.2,.2],[.2,0],[.4,0],[.4,-.6],[.2,-.6],[.2,-.4],[0,-.4]];
// velocidades iniciais (blocos por tique), como no FireworkParticles do jogo
function saidas(tipo,s){ let k=0;const r=()=>hash(s,k++,31),ga=()=>(r()+r()+r()-1.5)*1.15,o=[];
  if(tipo==='bola'||tipo==='bolinha'){const n=tipo==='bola'?4:2,v=tipo==='bola'?.5:.25;for(let y=-n;y<=n;y++)for(let x=-n;x<=n;x++)for(let z=-n;z<=n;z++){const a=x+(r()-r())*.5,b=y+(r()-r())*.5,c=z+(r()-r())*.5,d=Math.hypot(a,b,c)/v+ga()*.05;o.push([a/d,b/d,c/d]);if(y!==-n&&y!==n&&x!==-n&&x!==n)z+=n*2-1;}}
  else if(tipo==='estouro'){const a=ga()*.05,b=ga()*.05;for(let i=0;i<70;i++)o.push([.5*(ga()*.25+a),.5*(ga()*.25+.5),.5*(ga()*.25+b)].map(v=>v*1.1));}
  else {const P=tipo==='estrela'?ESTRELA:CREEPER,e=tipo==='estrela'?.34:.034;o.push([P[0][0]*.5,P[0][1]*.5,0]);for(let i=0;i<3;i++){const g=i*Math.PI*e;for(let j=1;j<P.length;j++)for(let t=.25;t<=1;t+=.25){const x=(P[j-1][0]+(P[j][0]-P[j-1][0])*t)*.5,y=(P[j-1][1]+(P[j][1]-P[j-1][1])*t)*.5;for(const q of [-1,1])o.push([x*Math.cos(g)*q,y,x*Math.sin(g)*q]);}}}
  return o; }
// letras 5x7: cada quadradinho aceso vira 4 faíscas
const FONTE={H:'1000110001100011111110001'+'1000110001',A:'0111010001100011111110001'+'1000110001',P:'1111010001100011111010000'+'1000010000',Y:'1000110001010100010000100'+'0010000100',N:'1000111001101011001110001'+'1000110001',E:'1111110000100001111010000'+'1000011111',W:'1000110001100011010110101'+'1101110001',R:'1111010001100011111010100'+'1001010001'};
const letras=w=>{const o=[],n=w.length*6-1;[...w].forEach((c,i)=>[...FONTE[c]].forEach((b,j)=>{if(b==='1')for(const a of [-.25,.25])for(const e of [-.25,.25])o.push([i*6+j%5-(n-1)/2+a,3-Math.floor(j/5)+e]);}));return o;};
const memo={};
export async function fazFogos(){ const N=10,T=32,a=new Uint8Array(N*T*T*4);
  for(let i=0;i<N;i++){const [p,w,h]=await px(D.ent['fogos'+i]);const n=Math.round(Math.sqrt(p.length/4));for(let y=0;y<T;y++)for(let x=0;x<T;x++){const o=(Math.floor(y*n/T)*n+Math.floor(x*n/T))*4,d=(y*N*T+i*T+x)*4;for(let e=0;e<4;e++)a[d+e]=p[o+e];}}
  const tx=new THREE.DataTexture(a,N*T,T);tx.needsUpdate=true; const g=new THREE.BufferGeometry(),A={};for(const [k,z] of [['position',3],['aQ',4],['aCo',4]])g.setAttribute(k,A[k]=new THREE.Float32BufferAttribute(new Float32Array(CAP*4*z),z));
  const ix=new Uint32Array(CAP*6);for(let i=0;i<CAP;i++)ix.set([0,1,2,0,2,3].map(v=>v+i*4),i*6);g.setIndex(new THREE.BufferAttribute(ix,1));
  const m=new THREE.Mesh(g,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,side:THREE.DoubleSide,uniforms:{t:{value:tx}},vertexShader:`in vec4 aQ,aCo; out vec2 u; out vec4 c; void main(){ c=aCo; u=vec2((aQ.w+aQ.x*.5+.5)/10.,.5-aQ.y*.5); vec4 p=viewMatrix*vec4(position,1.); p.xy+=aQ.xy*aQ.z; gl_Position=projectionMatrix*p; }`,
   fragmentShader:`layout(location=0) out vec4 fc; in vec2 u; in vec4 c; uniform sampler2D t; void main(){ vec4 k=texture(t,u); float a=k.a*c.a; if(a<.02)discard; fc=vec4(pow(k.rgb,vec3(2.2))*c.rgb,a); }`}));
  m.frustumCulled=false;m.layers.set(3);m.renderOrder=20;m.A=A;return m; }
// L: [instante, x, altura, z, tipo, [cores], cor final ou null, {rastro, pisca}]. Devolve a luz que cada estouro joga em volta.
const subida=y=>(-.05+Math.sqrt(.0025+.08*Math.max(.1,y-.3)))/.04;
export const sobe=y=>subida(y)/TI;
export function fogos(m,t,L){ const {position:P,aQ:Q,aCo:C}=m.A;let n=0;const on=[],poe=(x,y,z,s,sp,c,a,f=2.3)=>{if(n>=CAP)return;for(let i=0;i<4;i++){const o=n*4+i;P.array[o*3]=x;P.array[o*3+1]=y;P.array[o*3+2]=z;Q.array[o*4]=i===0||i===3?-1:1;Q.array[o*4+1]=i<2?-1:1;Q.array[o*4+2]=s;Q.array[o*4+3]=sp;C.array[o*4]=c[0]*f;C.array[o*4+1]=c[1]*f;C.array[o*4+2]=c[2]*f;C.array[o*4+3]=a;}n++;};
  const an=k=>(1-Math.pow(.91,k))/.09,cai=k=>.0444*(k-an(k)),vive=(x,y,z,s,ag,vi,c,fi)=>{if(ag>=vi)return;let k=c,a=1;if(ag>vi/2){a=1-(ag-vi/2)/vi;if(fi){const q=1-Math.pow(.8,ag-vi/2);k=c.map((v,e)=>v+(fi[e]-v)*q);}}poe(x,y,z,s,Math.min(7,Math.floor(ag*8/vi)),k,a);};
  L.forEach(([t0,X,Y,Z,tipo,cs,fim,o={}],i)=>{const u=(t-t0)*TI,su=subida(Y),br=[.8,.8,.8];
    // foguete subindo com o rastro branco
    if(u>-su&&u<0){const k=u+su;poe(X,.3+.05*k+.02*k*k,Z,.42,9,[1,1,1],1,.75);} if(u>-su&&u<50)for(let k=0;k<su;k++){const ag=u+su-k;if(ag<=0)continue;const vy=.05+.04*k,g=e=>(hash(k,i,e)-.5)*.10;vive(X+g(1)*an(ag),.3+.05*k+.02*k*k-vy*.5*an(ag)-cai(ag),Z+g(2)*an(ag),.075+.075*hash(k,i,4),ag+14,48+12*hash(k,i,5),br);}
    if(u<0)return;const key=tipo+(o.w||'')+i,vs=memo[key]??=o.w?letras(o.w):saidas(tipo,i+1),cc=cs.map(q=>cor(TINTA[q])),fc=fim?cor(TINTA[fim]):null;on.push([cc[0],Math.exp(-u/9)]);if(u<4)poe(X,Y,Z,(tipo==='bolinha'?1.5:3.55)*Math.sin((u*.9+.25)*.25*Math.PI),8,cc[0].map(v=>v*.6+.4),Math.max(0,.6-u*.125),1.5);
    // palavra: as faíscas saem do estouro, param formando as letras e ficam brilhando; em volta, um estouro comum que some rápido
    if(o.w){const ab=1-Math.pow(.80,u),cs2=memo['b'+i]??=saidas('bola',i+40),[ux,uy,uz]=o.cima;
      cs2.forEach((v,j)=>{const vi=16+Math.floor(9*hash(j,i,7));vive(X+v[0]*an(u),Y+v[1]*an(u)-cai(u),Z+v[2]*an(u),.07+.06*hash(j,i,8),u,vi,cc[j%cc.length],null);});
      vs.forEach(([a,b],j)=>{const x=-a*o.e*ab,y=b*o.e*ab,q=(hash(j,i,3)-.5)*.05,c=cc[0],br_=Math.floor(u/2+hash(j,i,4)*9)%5;poe(X+x+q,Y+y*uy-.0035*u,Z+y*uz,o.e*(br_===0?.40:.47),br_===0?2:br_%2?0:3,c,1,1.75);});return;}
    vs.forEach((v,j)=>{const vi=48+Math.floor(12*hash(j,i,7)),s=.075+.075*hash(j,i,8),c=cc[Math.floor(hash(j,i,9)*cc.length)],em=k=>[X+v[0]*an(k),Y+v[1]*an(k)-cai(k),Z+v[2]*an(k)];
      if(!o.pisca||u<vi/3||Math.floor((Math.floor(u)+vi)/3)%2===0)vive(...em(u),s,u,vi,c,fc);
      if(o.rastro)for(let k=(vi%2?1:2);k<Math.min(u,vi/2);k+=2)vive(...em(k),.075+.075*hash(j,k,i),vi/2+u-k,vi,c,fc);});});
  m.geometry.setDrawRange(0,n*6);for(const k of [P,Q,C])k.needsUpdate=true;return on.sort((a,b)=>b[1]-a[1]); }
