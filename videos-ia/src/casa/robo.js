// O robô do DeepSeek em cena: poses, piloto, voo e o aperto das duas Terras com física de verdade.
import {THREE,V,cl,mix,ez,fx,mt,pj,PR,D,img,px,L,logos} from './porta.js';
import {imagem} from './luz.js';
import {modelo,anima,azul,braco} from './mecha.js';
import {RAIO} from './planeta.js';
import {quebra} from './quebra.js';
const P=1/16,Q=()=>new THREE.Quaternion(),ARMAS=['hummer','gun','drill','vmissile','pilebunker','granadecanon'],FOGO=['fire_rsb','fire_lsb','fire_bpcl','fire_bpcr','fire_bpl','fire_bpr','fire_rl','fire_ll'];
export let mec,an; export const GARRA={};
export async function monta(){ const geo=JSON.parse(D.ent.mecGeo);an=JSON.parse(D.ent.mecAn).animations; const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d',{willReadFrequently:true}),tex=c_=>{const t=new THREE.CanvasTexture(c_);t.flipY=false;t.magFilter=THREE.NearestFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.anisotropy=4;return t;};
  g.drawImage(await img(D.ent.mecTx),0,0);const d=g.getImageData(0,0,512,512),o=d.data,cg=document.createElement('canvas');cg.width=cg.height=512;const gg=cg.getContext('2d');gg.drawImage(await img(D.ent.mecGl),0,0);const e=gg.getImageData(0,0,512,512),l=e.data;
  // os olhos amarelos viram dois faróis azul-claros, acesos
  for(let i=0;i<o.length;i+=4){const y=Math.floor(i/2048),x=i/4%512; if(o[i]>130&&o[i+1]>110&&o[i+2]<90&&!(x>380&&y>390)){l[i]=110;l[i+1]=225;l[i+2]=255;l[i+3]=255;o[i]=90;o[i+1]=200;o[i+2]=240;}} azul(o);g.putImageData(d,0,0);gg.putImageData(e,0,0);
  const mat=mt.mecha.clone();mat.uniforms={...L,uImg:{value:tex(c)},uGl:{value:tex(cg)},uE:{value:1}}; const f0=document.createElement('canvas');f0.width=f0.height=512;const fg=f0.getContext('2d');fg.drawImage(await img(D.ent.mecTx),0,0);const fd=fg.getImageData(0,0,512,512);for(let i=0;i<fd.data.length;i+=4){const [r,q]=[fd.data[i],fd.data[i+1]];fd.data[i]=q*.55;fd.data[i+1]=q*.6+r*.3;fd.data[i+2]=r;}fg.putImageData(fd,0,0);
  const mf=mt.fogo.clone();mf.uniforms={uImg:{value:tex(f0)},uE:{value:1.6}}; mec=modelo(geo,mat);mec.mat=mat; for(const n of ARMAS)mec.ossos[n].visible=false; for(const n of FOGO)mec.ossos[n].traverse(m=>{if(m.isMesh){m.material=mf;m.layers.set(3);m.renderOrder=8;}}); mec.root.traverse(m=>{if(m.isMesh)m.frustumCulled=false;});
  // a baleia do DeepSeek no encosto do banco e nos ombros, em pixels
  const lc=document.createElement('canvas');lc.width=lc.height=40;const lx=lc.getContext('2d',{willReadFrequently:true});lx.drawImage(logos.deepseek||await img(D.logos.deepseek),1,1,38,38);const ld=lx.getImageData(0,0,40,40).data,pos=[],nor=[],cor=[],ind=[]; for(let y=0;y<40;y++)for(let x=0;x<40;x++)if(ld[(y*40+x)*4+3]>120){const o_=pos.length/3,a=(x-20)/40,b=(20-y)/40,s=1/40;pos.push(a,b,0,a,b-s,0,a+s,b-s,0,a+s,b,0);for(let k=0;k<4;k++){nor.push(0,0,1);cor.push(.93,.95,1);}ind.push(o_,o_+1,o_+2,o_,o_+2,o_+3);} const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));lg.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));lg.setAttribute('aCor',new THREE.Float32BufferAttribute(cor,3));lg.setIndex(ind); mec.logo=lg;
  PR.mec=mec.root; mec.zera();mec.root.updateMatrixWorld(true);
  for(const [k,n] of [['e','left'],['d','right']]){ const H=mec.ossos[n+'_hand'],L_=[];let fim=0; H.traverse(j=>{if(j.malha&&!escondido(j,H)){const b=new THREE.Box3().setFromBufferAttribute(j.malha.geometry.attributes.position);L_.push([j,b.getCenter(V(0,0,0)),b.getSize(V(0,0,0)).multiplyScalar(.5)]);const m=H.matrixWorld.clone().invert().multiply(j.matrixWorld);for(let i=0;i<8;i++)fim=Math.min(fim,V(i&1?b.max.x:b.min.x,i&2?b.max.y:b.min.y,i&4?b.max.z:b.min.z).applyMatrix4(m).y);}});GARRA[k]={cx:L_,comp:-fim}; }
  mec.eixo=mec.ossos.left_upper_arm.getWorldPosition(V(0,0,0)); }
