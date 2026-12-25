// Direção: câmera, atuação, explosões e textos na tela para um instante t.
import * as THREE from 'three';
import { gerar, malha, alt, chao, hash, R, TEX, BLOCO, get, SOL } from './mundo.js';
import { criar, creeper, ELENCO } from './atores.js';
import { Motor, U, materiais } from './motor.js';
import { montar, LUGAR, MORTE, FPS } from './timeline.mjs';
const IAS=['CHATGPT','GEMINI','GROK','DEEPSEEK','CLAUDE'], NOME={CHATGPT:'ChatGPT',GEMINI:'Gemini',GROK:'Grok',DEEPSEEK:'DeepSeek',CLAUDE:'Claude'};
const TAG={CHATGPT:'o animado demais',GEMINI:'o que "pesquisou aqui"',GROK:'o debochado',DEEPSEEK:'o que pensa demais',CLAUDE:'o educado demais'};
const W=1080,Hh=1920; let D,TL,M,mats,cena,atores={},creep,mundo={},nivel=-1,ctx,cv,fonte={},partM,debM,atlas;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ease=x=>{x=clamp(x);return x*x*(3-2*x);}, mix=(a,b,k)=>a+(b-a)*k, faixa=(t,a,b)=>ease((t-a)/(b-a));
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const img=s=>new Promise((k,e)=>{const i=new Image();i.onload=()=>k(i);i.onerror=()=>e(Error('imagem'));i.src=s;});
async function texturas(){
  const n=TEX.length,c=document.createElement('canvas');c.width=c.height=16;const g=c.getContext('2d',{willReadFrequently:true}),dados=new Uint8Array(n*1024),nor=new Uint8Array(n*1024);
  const tinta=(cor)=>{const q=g.getImageData(0,0,16,16);for(let i=0;i<1024;i+=4)for(let k=0;k<3;k++)q.data[i+k]=q.data[i+k]*cor[k]/255;g.putImageData(q,0,0);};
  const GR=[134,186,82]; for(let l=0;l<n;l++){ const nm=TEX[l]; g.clearRect(0,0,16,16);
    const f=k=>D.tex['blocks/'+k];
    if(nm==='grass_top'){g.drawImage(await img(f('grass_block_top')),0,0);tinta(GR);}
    else if(nm==='grass_side'){g.drawImage(await img(f('grass_block_side_overlay')),0,0);tinta(GR);const o=await createImageBitmap(c);g.clearRect(0,0,16,16);g.drawImage(await img(f('grass_block_side')),0,0);g.drawImage(o,0,0);}
    else {g.drawImage(await img(f(nm)),0,0,16,16,0,0,16,16); if(nm==='short_grass')tinta(GR); if(nm==='oak_leaves')tinta([118,170,60]); if(nm==='spruce_leaves')tinta([97,153,97]);}
    const q=g.getImageData(0,0,16,16).data; let mr=0,mg=0,mb=0,m=0; for(let i=0;i<1024;i+=4)if(q[i+3]>127){mr+=q[i];mg+=q[i+1];mb+=q[i+2];m++;}
    const lum=(x,y)=>{const i=(((y+16)%16)*16+(x+16)%16)*4;return (q[i]+q[i+1]+q[i+2])/765;};
    for(let y=0;y<16;y++)for(let x=0;x<16;x++){const i=(y*16+x)*4,o=l*1024+i; const a=q[i+3]>127; dados[o]=a?q[i]:mr/m;dados[o+1]=a?q[i+1]:mg/m;dados[o+2]=a?q[i+2]:mb/m;dados[o+3]=q[i+3];
      nor[o]=clamp(.5+(lum(x-1,y)-lum(x+1,y))*1.1)*255;nor[o+1]=clamp(.5+(lum(x,y+1)-lum(x,y-1))*1.1)*255;nor[o+2]=255;nor[o+3]=255;} }
  const mk=a=>{const t=new THREE.DataArrayTexture(a,16,16,n);t.format=THREE.RGBAFormat;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.NearestFilter;t.generateMipmaps=true;t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;t.needsUpdate=true;return t;};
  U.uTex.value=mk(dados);U.uNor.value=mk(nor);
  atlas=document.createElement('canvas');atlas.width=512;atlas.height=128;const h=atlas.getContext('2d');h.imageSmoothingEnabled=false;
  for(let i=0;i<16;i++)h.drawImage(await img(D.tex['particle/explosion_'+i]),i*32,0,32,32); for(let i=0;i<12;i++)h.drawImage(await img(D.tex['particle/big_smoke_'+i]),i*32,32,32,32); h.drawImage(await img(D.tex['particle/heart']),12*32,32,32,32); h.fillStyle='#fff';h.fillRect(0,64,32,32);
  const t=new THREE.CanvasTexture(atlas);t.magFilter=t.minFilter=THREE.NearestFilter;t.generateMipmaps=false;t.flipY=false;mats.part.uniforms.uAtl.value=t;
}
const bumDe=c=>{const [x,z]=LUGAR[c.quem];return V(x,chao+.6,z-1.35);};
function nivelMundo(k){ if(k===nivel) return; nivel=k; if(!mundo[k]){ const cr=TL.cenas.filter(c=>c.bum&&c.quem!=='HOST').slice(0,k).map(c=>{const p=bumDe(c);return [p.x,p.y-.5,p.z,2.9];}); const m=malha(cr); mundo[k]=[new THREE.Mesh(m.solido,mats.solido),new THREE.Mesh(m.corte,mats.corte),new THREE.Mesh(m.agua,mats.agua)]; mundo[k].forEach((q,i)=>{q.frustumCulled=false;q.renderOrder=i;(i===2?cena.semSombra:cena).add(q);}); }
  for(const i in mundo) mundo[i].forEach(q=>q.visible=+i===k); }
