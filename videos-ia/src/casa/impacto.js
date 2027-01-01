// "Impact frame" de anime: o quadro vira desenho a tinta (contorno, hachura, linhas de velocidade e uma cor só) por alguns quadros.
// uso no `post` da tomada: impacto(t, x, {de: tempo da batida, cor:[r,g,b], centro:[0..1,0..1]}). Vale de `antes` s antes até `dura` s depois.
import {hash} from '../mundo.js';
const w=360,h=640,mk=()=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;};let A,B,O;
const sm=(a,b,x)=>{const k=Math.min(1,Math.max(0,(x-a)/(b-a)));return k*k*(3-2*k);};
export function impacto(t,x,{de,cor=[40,40,40],centro=[.55,.48],raio=.30,sem=0}){
  const L=x.canvas.width,H=x.canvas.height,q=Math.round((t-de)*30),pose=Math.floor((q+10)/2)+sem*17;   // desenho novo a cada 2 quadros, como no anime
  A??=mk();B??=mk();if(!O){O=document.createElement('canvas');O.width=L/2;O.height=H/2;}
  const a=A.getContext('2d',{willReadFrequently:true});a.filter='blur(.8px)';a.drawImage(x.canvas,0,0,w,h);a.filter='none';const p=a.getImageData(0,0,w,h).data,N=w*h,Y=new Float32Array(N),C=new Float32Array(N);
  for(let i=0;i<N;i++){const r=p[i*4],g=p[i*4+1],b=p[i*4+2];Y[i]=(.3*r+.59*g+.11*b)/255;C[i]=(Math.max(r,g,b)-Math.min(r,g,b))/255;}
  const cx=centro[0]*w,cy=centro[1]*h,R=raio*w,E=new Float32Array(N),F=new Float32Array(N);
  for(let j=1;j<h-1;j++)for(let i=1;i<w-1;i++){const k=j*w+i;let e=0;for(const V of [0,1,2]){const v=o=>p[(k+o)*4+V],gx=v(1)-v(-1)+.5*(v(1-w)-v(-1-w)+v(1+w)-v(-1+w)),gy=v(w)-v(-w)+.5*(v(w-1)-v(-w-1)+v(w+1)-v(-w+1));e=Math.max(e,Math.hypot(gx,gy));}
    E[k]=e/255;F[k]=1-sm(.75,1.35,Math.hypot((i-cx)/R,(j-cy)/(R*1.75)));}   // F: 1 no personagem, 0 no fundo
  const ow=O.width,oh=O.height,o=O.getContext('2d'),im=o.createImageData(ow,oh),D=im.data,le=(V,u,v)=>{u=Math.min(w-1.01,Math.max(0,u));v=Math.min(h-1.01,Math.max(0,v));const i=u|0,j=v|0,f=u-i,g=v-j,k=j*w+i;return (V[k]*(1-f)+V[k+1]*f)*(1-g)+(V[k+w]*(1-f)+V[k+w+1]*f)*g;};
  const s=w/ow,ru=(a,b)=>{const i=Math.floor(a),j=Math.floor(b),f=a-i,g=b-j,k=(m,n)=>hash(m,n,pose);return (k(i,j)*(1-f)+k(i+1,j)*f)*(1-g)+(k(i,j+1)*(1-f)+k(i+1,j+1)*f)*g-.5;};
  const P=[246,241,230],I=[16,14,20];
  for(let y=0;y<oh;y++)for(let z=0;z<ow;z++){
    const tre=1.7*ru(z*.05,y*.05),u=z*s+tre,v=y*s+1.7*ru(z*.05+40,y*.05+9),f=le(F,u,v),l=le(Y,u,v),e=le(E,u,v),c=le(C,u,v),gr=ru(z*.5,y*.5);
    const dx=z*s-cx,dy=y*s-cy,an=Math.atan2(dy,dx)/Math.PI*95,d=Math.hypot(dx/R,dy/(R*1.75)),ia=Math.floor(an),r1=hash(ia,3,pose),fi=Math.abs(an-ia-.5)*2;
    let K=P,m=0; // m: quanto de tinta
    m=Math.max(m,sm(.46-.12*f,.58-.12*f,e+.10*gr)*(.62+.38*f));                                        // contorno: forte no personagem, leve no fundo
    const ha=Math.sin((z+y*.9+6*tre)*.62);const es=.10+.06*f;if(l<es)m=1;else if(l<.20+.16*f&&ha>.35-.30*f)m=Math.max(m,.70+.25*f);       // preto chapado e hachura
    const ini=.95+.75*r1;if(r1>.30&&d>ini&&fi<Math.min(.85,(d-ini)*.55))m=Math.max(m,1);                       // linhas de velocidade
    const pi=sm(.24,.34,c+.06*gr)*(.34+.50*f)+(l<.55?.10:0);K=cor.map((q,i)=>q*pi+P[i]*(1-pi));
    const k=(y*ow+z)*4;for(let i=0;i<3;i++)D[k+i]=K[i]*(1-m)+I[i]*m;D[k+3]=255; }
  o.putImageData(im,0,0);const zo=1.05-.012*Math.max(0,q),tx=(hash(pose,1,2)-.5)*16,ty=(hash(pose,2,3)-.5)*16;x.save();x.imageSmoothingQuality='high';x.translate(centro[0]*L+tx,centro[1]*H+ty);x.scale(zo,zo);x.drawImage(O,-centro[0]*L,-centro[1]*H,L,H);x.restore(); }
// devolve o tempo da batida mais perto de t (dentro da janela), ou null
export const perto=(t,L,antes=.067,dura=.10)=>{const i=L.findIndex(b=>t>=b-antes-.004&&t<b+dura-.004);return i<0?null:[L[i],i];};
