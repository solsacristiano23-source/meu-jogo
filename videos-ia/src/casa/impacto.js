// "Impact frame" de anime. Nada de filtro: desenha de novo o personagem a partir do modelo, em tinta chapada (preto, branco e no máximo uma cor),
// fundo vazio e poucos traços grandes de pincel. Uso no `post` da tomada: impacto(x, M.cam, [pj.a, pj.b], {estilo, cor, pose, ang, zoom, foco}).
import {THREE} from './porta.js';
import {hash} from '../mundo.js';
const lum=(r,g,b)=>.25*(.3*r+.59*g+.11*b)+.75*Math.max(r,g,b);   // cor viva conta como clara (rosto colorido não some)
// corte claro/escuro de cada skin (Otsu), para a tinta respeitar o desenho da roupa
function corte(root){ if(root.userData.corte)return root.userData.corte;const H=new Float64Array(64);root.traverse(o=>{const c=o.geometry?.attributes.aCor;if(c)for(let i=0;i<c.count;i+=2)H[Math.min(63,lum(c.getX(i),c.getY(i),c.getZ(i))*63|0)]++;});
  let T=0,So=0,b=0,w=0,mx=-1,k=.4;for(let i=0;i<64;i++){T+=H[i];So+=i*H[i];}for(let i=0;i<64;i++){w+=H[i];b+=i*H[i];if(!w||w===T)continue;const v=w*(T-w)*(b/w-(So-b)/(T-w))**2;if(v>mx){mx=v;k=(i+1)/63;}}return root.userData.corte=Math.min(.62,Math.max(.22,k)); }