window.preparar=async d=>{ D=d; TL=montar(d.ep,d.palavras); mats=materiais(); M=new Motor(W,Hh); cena=new THREE.Scene(); cena.semSombra=new THREE.Group(); cena.add(cena.semSombra);
  cena.matrixWorldAutoUpdate=true; await texturas(); gerar();
  const ceu=new THREE.Mesh(new THREE.SphereGeometry(50,24,16),mats.ceu); ceu.frustumCulled=false; ceu.renderOrder=1.5; cena.semSombra.add(ceu);
  const nv=[]; for(let x=-20;x<20;x++)for(let z=-20;z<20;z++) if(hash(x>>1,z,300)*.6+hash(x>>2,z>>1,301)*.6>.78) nv.push([x*11,62,z*11]);
  const nm=new THREE.InstancedMesh(new THREE.BoxGeometry(11.01,4,11.01),mats.nuvem,nv.length); nv.forEach((p,i)=>nm.setMatrixAt(i,new THREE.Matrix4().setPosition(...p))); nm.frustumCulled=false; nm.renderOrder=3; cena.semSombra.add(nm); cena.nuvem=nm;
  for(const n of ['HOST',...IAS]) cena.add((atores[n]=criar(n,mats.ator)).root);
  const ci=await img(D.tex['entity/creeper/creeper']),c=document.createElement('canvas');c.width=64;c.height=32;const g=c.getContext('2d');g.drawImage(ci,0,0); mats.creep=mats.ator.clone(); mats.creep.uniforms={...U,uBranco:{value:0}}; creep=creeper(mats.creep,g.getImageData(0,0,64,32).data); cena.add(creep.root);
  const pg=new THREE.InstancedBufferGeometry(),pl=new THREE.PlaneGeometry(1,1); pg.index=pl.index;pg.setAttribute('position',pl.attributes.position); for(const [k,s] of [['iPos',4],['iCor',4],['iQ',1]])pg.setAttribute(k,new THREE.InstancedBufferAttribute(new Float32Array(400*s),s)); partM=new THREE.Mesh(pg,mats.part);partM.frustumCulled=false;partM.renderOrder=5;cena.semSombra.add(partM);
  const bg=new THREE.BoxGeometry(1,1,1),u=bg.attributes.uv,a4=new Float32Array(u.count*4);for(let i=0;i<u.count;i++){a4[i*4]=u.getX(i);a4[i*4+1]=1-u.getY(i);}bg.setAttribute('aUv',new THREE.BufferAttribute(a4,4));bg.setAttribute('iL',new THREE.InstancedBufferAttribute(new Float32Array(90),1)); debM=new THREE.InstancedMesh(bg,mats.deb,90);debM.frustumCulled=false;cena.add(debM);
  cv=document.createElement('canvas');cv.width=W;cv.height=Hh;document.body.appendChild(cv);ctx=cv.getContext('2d',{willReadFrequently:true});
  await prepararFonte(); return {dur:TL.dur,ev:TL.ev,cenas:TL.cenas.map(c=>[c.id,c.t0,c.t1,c.pavio,c.bum])}; };
// ---- fonte do jogo, com acentos compostos ----
async function prepararFonte(){ const i=await img(D.tex['font/ascii']),c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(i,0,0);const q=g.getImageData(0,0,128,128).data;
  for(let n=33;n<127;n++){const px=[];let mx=0;for(let y=0;y<8;y++)for(let x=0;x<8;x++)if(q[((n>>4)*8+y)*512+((n&15)*8+x)*4+3]>50){px.push([x,y]);mx=Math.max(mx,x);}fonte[String.fromCharCode(n)]={px,w:mx+2};} fonte[' ']={px:[],w:4}; }