const escondido=(j,ate)=>{for(let q=j;q&&q!==ate.parent;q=q.parent)if(!q.visible)return true;return false;};
const acha=n=>an[n]||an['animation.pmv01.'+n]||an['animation.protobot.'+n];
// o: p posição, q giro, s tamanho, an [[animação,tempo,peso,repete,ossos]], fogo {osso:força}, fecha 0..1 (grade da cabine)
export function robo(t,o){ const m=mec; m.zera(); m.root.scale.setScalar(o.s||1);m.root.position.copy(o.p);m.root.quaternion.copy(o.q||Q()); anima(m,acha('idle'),t,1); for(const [n,u,k=1,r=true,so] of o.an||[]){ if(k>=.999&&!so){m.zera();} else if(!so)for(const x in m.ossos){} anima(m,acha(n),u,k,r,so); }
  if(o.fecha>0)anima(m,acha('pilebunker'),.5,o.fecha,false,/^guard_[rl]$|^guard_all$/);
  for(const n of FOGO){const f=o.fogo?.[n]??o.fogo?.todos??0,j=m.ossos[n];j.visible=f>.02;const z=Math.sin(t*61+n.length*3)*.5+Math.sin(t*97+n.charCodeAt(5))*.5;j.scale.set(f**.5*(1+.08*z),f*(1+.22*z),f**.5*(1-.08*z));}
  m.mat.uniforms.uE.value=o.olho??1; m.root.visible=true; if(o.pai&&m.root.parent!==o.pai)o.pai.add(m.root); m.root.updateMatrixWorld(true); return m; }