let Z,ID,TO,cv;
export function impacto(x,cam,quem,{estilo=0,cor=[230,60,50],pose=0,ang=.6,zoom=1.15,foco=[.55,.5]}){
  const W=x.canvas.width,H=x.canvas.height,N=W*H;Z??=new Float32Array(N);ID??=new Int32Array(N);TO??=new Uint8Array(N);Z.fill(9);ID.fill(0);
  const jx=(hash(pose,1,7)-.5)*26,jy=(hash(pose,2,7)-.5)*26,v=new THREE.Vector3(),LZ=new THREE.Vector3(Math.cos(ang)*.75,.55,.45).transformDirection(cam.matrixWorld),nm=new THREE.Vector3();let parte=0;
  for(const p of quem){const ct=corte(p.root);p.root.updateWorldMatrix(true,true);p.root.traverse(o=>{let q=o;while(q&&q!==p.root){if(!q.visible)return;q=q.parent;}const g=o.geometry;if(!o.isMesh||!g?.attributes.position||!g.attributes.normal)return;parte++;
    const P=g.attributes.position,Q=g.attributes.normal,C=g.attributes.aCor,I=g.index,n=I?I.count:P.count,sx=[],sy=[],sz=[];
    for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i).applyMatrix4(o.matrixWorld).project(cam);sx.push(((v.x*.5+.5-foco[0])*zoom+foco[0])*W+jx);sy.push(((-v.y*.5+.5-foco[1])*zoom+foco[1])*H+jy);sz.push(v.z);}
    for(let t=0;t<n;t+=3){const [a,b,c]=[0,1,2].map(k=>I?I.getX(t+k):t+k),ar=(sx[b]-sx[a])*(sy[c]-sy[a])-(sy[b]-sy[a])*(sx[c]-sx[a]);if(ar>=0)continue;
      nm.fromBufferAttribute(Q,a);const fa=Math.abs(nm.x)>.5?(nm.x>0?1:2):Math.abs(nm.y)>.5?(nm.y>0?3:4):nm.z>0?5:6;const luz=nm.transformDirection(o.matrixWorld).dot(LZ),L=C?lum(C.getX(a),C.getY(a),C.getZ(a)):.1,cl=luz<-.05?0:L>ct?2:1;   // 0 sombra, 1 roupa escura, 2 claro
      const x0=Math.max(0,Math.floor(Math.min(sx[a],sx[b],sx[c]))),x1=Math.min(W-1,Math.ceil(Math.max(sx[a],sx[b],sx[c]))),y0=Math.max(0,Math.floor(Math.min(sy[a],sy[b],sy[c]))),y1=Math.min(H-1,Math.ceil(Math.max(sy[a],sy[b],sy[c])));
      for(let y=y0;y<=y1;y++)for(let X=x0;X<=x1;X++){const u=((sx[b]-X)*(sy[c]-y)-(sy[b]-y)*(sx[c]-X))/ar,w=((sx[c]-X)*(sy[a]-y)-(sy[c]-y)*(sx[a]-X))/ar,s=1-u-w;if(u<-.001||w<-.001||s<-.001)continue;const z=u*sz[a]+w*sz[b]+s*sz[c],k=y*W+X;if(z<Z[k]){Z[k]=z;ID[k]=parte*8+fa;TO[k]=cl;}} }});
    parte+=100;}
  const PR=[12,11,14],BR=[250,250,250],fundo=estilo?cor:PR,traco=estilo?PR:BR,xs=x;
  xs.save();xs.fillStyle=`rgb(${fundo})`;xs.fillRect(0,0,W,H);xs.fillStyle=`rgb(${traco})`;
  // pinceladas: grandes, tortas, desiguais, todas na mesma direção (não é sol de raios)
  xs.translate(foco[0]*W,foco[1]*H);xs.rotate(ang);const r=(a,b)=>hash(a,b,pose+31);for(let i=0;i<11;i++){const lado=i%2?1:-1,off=lado*(170+1000*r(i,1)**1.4),lg=8+78*r(i,2)**2.6,c0=-1500+900*r(i,3),c1=c0+900+1500*r(i,4),M=14,a=[],b=[];for(let k=0;k<=M;k++){const u=k/M,gr=lg*Math.sin(Math.PI*Math.min(1,u*.92+.08))**.55*(1-.55*u),mei=off+off*.16*(u-.5)+9*Math.sin(u*5+i*2);a.push([c0+(c1-c0)*u,mei-gr*(.5+.10*r(i*20+k,5))]);b.unshift([c0+(c1-c0)*u,mei+gr*(.5+.10*r(i*20+k,6))]);}xs.beginPath();[...a,...b].forEach((q,k)=>k?xs.lineTo(...q):xs.moveTo(...q));xs.fill();}
  xs.restore();
  // personagem: branco e preto chapados; contorno grosso por fora, fino por dentro
  cv??=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d'),im=g.createImageData(W,H),D=im.data,put=(k,c)=>{D[k*4]=c[0];D[k*4+1]=c[1];D[k*4+2]=c[2];D[k*4+3]=255;};
  const dist=(teste,mx)=>{const d=new Uint8Array(N).fill(255),f=[];for(let y=1;y<H-1;y++)for(let X=1;X<W-1;X++){const k=y*W+X;if(teste(k)){d[k]=0;f.push(k);}}for(let i=0;i<f.length;i++){const k=f[i],e=d[k]+1;if(e>mx)continue;for(const o of e%2?[1,-1,W,-W]:[1,-1,W,-W,W+1,W-1,-W+1,-W-1]){const q=k+o;if(q>=0&&q<N&&d[q]===255){d[q]=e;f.push(q);}}}return d;};
  const fora=dist(k=>!!ID[k]!==!!ID[k+1]||!!ID[k]!==!!ID[k+W],13),dentro=dist(k=>ID[k]&&ID[k+1]&&ID[k+W]&&((ID[k]>>3)!==(ID[k+1]>>3)&&Math.abs(Z[k]-Z[k+1])>.00012||(ID[k]>>3)!==(ID[k+W]>>3)&&Math.abs(Z[k]-Z[k+W])>.00012||(ID[k]&7)!==(ID[k+1]&7)||(ID[k]&7)!==(ID[k+W]&7)),4);
  for(let k=0;k<N;k++){const y=k/W|0,X=k%W,pe=7+5*Math.sin(X*.006+y*.009+pose*2.1);if(ID[k]){const t=TO[k];let c=t===2?BR:PR;if(dentro[k]<(t===2?4:2))c=t===2?PR:BR;if(t===0)c=dentro[k]<1?BR:PR;if(t===2&&fora[k]<pe*.8)c=PR;put(k,c);}else if(fora[k]<(estilo?pe:pe*.75))put(k,estilo?PR:BR);}
  g.putImageData(im,0,0);x.drawImage(cv,0,0); }
// troca da vez: devolve [tempo da batida, índice, quadro] se t estiver na janela
export const perto=(t,L,antes=1,dura=3)=>{const i=L.findIndex(b=>{const q=Math.round((t-b)*30);return q>=-antes&&q<dura;});return i<0?null:[L[i],i,Math.round((t-L[i])*30)];};