const ACE={'\u0301':[[3,0],[2,1]],'\u0300':[[1,0],[2,1]],'\u0302':[[2,0],[1,1],[3,1]],'\u0303':[[1,0],[2,0],[4,0],[0,1],[3,1]].map(([x,y])=>[x,y]),'\u0327':[[2,8],[1,9]]};
function glifos(s){const out=[];let x=0;for(const ch of s.normalize('NFD')){ if(ACE[ch]){const u=out.at(-1);const base=/[A-Z]/.test(u.ch)?-3:0;const est=u.ch==='i'?-1:0; if(u.ch==='i')u.px=u.px.filter(p=>p[1]>1); u.px=u.px.concat(ACE[ch].map(([a,b])=>[a+est,ch==='\u0327'?b-1:b+base]));continue;} const f=fonte[ch]||fonte['?'];out.push({ch,x,px:f.px});x+=f.w;} return [out,x-1];}
function texto(s,x,y,e,cor,{centro=0,sombra=1,contorno=0}={}){ const [g,w]=glifos(s); if(centro)x-=w*e/2; x=Math.round(x);y=Math.round(y);
  const des=(dx,dy,c,ex=0)=>{ctx.fillStyle=c;for(const q of g)for(const [a,b] of q.px)ctx.fillRect(x+(q.x+a)*e+dx-ex,y+b*e+dy-ex,e+2*ex,e+2*ex);};
  if(contorno)des(0,e*.6,'#000',contorno),des(0,0,'#000',contorno); else if(sombra)des(e,e,'rgba(20,20,20,.85)'); des(0,0,cor); return w*e; }
const larg=(s,e)=>glifos(s)[1]*e;
// ---- atuação ----
const boca=(c,t)=>{const v=D.env[c.id];if(!v)return 0;const i=(t-c.fala)*60;if(i<0||i>=v.length-1)return 0;const k=i|0;return mix(v[k],v[k+1],i-k);};
const REPOUSO=(t,s)=>({hip:[.02,0,0],head:[0,0,0],be:[.05+Math.sin(t*1.7+s)*.03,0,.09],bd:[.05-Math.sin(t*1.7+s)*.03,0,-.09],ce:[-.2,0,0],cd:[-.2,0,0],pe:[0,0,.03],pd:[0,0,-.03],je:[0,0,0],jd:[0,0,0],y:0});
const GESTO={ // poses [corpo parcial]
  abre:{be:[-.9,0,.55],bd:[-.9,0,-.55],ce:[-.9,0,0],cd:[-.9,0,0]}, dedo:{bd:[-1.5,0,-.35],cd:[-1.35,0,0],be:[-.2,0,.15],ce:[-.6,0,0]}, prancheta:{be:[-.75,0,.05],ce:[-1.05,.3,0],bd:[-1.1,0,.25],cd:[-1.2,0,0]},
  cruza:{be:[-.75,0,-.45],bd:[-.7,0,.45],ce:[-1.45,0,0],cd:[-1.45,0,0]}, aponta:{bd:[-1.55,0,0],cd:[-.05,0,0],be:[.1,0,.15],ce:[-.4,0,0]}, queixo:{bd:[-1.05,0,.3],cd:[-2.0,0,0],be:[-.7,0,-.4],ce:[-1.5,0,0]}, coracao:{bd:[-.7,0,.5],cd:[-1.5,0,0],be:[-.3,0,.14],ce:[-.75,0,0]}, carinho:{bd:[-1.35,0,0],cd:[-.25,0,0],be:[-.5,0,.3],ce:[-.7,0,0]}, micro:{bd:[-.85,0,.2],cd:[-1.75,0,0],be:[-.15,0,.12],ce:[-.4,0,0]}, microAbre:{bd:[-.85,0,.2],cd:[-1.75,0,0],be:[-1.1,0,.75],ce:[-.7,0,0]}, cabeca:{be:[-2.5,0,.35],bd:[-2.5,0,-.35],ce:[-1.6,0,-.3],cd:[-1.6,0,.3]}, busca:{be:[-1.2,0,.12],ce:[-.7,0,0],bd:[-1.35,0,.1],cd:[-1.0,0,0]} };
// roteiro de gestos: [fração da fala, gesto, giro do corpo, [cabeça x,y], humor, sorriso]
const ATO={
 CHATGPT:[[0,'abre',0,[-.05,0],.8,1],[.2,'dedo',.15,[0,.1],.8,1],[.42,'abre',-.15,[0,-.1],1,1],[.55,'prancheta',0,[.22,0],.4,.7],[.72,'dedo',.1,[0,0],.6,1],[.9,'prancheta',0,[.15,0],.5,1]],
 GEMINI:[[0,'busca',0,[.1,0],.6,.6],[.22,'dedo',.2,[0,.15],.9,.8],[.48,'abre',-.1,[0,-.1],.6,.7],[.62,'queixo',0,[-.1,.3],.2,-.2],[.78,'carinho',2.2,[0,0],1,1]],
 GROK:[[0,'cruza',0,[-.08,.15],-.6,.1],[.3,'abre',-.25,[-.1,-.1],-.2,.5],[.55,'aponta',2.3,[0,0],-.8,.6],[.8,'cruza',2.15,[-.12,0],-.5,.8]],
 DEEPSEEK:[[0,'queixo',0,[-.12,.35],-.3,-.6],[.16,'dedo',.25,[.05,0],-.2,-.4],[.36,'queixo',-.3,[.15,-.3],-.7,-.6],[.5,'dedo',-.1,[0,.1],-.4,-.4],[.64,'cabeca',.1,[.15,0],1,-.8],[.8,'abre',0,[-.05,0],1.3,-.7]],
 CLAUDE:[[0,'coracao',0,[.03,-.1],.6,.3],[.22,'coracao',2.15,[.05,0],.6,.4],[.5,'abre',2.2,[.08,0],.9,.3],[.74,'coracao',2.2,[.2,0],1.1,.1]],
 HOST:[[0,'micro',0,[0,0],.2,.4],[.3,'microAbre',.1,[0,.1],.6,.4],[.6,'micro',-.1,[0,-.1],.4,.5],[.8,'microAbre',0,[0,0],.7,.8]] };
