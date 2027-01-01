// Cenas novas (quadros parados): só jogadores, narrador só em voz, sem texto; painel de logos marca quem fala.
import * as THREE from 'three';
import { gerar, malha, chao } from './mundo.js';
import { creeper } from './atores.js';
import { jogador, item, escudo, bandeira } from './jogador.js';
import { img, texturas, ambiente, explosao, soltar } from './base.js';
import { Motor, U, materiais } from './motor.js';
const W=1080,H=1920,V=(x,y,z)=>new THREE.Vector3(x,y,z),IAS=['chatgpt','deepseek','claude','gemini','grok'];
let M,mats,cena,pj={},creeps=[],partM,debM,mundo={},cv,ctx,logos={},it={},D;
const dados=async(u,w,h)=>{const i=await img(u),c=document.createElement('canvas');c.width=w||i.width;c.height=h||i.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(i,0,0);return g.getImageData(0,0,c.width,c.height).data;};
// x,z relativos ao lugar; olha: ponto [x,y,z] para onde a cabeça aponta; g: giro do corpo
const CENAS={
 1:{ fala:'chatgpt', lugar:[0.5,10.5], t:1.35, cam:[.5,1.55,6.9], olho:[-.16,1.12,0], fov:46, foco:'chatgpt', // correndo juntos
  gente:{ chatgpt:[.1,1.0,.12,{passo:1.25,ritmo:1,segura:[1,0]},[1.4,1.6,5]], claude:[1.0,-.5,-.05,{passo:-1.1,ritmo:1,segura:[1,0]},[.1,1.6,2]], grok:[-.78,-.6,.1,{passo:.4,ritmo:1,segura:[1,1]},[.2,1.6,6]], gemini:[.35,-2.3,.2,{passo:2,ritmo:1,pulo:.8},[-.6,2.0,5]], deepseek:[-.55,-3.1,.05,{passo:-.7,ritmo:1,pulo:.1},[0,1.7,5]] }, creeper:[[1.35,-4.4,-.15]] },
 2:{ fala:'gemini', lugar:[30.5,14.5], t:2.1, cam:[-5.6,1.25,1.5], olho:[.0,1.0,-.2], fov:46, foco:'gemini',   // agachado, dá flor ao creeper
  gente:{ gemini:[0,.72,3.5,{agacha:1,braco:[-1.3,.1,0]},[-1.1,1.45,-.7]] }, creeper:[[0,-.82,-.2,-.18]], coracao:1 },
 3:{ fala:'deepseek', lugar:[16.5,-13.5], t:.9, cam:[-.35,.75,6.3], olho:[.02,1.95,-.1], fov:48, foco:'deepseek',   // crava a bandeira
  gente:{ deepseek:[.05,0,-.1,{braco:[-1.05,-.4,0]},[-.6,1.9,4]], chatgpt:[1.1,-1.9,-.5,{segura:[1,0]},[.3,3.0,.2]] }, bandeira:[-.5,.42,.0] },
 4:{ fala:'claude', lugar:[-29.5,12.5], t:3.2, cam:[.35,1.6,4.0], olho:[-.12,1.22,0], fov:42, foco:'claude',   // comendo pão, nem viu o creeper
  gente:{ claude:[0,0,.1,{braco:[-1.4,-.3,0]},[.75,1.55,4]], chatgpt:[-.72,-3.2,.5,{passo:.6,ritmo:.3,segura:[1,0]},[.9,1.6,-2]] }, creeper:[[.78,-1.7,-.3]] },
 5:{ fala:'grok', lugar:[0.5,10.5], t:4.4, cam:[-.35,2.0,6.6], olho:[-.05,1.08,-.3], fov:46, foco:'grok',   // entra na frente do grupo
  gente:{ grok:[-.25,.2,.62,{escudo:1,braco:[-2.5,.2,-.3],passo:1.1,ritmo:.6},[1.0,1.3,2.0]], claude:[-.85,-1.9,.4,{passo:-1,ritmo:.5,segura:[1,0]},[.9,1.2,2]], gemini:[.55,-1.6,.2,{agacha:1},[.9,1.2,2]], chatgpt:[1.35,-2.1,-.1,{segura:[1,0],passo:.7,ritmo:.4},[.9,1.2,2]], deepseek:[-.05,-3.1,.1,{passo:1,ritmo:.4},[.9,1.4,2]] }, creeper:[[.66,1.35,3.8,-.1,.42]] },
 6:{ fala:'grok', lugar:[-13.5,-15.5], t:5, cam:[-.9,1.0,6.1], olho:[-.05,1.3,-.7], fov:44, foco:'grok',   // segura a explosão
  gente:{ grok:[-.15,.3,Math.PI*.86,{escudo:1,segura:[1,0],passo:1.2,ritmo:.7},[.2,1.4,-3]], claude:[.5,1.2,2.75,{agacha:1,segura:[1,0]},[-1.5,1.4,1.2]] }, bum:[.35,.5,-2.5,.2] },
 7:{ fala:'claude', lugar:[45.5,-11.5], t:6, cam:[-.05,1.55,5.7], olho:[-.1,1.2,0], fov:45, foco:'claude',   // depois: papo do grupo
  gente:{ claude:[.72,.35,-.55,{golpe:.3},[-.6,1.6,2.0]], grok:[-.6,.1,.6,{segura:[1,1]},[.7,1.6,1.6]], gemini:[.5,-2.3,-.2,{pulo:.9,passo:.5,ritmo:.4},[-.4,1.7,1.5]], chatgpt:[.12,-1.3,.1,{segura:[1,0]},[.6,1.6,.5]], deepseek:[-.75,-2.2,.25,{},[.4,1.6,1]] } },
 8:{ ficha:1, lugar:[0.5,10.5], t:7, cam:[0,1.35,12.2], olho:[0,1.0,0], fov:36, foco:'claude',
  gente:{ chatgpt:[-1.55,.3,.3,{segura:[1,0]}], grok:[0,.9,.12,{segura:[1,1]}], claude:[.8,.6,-.15,{segura:[1,0]}], deepseek:[-.8,.6,.15,{}], gemini:[1.55,.3,-.3,{}] } },
};
window.preparar=async d=>{ D=d; mats=materiais(); M=new Motor(W,H); cena=new THREE.Scene(); cena.semSombra=new THREE.Group(); cena.add(cena.semSombra); await texturas(D,mats); gerar(); [partM,debM]=ambiente(cena,mats);
  for(const n of IAS) cena.add((pj[n]=jogador(await dados(D.skins[n],64,64),mats.ator)).root);
  const I=async(n,o)=>item(await dados(D.tex['items/'+n],16,16),mats.ator,o), esp=await I('diamond_sword',{diagonal:true,escala:1.15}); esp.rotation.set(1.25,Math.PI/2*0,0); esp.children[0].rotation.set(0,0,Math.PI/4); const eg=new THREE.Group(); eg.add(esp); esp.rotation.order='YXZ'; esp.rotation.set(1.15,0,0); pj.grok.md.add(eg); eg.children[0].children[0].rotation.set(0,Math.PI/2,0); eg.children[0].children[0].rotation.order='XYZ'; it.espada=eg;
  { const m=esp.children[0]; const a=new THREE.Group(); esp.remove(m); m.rotation.set(0,0,Math.PI/4); a.add(m); a.rotation.y=Math.PI/2; esp.add(a); }
  const sh=escudo(await dados(D.tex['entity/shield_base_nopattern'],64,64),64,mats.ator); it.escudo=sh; pj.grok.me.add(sh);
  const poe=(n,mao,i,p,r)=>{i.position.set(...p.map(v=>v/16));i.rotation.set(...r);pj[n][mao].add(i);return i;};
  it.pao=poe('claude','md',await I('bread',{escala:.45}),[0,-.5,2.2],[1.45,0,0]); it.livro=poe('chatgpt','md',await I('written_book',{escala:.5}),[0,-.5,2.5],[1.3,0,0]); it.flor=poe('gemini','md',item(await dados(D.tex['blocks/poppy'],16,16),mats.ator,{escala:.85}),[0,-1,1],[1.25,0,0]);
  const c=await dados(D.tex['entity/creeper/creeper'],64,32); mats.creep=mats.ator.clone(); mats.creep.uniforms={...U,uBranco:{value:0}}; creeps=[creeper(mats.creep,c)]; cena.add(creeps[0].root); it.band=bandeira(mats.ator); cena.add(it.band);
  for(const n of IAS) logos[n]=await img(D.logos[n]); cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.appendChild(cv);ctx=cv.getContext('2d',{willReadFrequently:true}); return 1; };