// piloto sentado no banco (ou em pé nele: de=1)
export function piloto(o={}){ const p=pj.deepseek,seat=mec.ossos.head,s=mec.root.scale.x,w=seat.localToWorld(V(...[1/16+(o.x||0),mix(-.10,.62,o.de||0)+(o.y||0),(o.z||0)+.28])),q=seat.getWorldQuaternion(Q()).multiply(Q().setFromAxisAngle(V(0,1,0),Math.PI)); p.root.visible=true;p.root.scale.setScalar(.9375*s);p.root.position.copy(w);p.root.quaternion.copy(q); const k=1-(o.de||0),b=o.br||0; p.pd.rotation.set(-1.45*k,.16*k,0);p.pe.rotation.set(-1.45*k,-.16*k,0);p.bd.rotation.set(-1.05*k+b*.25,-.10*k,-.06,'ZYX');p.be.rotation.set(-1.05*k-b*.25,.10*k,.06,'ZYX');p.cab.rotation.set(o.op||0,o.oy||0,0,'YXZ'); }
// voando: corpo inclinado para a frente, na direção F
export function voaRobo(t,c,F,o={}){ F=F.clone().normalize();const U=V(0,1,0).addScaledVector(F,mix(.2,1.5,o.deita??1)).normalize(),X=V(0,0,0).crossVectors(U,F).normalize(),Z=V(0,0,0).crossVectors(X,U),q=Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,U,Z)).multiply(Q().setFromAxisAngle(V(0,1,0),0)).premultiply(Q().setFromAxisAngle(F,o.tomba||0)); const s=o.s||1; return robo(t,{...o,q,p:c.clone().addScaledVector(V(0,1,0).applyQuaternion(q),-4.6*s),fogo:o.fogo||{todos:1,fire_rsb:0,fire_lsb:0},fecha:o.fecha??1,an:[['frontfly',t,.8],['flylegs',t,.8]]}); }
// ---------- as duas Terras nos braços ----------
// B1 encosta a primeira, B2 a segunda, AP0..AP1 aperto, SO solta
export function aperto({cA,cB,ap0,ap1,so,s,esc,gA,gB,topo}){ const w=mec.eixo.x*s,ALC=(33+32)*P*s*.995,GA=GARRA.e.comp*s,S0=w+ALC-GA*.22,y0=-mec.eixo.y*s;
  const est=t=>{ const T=t-cA,u=t-cB,d=Math.max(0,t-so); let bx=T<0?.10-T*5.2:Math.exp(-5.2*T)*(.10*Math.cos(6.4*T)-.73*Math.sin(6.4*T)); if(u>0)bx+=-.16*Math.exp(-4.4*u)*Math.sin(8*u);
    const ap=ez((t-ap0)/(ap1-ap0)),tr=t<so?ap*(.006*Math.sin(t*41)+.004*Math.sin(t*67+1)):0; let co=u>0?.26*(1-Math.exp(-6.5*u)*(Math.cos(8*u)+.8*Math.sin(8*u))):0; co+=.40*ap+.03*Math.sin(t*2.3)*ap+tr;
    // solta: junta o resto da força (afunda mais um pouco) e estica os dois braços de uma vez
    const pre=.07*fx(t,so-.42,so-.05); co+=pre; const ab=d>0?Math.min(1,d/.26):0,c0=co; if(d>0)co=c0*(1-ab*ab*(3-2*ab)); const vai=Math.max(0,d-.20),longe=vai<=0?0:5.2*vai-1.3*vai*vai*.5+0;
    const A=S0-co+longe,B=(u<0?S0+(-u)*1.55+u*u*.35:S0-co+longe); const pen=q=>q<0?0:GA*(1.02*(1-Math.exp(-q*16))+.22*ap); return {bx:bx,ap,d,A,B,pA:pen(T)*(1-cl(vai*4)),pB:pen(u)*(1-cl(vai*4)),co,u,T}; };
  // pulso de cada braço, no mundo
  const poseM=t=>{ const e=est(t),lev=ez((t-(cB-1.35))/.95),flu=.05*Math.sin(t*1.9)*(1-e.ap)-.07*e.ap; const rz=e.bx*-.16+.02*Math.sin(t*1.3); robo(t,{p:V(e.bx+Math.sin(rz)*(-y0)*-1*0,y0+flu*.6,-.05),q:Q().setFromEuler(new THREE.Euler(.05+.10*e.ap,0,rz)),s,an:[['flylegs',t,.85]],fecha:1,fogo:{todos:mix(.45,1.15,e.ap)*(e.d>0?1+1.2*Math.exp(-e.d*3):1),fire_rsb:0,fire_lsb:0},olho:mix(1,2.2,e.ap)});
    const r=mec.root,alvo=(x,y,z)=>r.worldToLocal(V(x,y,z)),polo=V(0,-1,-.35),solto=cl((e.d-.55)/.7);
    const xa=-(e.A+e.pA-GA),xb=e.B+e.pB-GA; const a=alvo(xa,0,.06),b=alvo(xb,0,.06),be=mec.eixo; // antes da segunda chegar, o braço direito dele ainda está dobrado
    const guarda=V(be.x+1.1,be.y-2.2,1.6).lerp(V(be.x+3.6,be.y-.2,.7),lev),vis=V(b.x,b.y,b.z),lim=be.clone().add(vis.clone().sub(be).clampLength(0,ALC/s)); const al=e.u<0?guarda.lerp(lim,ez((t-(cB-.55))/.5)):b; const desc=V(be.x+1.6,be.y-2.6,1.2);
    braco(mec,'d',a.lerp(V(-desc.x,desc.y,desc.z),ez(solto)),polo,V(-1,-1.6*solto,.2*solto).normalize());braco(mec,'e',al.lerp(desc,ez(solto)),polo,V(1,e.u<0?-1.2*(1-ez((t-(cB-1.1))/.8)):-1.6*solto,.1).normalize());
    r.updateMatrixWorld(true); return e; };
  // matriz de cada Terra: superfície encostada na mão
  const mat=(e,l)=>{const s_=l?1:-1,X=l?e.B:e.A,g=l?gB:gA;return new THREE.Matrix4().compose(V(s_*(X+topo(l)),0,0),Q().setFromEuler(new THREE.Euler(g[0],g[1],0,'XYZ')),V(esc,esc,esc));};
  const maos=(t,l)=>{ const e=poseM(t),inv=mat(e,l).invert(),q0=Q().setFromRotationMatrix(new THREE.Matrix4().extractRotation(inv)); return GARRA[l?'e':'d'].cx.map(([j,c,h])=>({c:j.localToWorld(c.clone()).applyMatrix4(inv).toArray(),q:j.getWorldQuaternion(Q()).premultiply(q0).toArray(),h:h.toArray().map(v=>Math.max(.02,v*s/esc))})); };
  // cada lado é calculado uma vez, com as regras de quebra do jogo
  const lados=[['tA',0,cA],['tB',1,cB]].map(([n,l,tc])=>{ const C=PR.crat[n];C.ap0=ap0;const Q_=quebra(C,{maos:t=>maos(t,l),tc,ap:t=>est(t).ap,so,fim:so+1.4,mat:PR[n].duplo,sem:l+1});for(const m of Q_.malhas)PR[n].gira.add(m); return {n,...Q_,ver:v=>Q_.malhas.forEach(m=>m.visible=v),conta:Q_.conta}; });
  return {conta:()=>lados.map(l=>l.conta()),est,poseM,GA,S0,w,poe(t){ const e=poseM(t); lados.forEach(({n,ver,pon},l)=>{const p=PR[n];p.position.setX((l?1:-1)*((l?e.B:e.A)+topo(l)));p.cavada=true;ver(true);const u=PR[n].duplo.uniforms,k=l?'left':'right';u.uBrOn.value=1;mec.ossos[k+'_upper_arm'].getWorldPosition(u.uBr.value[0]);mec.ossos[k+'_lower_arm'].getWorldPosition(u.uBr.value[1]);mec.ossos[k+'_hand'].localToWorld(u.uBr.value[2].set(0,-GARRA.e.comp*.6,0));pon(t);}); return e; },guarda(){lados.forEach(({n,ver})=>{PR[n].cavada=false;ver(false);PR[n].duplo.uniforms.uBrOn.value=0;});}}; }