const mistura=(a,b,k)=>{const o={...a};for(const j in b)if(j!=='y')o[j]=[0,1,2].map(i=>mix((a[j]||[0,0,0])[i],b[j][i],k));return o;};
function atuar(a,c,t,extra={}){ const s=a.nome.length, rot=ATO[a.nome], d=c.fim-c.fala, amp=boca(c,t), amM=(boca(c,t-.05)+boca(c,t)+boca(c,t+.05)+boca(c,t-.1))/4;
  let p=REPOUSO(t,s), giro=0,cx=0,cy=0,hum=0,sor=0; rot.forEach(([f,g,gi,[hx,hy],hu,so],i)=>{const t0=c.fala+f*d-.12,k=faixa(t,t0,t0+.38); const kk=k+Math.sin(k*Math.PI)*.08; if(k>0){p=mistura(p,GESTO[g],kk);giro=mix(giro,gi,k);cx=mix(cx,hx,k);cy=mix(cy,hy,k);hum=mix(hum,hu,k);sor=mix(sor,so,k);}});
  p.head=[cx-amM*.14+Math.sin(t*2.1+s)*.03,cy+Math.sin(t*1.3+s)*.06,Math.sin(t*1.7+s*2)*.045]; p.hip=[.02+amM*.05,Math.sin(t*1.1+s)*.05,Math.sin(t*.9+s)*.02]; p.bd=[p.bd[0]-amM*.28+Math.sin(t*3.1)*.03,p.bd[1],p.bd[2]]; p.be=[p.be[0]-amM*.2,p.be[1],p.be[2]];
  const pis=((t*1+s*.37)%2.9), pisca=pis<.16?Math.sin(pis/.16*Math.PI):0;
  if(extra.susto){ p=mistura(p,{be:[-2.7,0,.5],bd:[-2.7,0,-.5],ce:[-.3,0,0],cd:[-.3,0,0]},extra.susto); hum=mix(hum,1.6,extra.susto); }
  a.pose(p); a.rosto({boca:Math.max(amp,(extra.susto||0)*.8),pisca:extra.susto?0:Math.max(pisca,a.nome==='DEEPSEEK'?.28:0,a.nome==='GROK'?.3:0),olhar:extra.olhar||[Math.sin(Math.floor(t*.9+s)*2.4)*.3,0],sobr:hum,sorriso:sor}); return giro; }
