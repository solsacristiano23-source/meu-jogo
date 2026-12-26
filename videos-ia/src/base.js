// Peças comuns às cenas: texturas, céu, nuvens, partículas e explosão.
import * as THREE from 'three';
import { TEX, hash, chao } from './mundo.js';
import { U } from './motor.js';
const V=(x,y,z)=>new THREE.Vector3(x,y,z), clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const img=s=>new Promise((k,e)=>{const i=new Image();i.onload=()=>k(i);i.onerror=()=>e(Error('imagem'));i.src=s;});
export async function texturas(D,mats){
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
  const atlas=document.createElement('canvas');atlas.width=512;atlas.height=128;const h=atlas.getContext('2d');h.imageSmoothingEnabled=false;
  for(let i=0;i<16;i++)h.drawImage(await img(D.tex['particle/explosion_'+i]),i*32,0,32,32); for(let i=0;i<12;i++)h.drawImage(await img(D.tex['particle/big_smoke_'+i]),i*32,32,32,32); h.drawImage(await img(D.tex['particle/heart']),12*32,32,32,32); h.fillStyle='#fff';h.fillRect(0,64,32,32);
  const t=new THREE.CanvasTexture(atlas);t.magFilter=t.minFilter=THREE.NearestFilter;t.generateMipmaps=false;t.flipY=false;mats.part.uniforms.uAtl.value=t;
}
export function ambiente(cena,mats){ let partM,debM;
  const ceu=new THREE.Mesh(new THREE.SphereGeometry(50,24,16),mats.ceu); ceu.frustumCulled=false; ceu.renderOrder=1.5; cena.semSombra.add(ceu);
  const nv=[]; for(let x=-20;x<20;x++)for(let z=-20;z<20;z++) if(hash(x>>1,z,300)*.6+hash(x>>2,z>>1,301)*.6>.78) nv.push([x*11,62,z*11]);
  const nm=new THREE.InstancedMesh(new THREE.BoxGeometry(11.01,4,11.01),mats.nuvem,nv.length); nv.forEach((p,i)=>nm.setMatrixAt(i,new THREE.Matrix4().setPosition(...p))); nm.frustumCulled=false; nm.renderOrder=3; cena.semSombra.add(nm); cena.nuvem=nm;
  const pg=new THREE.InstancedBufferGeometry(),pl=new THREE.PlaneGeometry(1,1); pg.index=pl.index;pg.setAttribute('position',pl.attributes.position); for(const [k,s] of [['iPos',4],['iCor',4],['iQ',1]])pg.setAttribute(k,new THREE.InstancedBufferAttribute(new Float32Array(400*s),s)); partM=new THREE.Mesh(pg,mats.part);partM.frustumCulled=false;partM.renderOrder=5;cena.semSombra.add(partM);
  const bg=new THREE.BoxGeometry(1,1,1),u=bg.attributes.uv,a4=new Float32Array(u.count*4);for(let i=0;i<u.count;i++){a4[i*4]=u.getX(i);a4[i*4+1]=1-u.getY(i);}bg.setAttribute('aUv',new THREE.BufferAttribute(a4,4));bg.setAttribute('iL',new THREE.InstancedBufferAttribute(new Float32Array(90),1)); debM=new THREE.InstancedMesh(bg,mats.deb,90);debM.frustumCulled=false;cena.add(debM);
  return [partM,debM]; }
export function explosao(o,dt,seed,P,L,camAtual){ if(dt<0) return;
  const dir=i=>{const u=hash(i,seed,1)*2-1,f=hash(i,seed,2)*6.283,r=Math.sqrt(1-u*u);return V(r*Math.cos(f),u*.8+.25,r*Math.sin(f));};
  for(let i=0;i<34;i++){const a=hash(i,seed,3)*.13,k=(dt-a)/(.42+hash(i,seed,4)*.3);if(k<0||k>=1)continue;const q=o.clone().addScaledVector(dir(i),(.4+hash(i,seed,5)*2.3)*(.35+.65*Math.sqrt(k)));const h=(1-k);P.push([q,1+hash(i,seed,6)*1.5,k*16|0,[.35+h*(1.5+hash(i,seed,18)),.16+h*h*(.75+hash(i,seed,19)*.6),.06+h*h*.28],1]);}
  for(let i=0;i<46;i++){const a=.05+hash(i,seed,7)*.25,vida=1.3+hash(i,seed,8)*1.4,k=(dt-a)/vida;if(k<0||k>=1)continue;const v=dir(i+99);const q=o.clone().addScaledVector(v,3.6*(1-Math.exp(-dt*2.2))*(.3+hash(i,seed,9)));q.y+=dt*(.5+hash(i,seed,10));const g=.35+hash(i,seed,11)*.45;P.push([q,1+hash(i,seed,12)*1.3+k,16+Math.min(11,k*12|0),[g,g*.95,g*.9],.6*(1-k*k)]);}
  for(let i=0;i<50;i++){const vida=.5+hash(i,seed,13)*.8;if(dt>vida)continue;const v=dir(i+300).multiplyScalar(6+hash(i,seed,14)*7);P.push([V(o.x+v.x*dt,o.y+v.y*dt+2*dt-7*dt*dt,o.z+v.z*dt),.07,32,[7,3.2,.8],1]);}
  for(let i=0;i<80;i++){const v=dir(i+500).multiplyScalar(3.5+hash(i,seed,15)*6.5);v.y=Math.abs(v.y)*1.1+3;let y=o.y+v.y*dt-10*dt*dt,x=o.x+v.x*dt,z=o.z+v.z*dt;const s=.16+hash(i,seed,16)*.34;let rt=dt; const pis=chao+s/2; if(y<pis&&dt>.25&&Math.hypot(x-o.x,z-o.z)>2.6){rt=(v.y+Math.sqrt(v.y*v.y+40*(o.y-pis)))/20;y=pis;x=o.x+v.x*rt;z=o.z+v.z*rt;} if(V(x,y,z).distanceTo(camAtual)<1.6)continue; L.push([V(x,y,z),s,[rt*7*hash(i,2),rt*9*hash(i,3),rt*5],hash(i,seed,17)<.4?2:hash(i,seed,17)<.7?1-1:3]);} }
export function soltar(P,L,cam,partM,debM){
  P.sort((a,b)=>b[0].distanceToSquared(cam)-a[0].distanceToSquared(cam)); const A=partM.geometry.attributes; P.slice(0,400).forEach(([p,s,q,co,al],i)=>{A.iPos.setXYZW(i,p.x,p.y,p.z,s);A.iCor.setXYZW(i,...co,al);A.iQ.setX(i,q);}); A.iPos.needsUpdate=A.iCor.needsUpdate=A.iQ.needsUpdate=true; partM.geometry.instanceCount=Math.min(400,P.length); partM.visible=P.length>0;
  const mm=new THREE.Matrix4(),qq=new THREE.Quaternion(); L.forEach(([p,s,r,l],i)=>{debM.setMatrixAt(i,mm.compose(p,qq.setFromEuler(new THREE.Euler(...r)),V(s,s,s)));debM.geometry.attributes.iL.setX(i,l);}); debM.count=L.length;debM.visible=L.length>0;debM.instanceMatrix.needsUpdate=debM.geometry.attributes.iL.needsUpdate=true;
}