function painel(quem){ // só as logos; círculo vermelho à mão em quem fala
  const w=168,x=0,h=164,y0=560; ctx.save(); ctx.shadowColor='rgba(0,0,0,.35)';ctx.shadowBlur=22;ctx.fillStyle='#fff';ctx.beginPath();ctx.roundRect(x-30,y0,w+30,h*5+24,26);ctx.fill();ctx.restore();
  IAS.forEach((n,i)=>{const cy=y0+12+h*(i+.5),cx=x+w/2,s=n===quem?112:88; ctx.globalAlpha=n===quem?1:.5; ctx.drawImage(logos[n],cx-s/2,cy-s/2,s,s); ctx.globalAlpha=1; if(n===quem){ctx.strokeStyle='#e81c1c';ctx.lineWidth=9;ctx.lineCap='round';ctx.beginPath();for(let k=0;k<=64;k++){const a=-2+k/64*6.65,r=1+k*.0011;ctx.lineTo(cx+Math.cos(a)*77*r,cy+Math.sin(a)*75*r);}ctx.stroke();} }); }
window.quadro=n=>{ const c=CENAS[n],[lx,lz]=c.lugar,t=c.t; U.uT.value=t; const pes=[],Q=[],L=[]; const bum=c.bum&&V(lx+c.bum[0],chao+c.bum[1],lz+c.bum[2]);
  const k=bum?n:0; if(!mundo[k]){const m=malha(bum?[[bum.x,bum.y-.4,bum.z,2.7]]:[]);mundo[k]=[new THREE.Mesh(m.solido,mats.solido),new THREE.Mesh(m.corte,mats.corte),new THREE.Mesh(m.agua,mats.agua)];mundo[k].forEach((q,i)=>{q.frustumCulled=false;q.renderOrder=i;(i===2?cena.semSombra:cena).add(q);});} for(const i in mundo)mundo[i].forEach(q=>q.visible=+i===k);
  const cam=V(lx+c.cam[0],chao+c.cam[1],lz+c.cam[2]),olho=V(lx+c.olho[0],chao+c.olho[1],lz+c.olho[2]);
  for(const m of IAS){ const p=pj[m],g=c.gente[m]; p.root.visible=!!g; if(!g) continue; const [x,z,giro,o,alvo]=g,y=o.pulo||0; p.root.position.set(lx+x,chao+y,lz+z); p.root.rotation.set(0,giro,0); let ol=[0,0]; if(alvo){const dx=alvo[0]-x,dy=alvo[1]-1.6-y,dz=alvo[2]-z;let yw=Math.atan2(dx,dz)-giro;yw=Math.atan2(Math.sin(yw),Math.cos(yw));ol=[yw,-Math.atan2(dy,Math.hypot(dx,dz))];} p.pose({...o,olhar:ol,t}); if(o.pulo)pes.push([lx+x,chao,lz+z,.5]);else pes.push([lx+x,chao,lz+z,.4]); }
  it.flor.visible=n===2; it.livro.visible=n!==2; it.pao.visible=true; it.espada.visible=it.escudo.visible=true;
  if(c.gente.grok?.[3].escudo){it.escudo.position.set(1/16,1/16,3/16);it.escudo.rotation.set(.95,.5,0,'YXZ');}else{it.escudo.position.set(3/16,1/16,0);it.escudo.rotation.set(.3,n===8?1.25:1.1,0,'YXZ');}
  const cr=creeps[0]; cr.root.visible=!!c.creeper; mats.creep.uniforms.uBranco.value=0; if(c.creeper){const [x,z,g,hx=0,b=0]=c.creeper[0];cr.root.position.set(lx+x,chao,lz+z);cr.root.rotation.set(0,g,0);cr.head.rotation.set(hx,0,0);cr.andar(1,.45);mats.creep.uniforms.uBranco.value=b;cr.root.scale.set(.94+b*.2,.94+b*.08,.94+b*.2);pes.push([lx+x,chao,lz+z,.45]);
    if(c.coracao)for(const [a,b2,d] of [[-.3,2.0,.1],[.25,2.25,-.1],[-.05,2.55,.05],[.35,1.8,.2]])Q.push([V(lx+x+a,chao+b2,lz+z+d),.24,28,[1.3,1.3,1.3],1]);}
  it.band.visible=!!c.bandeira; if(c.bandeira){it.band.position.set(lx+c.bandeira[0],chao,lz+c.bandeira[1]);it.band.rotation.y=-.25;it.band.vento(t);pes.push([lx+c.bandeira[0],chao,lz+c.bandeira[1],.15]);}
  U.uClarao.value.w=0; if(bum){explosao(bum,c.bum[3],9,Q,L,cam);U.uClarao.value.set(bum.x,bum.y+.6,bum.z,9);}
  for(let i=0;i<6;i++)U.uPes.value[i].set(...(pes[i]||[0,-99,0,.5])); soltar(Q,L,cam,partM,debM);
  M.cam.fov=c.fov;M.cam.position.copy(cam);M.cam.lookAt(olho);M.cam.updateProjectionMatrix();M.cam.updateMatrixWorld(); const f=c.gente[c.foco];
  M.quadro(cena,{sombraEm:V(lx,chao,lz),foco:cam.distanceTo(V(lx+f[0],chao+1.4,lz+f[1])),abertura:n===8?.02:n===6||n===5||n===1||n===7?.16:.3,flash:bum?.03:0,n}); ctx.drawImage(M.r.domElement,0,0); if(!c.ficha)painel(c.fala); };
window.foto=()=>cv.toDataURL('image/png').split(',')[1];