const camAtual=new THREE.Vector3();const P=[];const L=[]; // partículas do quadro
function explosao(c,t,seed){ const dt=t-c.bum; if(dt<0) return; const o=bumDe(c); if(c.quem==='HOST')return;
  const dir=i=>{const u=hash(i,seed,1)*2-1,f=hash(i,seed,2)*6.283,r=Math.sqrt(1-u*u);return V(r*Math.cos(f),u*.8+.25,r*Math.sin(f));};
  for(let i=0;i<34;i++){const a=hash(i,seed,3)*.13,k=(dt-a)/(.42+hash(i,seed,4)*.3);if(k<0||k>=1)continue;const q=o.clone().addScaledVector(dir(i),(.4+hash(i,seed,5)*2.3)*(.35+.65*Math.sqrt(k)));const h=(1-k);P.push([q,1+hash(i,seed,6)*1.5,k*16|0,[.35+h*(1.5+hash(i,seed,18)),.16+h*h*(.75+hash(i,seed,19)*.6),.06+h*h*.28],1]);}
  for(let i=0;i<46;i++){const a=.05+hash(i,seed,7)*.25,vida=1.3+hash(i,seed,8)*1.4,k=(dt-a)/vida;if(k<0||k>=1)continue;const v=dir(i+99);const q=o.clone().addScaledVector(v,3.6*(1-Math.exp(-dt*2.2))*(.3+hash(i,seed,9)));q.y+=dt*(.5+hash(i,seed,10));const g=.35+hash(i,seed,11)*.45;P.push([q,1+hash(i,seed,12)*1.3+k,16+Math.min(11,k*12|0),[g,g*.95,g*.9],.6*(1-k*k)]);}
  for(let i=0;i<50;i++){const vida=.5+hash(i,seed,13)*.8;if(dt>vida)continue;const v=dir(i+300).multiplyScalar(6+hash(i,seed,14)*7);P.push([V(o.x+v.x*dt,o.y+v.y*dt+2*dt-7*dt*dt,o.z+v.z*dt),.07,32,[7,3.2,.8],1]);}
  for(let i=0;i<80;i++){const v=dir(i+500).multiplyScalar(3.5+hash(i,seed,15)*6.5);v.y=Math.abs(v.y)*1.1+3;let y=o.y+v.y*dt-10*dt*dt,x=o.x+v.x*dt,z=o.z+v.z*dt;const s=.16+hash(i,seed,16)*.34;let rt=dt; const pis=chao+s/2; if(y<pis&&dt>.25&&Math.hypot(x-o.x,z-o.z)>2.6){rt=(v.y+Math.sqrt(v.y*v.y+40*(o.y-pis)))/20;y=pis;x=o.x+v.x*rt;z=o.z+v.z*rt;} if(V(x,y,z).distanceTo(camAtual)<1.6)continue; L.push([V(x,y,z),s,[rt*7*hash(i,2),rt*9*hash(i,3),rt*5],hash(i,seed,17)<.4?2:hash(i,seed,17)<.7?1-1:3]);} }
const ruido=(t,s)=>Math.sin(t*1.3+s)*.5+Math.sin(t*2.9+s*3)*.3+Math.sin(t*5.3+s*5)*.12;
window.quadro=n=>{ const t=n/FPS; U.uT.value=t; let c=TL.cenas.find(c=>t>=c.t0&&t<c.t1)||TL.cenas.at(-1); P.length=L.length=0;
  const idx=c.quem==='HOST'||c.quem==='FIM'?-1:IAS.indexOf(c.quem);
  nivelMundo(c.id==='h2'||c.id==='fim'?0:idx<0?0:idx+(t>=c.bum+.03?1:0));
  for(const a in atores){atores[a].root.visible=false;atores[a].corpo.rotation.set(0,0,0);} creep.root.visible=false;creep.root.scale.setScalar(.94);creep.head.rotation.set(0,0,0);mats.creep.uniforms.uBranco.value=0; const pes=[]; U.uClarao.value.w=0;
  const poe=(a,x,z,g,y=chao)=>{a.root.visible=true;a.root.position.set(x,y,z);a.root.rotation.set(0,g,0);if(y<chao+.3)pes.push([x,chao,z,.42]);};
  const pavio=(tp,tb)=>{ if(t>tp&&t<tb){const k=(t-tp)/(tb-tp);mats.creep.uniforms.uBranco.value=(Math.sin((t-tp)*(16+k*14))>0?.55:0);creep.root.scale.set(.94*(1+k*k*.3),.94*(1+k*k*.12),.94*(1+k*k*.3));} };
  let cam,olho,fov=40,foco,ab=.45,flash=0,preto=0,trem=0,centro;
  if(idx>=0){ const a=atores[c.quem],[x,z]=LUGAR[c.quem],esp=idx%2||c.quem==='CLAUDE'?-1:1; centro=V(x,chao,z); const tC=c.fala+(c.fim-c.fala)*({GEMINI:.76,GROK:.53,DEEPSEEK:.62,CLAUDE:.2,CHATGPT:.68}[c.quem]), tB=c.fala+(c.fim-c.fala)*(c.quem==='CLAUDE'?.12:.34), lado=['GEMINI','GROK','CLAUDE'].includes(c.quem);
    const vir=c.pavio+.35, susto=lado?0:faixa(t,c.pavio+.3,c.pavio+.55);
    let g=atuar(a,c,t,{susto:t<c.bum?susto:1}); if(!lado) g=mix(g,Math.PI*.8,faixa(t,c.pavio+.25,c.pavio+.5));
    if(t<c.bum) poe(a,x,z,g*(lado?esp:1)); else { const d=t-c.bum; a.root.visible=true; const vy=8.2+idx*.5; a.root.position.set(x+esp*d*1.4,chao+vy*d-5.4*d*d,z+d*3.0); a.root.rotation.set(0,g*(lado?esp:1),0); a.corpo.position.y=0; a.corpo.rotation.set(d*8.5,d*2,d*3.5*esp); if(a.root.position.y<chao-1.5)a.root.visible=false; }
    // creeper chega andando
    const cheg=lado?tC-.1:c.pavio-.1, k=clamp((t-c.t0)/(cheg-c.t0)); const cz=z-mix(8.6,1.45,k), cx=x+Math.sin(k*5)*.55*(1-k); if(t<c.bum){ creep.root.visible=true;creep.root.position.set(cx,chao,cz);creep.root.rotation.set(0,Math.cos(k*5)*.25*(1-k),0);creep.andar(t*8,k<1?.6:0);creep.head.rotation.set(-.08,Math.sin(t*1.4)*.15,c.quem==='CLAUDE'&&k>=1?Math.sin(t*2)*.12+.16:c.quem==='GEMINI'?.12:0);pes.push([cx,chao,cz,.42]);pavio(c.pavio,c.bum);
      if(c.quem==='GEMINI'&&k>=1&&t<c.pavio)for(let i=0;i<5;i++){const q=((t*.8+i*.2)%1);P.push([V(cx+(hash(i,1)-.5)*.9,chao+1.7+q*.8,cz+(hash(i,2)-.5)*.6),.22,28,[1.2,1.2,1.2],1]);} }
    const T=t<c.bum?t:c.bum; 
    if(t<tB){const q=(T-c.t0)/(tB-c.t0);cam=V(x+esp*mix(1.0,.55,q),chao+mix(1.75,1.68,q),z+mix(4.7,3.7,ease(q)));olho=V(x-esp*.12,chao+1.32,z);fov=40;ab=.5;}
    else if(t<tC){const q=(T-tB)/(tC-tB);cam=V(x-esp*mix(.95,.7,q),chao+1.62,z+mix(2.55,2.2,q));olho=V(x+esp*.05,chao+1.5,z);fov=37;ab=.62;}
    else {const q=(T-tC)/(c.bum-tC); if(lado){cam=V(x+esp*mix(6.6,5.7,q),chao+mix(1.5,1.35,q),z+mix(1.3,.3,q));olho=V(x,chao+1.12,z-.72);fov=38;ab=.4;} else {cam=V(x+esp*mix(1.9,1.5,q),chao+mix(1.15,1.05,q),z+mix(4.6,3.9,q));olho=V(x,chao+1.2,z-.7);fov=42;ab=.28;}
      if(t>=c.bum){const d=t-c.bum;const e=1-Math.exp(-d*2.2);const dir=cam.clone().sub(olho).setY(0).normalize();cam.addScaledVector(dir,e*3.6);cam.y+=e*1.3;olho.y+=.3*e;ab=.2;} }
    foco=cam.distanceTo(V(x,chao+1.5,z)); camAtual.copy(cam); if(t>=c.bum){const d=t-c.bum;explosao(c,t,idx+5);flash=Math.exp(-d*13)*.9;trem=Math.exp(-d*3.2);U.uClarao.value.set(bumDe(c).x,chao+1.2,bumDe(c).z,Math.exp(-d*5)*26);} else trem=.0; }
  else if(c.id==='h1'){ const [x,z]=LUGAR.HOST,h=atores.HOST; centro=V(x,chao,z); const tL=c.w.findIndex(q=>/Perguntei/.test(q.s)),t1=c.w[tL].a-.12, t0b=c.w[7].a; 
    if(t<t1){ const g=atuar(h,c,t,{}); poe(h,x,z,g); const k=clamp((t-c.t0)/(t1-c.t0)); const cx=x+mix(1.75,1.25,k),cz=z-mix(5.2,1.7,k); creep.root.visible=true;creep.root.position.set(cx,chao,cz);creep.root.rotation.y=-.2;creep.andar(t*8,.6);pes.push([cx,chao,cz,.42]);
      if(t<t0b){const q=(t-c.t0)/(t0b-c.t0);cam=V(x,chao+1.72,z+mix(4.3,3.8,ease(q)));olho=V(x+.42,chao+1.4,z);fov=44;ab=.22;}else{const q=(t-t0b)/(t1-t0b);cam=V(x+1.7-q*.15,chao+1.0,z+4.4-q*.35);olho=V(x+.68,chao+1.2,z);fov=45;ab=.2;} foco=cam.distanceTo(V(x,chao+1.5,z)); }
    else { const q=(t-t1)/(c.t1-t1); IAS.forEach((n,i)=>{const a=atores[n],px=x+(i-2)*1.06,pz=z-Math.abs(i-2)*-.28-1; poe(a,px,pz,-(i-2)*.13); const p=REPOUSO(t,i*2),k=faixa(t,t1+.25+i*.22,t1+.6+i*.22)*(1-faixa(t,t1+1.6+i*.22,t1+2+i*.22)); const G={CHATGPT:{bd:[-2.7,0,-.3+Math.sin(t*11)*.3],cd:[-.3,0,0]},GEMINI:GESTO.abre,GROK:GESTO.cruza,DEEPSEEK:GESTO.queixo,CLAUDE:GESTO.coracao}[n]; const pp=mistura(p,G,n==='GROK'||n==='DEEPSEEK'?1:k); pp.head=[Math.sin(t*1.6+i)*.05,Math.sin(t*.9+i*2)*.15,Math.sin(t+i)*.04]; pp.y=n==='CHATGPT'?Math.abs(Math.sin(t*7))*.16*k:0; a.pose(pp); const pi=(t+i*.7)%2.6; a.rosto({boca:n==='CHATGPT'?k*.5:0,pisca:pi<.16?Math.sin(pi/.16*Math.PI):n==='GROK'||n==='DEEPSEEK'?.28:0,sobr:n==='GROK'?-.6:n==='DEEPSEEK'?-.4:.5,sorriso:n==='GROK'?.3:n==='DEEPSEEK'?-.6:1}); });
      const an=mix(-.42,.30,ease(q)); cam=V(x+Math.sin(an)*mix(12.2,10.6,q),chao+mix(2.7,1.7,ease(q)),z-1+Math.cos(an)*mix(12.2,10.6,q));olho=V(x,chao+1.25,z-.8);fov=46;foco=cam.distanceTo(V(x,chao+1.3,z-.6));ab=.14; } }
  else { const [x,z]=LUGAR.HOST,h=atores.HOST; centro=V(x,chao,z); const cc=c.id==='fim'?TL.cenas.at(-2):c; const g=atuar(h,cc,t,{susto:faixa(t,cc.pavio+.35,cc.pavio+.55),olhar:t>cc.pavio?[.9,0]:null}); poe(h,x,z,g);
    IAS.forEach((n,i)=>{const px=x+(i-2)*.56,pz=z-.9; const a=atores[n]; a.root.visible=true; a.root.position.set(px,chao+1.42-(i-2)**2*.1+Math.sin(t*2+i)*.05,pz); a.root.scale.setScalar(.62); a.root.rotation.set(0,Math.sin(t*1.2+i*1.1)*.4,0); const p=REPOUSO(t,i); a.pose(p); a.rosto({boca:.12,pisca:n==='GROK'?.35:.75,sobr:1.1,sorriso:-.9}); a.J.hip.children.forEach(q=>q.visible=q===a.J.head); a.J.pe.visible=a.J.pd.visible=false; });
    const tq=cc.w.findIndex(q=>/Comenta/.test(q.s)),t2=cc.w[tq].a-.1; const k=clamp((t-t2)/(cc.pavio-t2)); 
    if(t<t2){const q=(t-cc.t0)/(t2-cc.t0);cam=V(x+mix(1.6,.6,ease(q)),chao+mix(2.3,1.8,q),z+mix(6.6,5.4,ease(q)));olho=V(x,chao+1.45,z-.8);fov=43;ab=.16;}
    else{const q=clamp((t-t2)/(cc.bum-t2));cam=V(x-.5,chao+1.66,z+mix(3.5,2.7,ease(q)));olho=V(x+.12,chao+1.4,z);fov=41;ab=.34; const cx=x+.95-.15*k,cz=z-mix(3.6,.75,k);creep.root.visible=t<cc.bum;creep.root.position.set(cx,chao,cz);creep.root.rotation.y=-.25;creep.andar(t*8,k<1?.6:0);pes.push([cx,chao,cz,.42]);pavio(cc.pavio,cc.bum);}
    foco=cam.distanceTo(V(x,chao+1.5,z)); if(t>=cc.bum-.0){flash=3;} if(c.id==='fim')preto=1; }
  if(c.id!=='h2'&&c.id!=='fim')for(const n of IAS){const a=atores[n];a.J.hip.children.forEach(q=>q.visible=true);a.J.pe.visible=a.J.pd.visible=true;a.root.scale.setScalar(.94);}
  pes.length=Math.min(6,pes.length); for(let i=0;i<6;i++){const p=pes[i];U.uPes.value[i].set(...(p||[0,-99,0,.5]));}
  P.sort((a,b)=>b[0].distanceToSquared(cam)-a[0].distanceToSquared(cam)); const A=partM.geometry.attributes; P.slice(0,400).forEach(([p,s,q,co,al],i)=>{A.iPos.setXYZW(i,p.x,p.y,p.z,s);A.iCor.setXYZW(i,...co,al);A.iQ.setX(i,q);}); A.iPos.needsUpdate=A.iCor.needsUpdate=A.iQ.needsUpdate=true; partM.geometry.instanceCount=Math.min(400,P.length); partM.visible=P.length>0;
  const mm=new THREE.Matrix4(),qq=new THREE.Quaternion(); L.forEach(([p,s,r,l],i)=>{debM.setMatrixAt(i,mm.compose(p,qq.setFromEuler(new THREE.Euler(...r)),V(s,s,s)));debM.geometry.attributes.iL.setX(i,l);}); debM.count=L.length;debM.visible=L.length>0;debM.instanceMatrix.needsUpdate=debM.geometry.attributes.iL.needsUpdate=true;
  cena.nuvem.position.x=t*.6; const mao=.018; cam.x+=ruido(t*.8,1)*mao+trem*Math.sin(t*61)*.16;cam.y+=ruido(t*.8,4)*mao+trem*Math.sin(t*73+1)*.16;
  M.cam.fov=fov;M.cam.position.copy(cam);M.cam.lookAt(olho);M.cam.rotateZ(trem*Math.sin(t*47)*.025);M.cam.updateProjectionMatrix();M.cam.updateMatrixWorld();
  if(!preto){ M.quadro(cena,{sombraEm:centro,foco,abertura:ab,flash,preto,n}); ctx.drawImage(M.r.domElement,0,0); } else {ctx.fillStyle='#000';ctx.fillRect(0,0,W,Hh);}
  interfaceTela(c,t,idx); };
function caixaTxt(x,y,w,h){ctx.fillStyle='rgba(0,0,0,.5)';ctx.fillRect(x,y,w,h);}
function interfaceTela(c,t,idx){
  if(c.id==='fim'){ const d=t-c.t0,k=faixa(d,.35,.7);ctx.globalAlpha=k; texto('Qual IA é você?',W/2,720,11,'#ffffff',{centro:1}); texto('comenta a próxima pergunta',W/2,860,6,'#ffd23e',{centro:1}); ctx.globalAlpha=faixa(d,.8,1.1)*.7; texto('Paródia. As falas são inventadas: nenhuma IA foi consultada.',W/2,1420,3,'#c8c8c8',{centro:1,sombra:0}); texto('Não é um produto oficial de Minecraft. Sem ligação com a Mojang,',W/2,1465,3,'#c8c8c8',{centro:1,sombra:0}); texto('a Microsoft ou as empresas de IA citadas.',W/2,1505,3,'#c8c8c8',{centro:1,sombra:0}); ctx.globalAlpha=1; return; }
  if(c.id==='h1'){ const k=faixa(t,.1,.35); ctx.globalAlpha=k; caixaTxt(90,215,W-180,190); texto('Um creeper atrás de você.',W/2,250,6,'#ffffff',{centro:1}); texto('O que a IA faz?',W/2,325,7,'#7dff6a',{centro:1}); ctx.globalAlpha=1; texto('paródia: falas inventadas',W/2,425,3,'#e8e8e8',{centro:1}); }
  // nomes em cima da cabeça
  const etiqueta=(a,nome,cor,e)=>{const p=new THREE.Vector3();a.J.head.getWorldPosition(p);p.y+=.78;p.project(M.cam);if(p.z>1)return;const x=(p.x*.5+.5)*W,y=(.5-p.y*.5)*Hh,w=larg(nome,e);caixaTxt(x-w/2-e*2,y-e*2,w+e*4,e*12);texto(nome,x,y+e*.4,e,cor,{centro:1,sombra:0});};
  if(c.id==='h1'&&atores.CHATGPT.root.visible)IAS.forEach(n=>etiqueta(atores[n],NOME[n],ELENCO[n].cor,3));
  if(idx>=0){ const n=c.quem,d=t-c.t0,k=faixa(d,.08,.3); const cor=ELENCO[n].cor; ctx.globalAlpha=k; texto(NOME[n],W/2,235-(1-k)*30,14,cor,{centro:1,contorno:6}); texto(TAG[n],W/2,365,5,'#ffffff',{centro:1,contorno:4}); ctx.globalAlpha=1;
    if(t>c.bum+.45){ const s='» '.replace('» ','')+MORTE[n]; const e=Math.min(6,940/larg(s,1)), w=larg(s,e); caixaTxt(W/2-w/2-24,1385,w+48,e*8+36); texto(s,W/2,1403,e,'#ffffff',{centro:1}); } }
  // legenda: grupos de palavras
  if(c.w&&t<(c.bum?c.bum+.1:c.t1)){ const gr=[];let g=[];c.w.forEach((w,i)=>{const l=larg([...g,w].map(q=>q.s).join(' '),9);if(g.length&&(l>880||g.length>=4)){gr.push(g);g=[];}g.push(w);if(/[.!?:]$/.test(w.s)){gr.push(g);g=[];}});if(g.length)gr.push(g);
    const i=gr.findIndex((q,i)=>t>=q[0].a-.05&&t<(gr[i+1]?Math.min(gr[i+1][0].a-.05,q.at(-1).b+.6):q.at(-1).b+.35)); if(i>=0){const q=gr[i],k=faixa(t,q[0].a-.05,q[0].a+.07),e=q.map(w=>w.s).join(' ').length<13?11:9;const tot=larg(q.map(w=>w.s).join(' '),e);let x=W/2-tot/2;const y=1235+(1-k)*14;for(const w of q){const at=t>=w.a-.03&&t<w.b+.05;texto(w.s,x,y,e,at?(ELENCO[c.quem].cor==='#ffffff'?'#ffd23e':ELENCO[c.quem].cor):'#ffffff',{contorno:5});x+=larg(w.s+' ',e)+e;}} }
}
window.foto=q=>cv.toDataURL('image/jpeg',q||.94).split(',')[1];
