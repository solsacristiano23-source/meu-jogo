// Quebra de blocos com as regras do próprio Minecraft: o bloco racha (10 estágios), quebra e solta migalhas chatas da textura;
// bloco arremessado sobe e cai reto, sem girar, e encaixa de volta na grade.
import * as THREE from 'three';
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),TQ=20;
// C: cratera (planeta.js). maos(t): caixas da mão no espaço da Terra. tc bate, ap(t) força do aperto, so solta
export function quebra(C,{maos,tc,ap,so,fim,mat,sem=1}){
  const n=V(...C.dir),rn=(i,k)=>{const v=Math.sin(i*127.1+k*311.7+sem*17.3)*43758.5453;return v-Math.floor(v);},B=C.blocos,ks=(i,j)=>i+','+j,topo=new Map(),P=[],p=V(),q=new THREE.Quaternion();
  for(const k in C.col)topo.set(k,C.col[k].H); const R0=Math.max(...B.map(b=>b.y)),G=16,D=[],cen=B.map(b=>V(...b.c)),est=B.map(()=>({s:[],r:[],vivo:1}));
  // distância de cada coluna até o centro do contato, ao longo do chão
  B.forEach((b,i)=>{const c=cen[i],a=c.dot(n);D[i]=c.clone().addScaledVector(n,-a).length();b.alt=Math.max(...B.filter(o=>o.i===b.i&&o.j===b.j).map(o=>o.y))===b.y;});
  const parte=(t,i,m,f=1)=>{const b=B[i],o=pos(i,t);if(!o)return;q.set(...b.q);for(let k=0;k<m;k++){const s=P.length,l=V(rn(s,1)-.5,rn(s,2)-.5,rn(s,3)-.5),v=l.clone().addScaledVector(V(rn(s,4)-.5,rn(s,5)-.5,rn(s,6)-.5),.8).normalize().multiplyScalar((rn(s,7)+rn(s,8)+1)*.06*f);v.y+=.10*f;
      P.push({t,v:4/(rn(s,9)*.9+.1)+3,o:l.multiplyScalar(.72).applyQuaternion(q).add(V(...o)),d:v.multiplyScalar(.72).applyQuaternion(q),e:.05+.05*rn(s,10),g:.029,T:b.tp,u:[Math.floor(rn(s,11)*4)/4,Math.floor(rn(s,12)*4)/4],cor:b.cp});}};
  const lugar=(i,j,y)=>{const c=C.col[ks(i,j)];return c&&{c:V(...c.m).multiplyScalar(C.raio(y)),q:c.q};};
  function pos(i,t){const S=est[i].s;let u=null;for(const s of S)if(s.t<=t)u=s;if(!u)return B[i].c;if(u.fim)return null;const x=t-u.t;if(x>=u.T)return u.b.toArray();const k=x/u.T,r=u.r0+u.v*x-G*x*x/2;return p.copy(u.a).normalize().lerp(V().copy(u.b).normalize(),k).normalize().multiplyScalar(r).toArray();}
  const atira=(i,t,v,anda)=>{const b=B[i],a=V(...pos(i,t)),fora=a.clone().addScaledVector(n,-a.dot(n)).normalize();let me=null;for(let di=-2;di<3;di++)for(let dj=-2;dj<3;dj++){const c=C.col[ks(b.i+di,b.j+dj)];if(!c)continue;const m=V(...c.m).multiplyScalar(a.length()).sub(a),l=m.length()/.72;if(l<.5||l>anda+.4||m.normalize().dot(fora)<.55)continue;const w=rn(i,di*5+dj+40);if(!me||w>me[0])me=[w,b.i+di,b.j+dj];}
    if(!me)return; const ko=ks(b.i,b.j),kd=ks(me[1],me[2]),y=topo.get(kd)+1,L=lugar(me[1],me[2],y),r0=a.length(),r1=L.c.length(),de=v*v-2*G*(r1-r0);if(de<=0)return;const T=(v+Math.sqrt(de))/G; topo.set(ko,b.y-1);topo.set(kd,y);est[i].s.push({t,T,a,b:L.c,r0,v});est[i].voa=t+T;b.i=me[1];b.j=me[2];b.y=y;parte(t,i,10);parte(t+T,i,8,.7);};
  const some=(i,t,m,f)=>{parte(t,i,m,f);est[i].s.push({t,fim:1});est[i].vivo=0;const k=ks(B[i].i,B[i].j);if(topo.get(k)===B[i].y)topo.set(k,B[i].y-1);};
  const dt=1/60;
  for(let t=tc-.2;t<fim;t+=dt){ const M=maos(t).map(m=>({c:V(...m.c),q:new THREE.Quaternion(...m.q).invert(),h:m.h})),k=ap(t),F=.60*cl((t-tc)*5)+.45*k;
    B.forEach((b,i)=>{const e=est[i];if(!e.vivo)return;const c=V(...pos(i,t));let d=9;for(const m of M){p.copy(c).sub(m.c).applyQuaternion(m.q);d=Math.min(d,Math.hypot(Math.max(0,Math.abs(p.x)-m.h[0]),Math.max(0,Math.abs(p.y)-m.h[1]),Math.max(0,Math.abs(p.z)-m.h[2])));}
      if(d<.34){some(i,t,t<tc+.3?34:26,t<tc+.3?1.7:1);return;} if(t<tc||t>so||t<e.voa)return; const g=Math.floor(11*(1-d/2.1)*F*(.75+.5*rn(i,3))),u=e.r.length?e.r[e.r.length-1][1]:-1;if(g>u){if(g>9&&d<1.2){some(i,t,30,1);return;}e.r.push([t,Math.min(9,g)]);if(rn(i,60+g)<.4)parte(t,i,4,.6);} });
    // a pancada: os blocos de cima em volta sobem numa roda que se abre
    B.forEach((b,i)=>{const L=D[i],a=est[i],q1=tc+.03+L/24,q2=so+.03+L/30;if(!a.vivo||t<a.voa||topo.get(ks(b.i,b.j))!==b.y)return;if(t>=q1&&t-dt<q1&&L>1.3&&rn(i,20)<.62*(1-L/6.5))atira(i,t,(4.2+4.6*rn(i,21))*(1.15-L/9),1+Math.round(rn(i,22)));if(t>=q2&&t-dt<q2&&rn(i,23)<.55*(1-L/6))atira(i,t,6+6*rn(i,24),2);
      for(const [w,h] of [[.35,.09],[.95,.10],[1.35,.12]]){const z=C.ap0+w+L/20;if(t>=z&&t-dt<z&&L>1.5&&rn(i,30+w)<h)atira(i,t,2.6+2.4*rn(i,31+w),1);}});
  }
  // ---- malhas: blocos, rachaduras e migalhas
  const malha=(N,m)=>{const g=new THREE.BufferGeometry(),A={};for(const [k,z] of [['position',3],['normal',3],['aUv',3],['aCor',4],['aCen',3],['aSom',1]]){A[k]=new THREE.Float32BufferAttribute(new Float32Array(N*4*z),z);g.setAttribute(k,A[k]);}const I=[];for(let i=0;i<N*4;i+=4)I.push(i,i+1,i+2,i,i+2,i+3);g.setIndex(I);const o=new THREE.Mesh(g,m);o.frustumCulled=false;o.layers.set(3);o.visible=false;return {o,A,g};};
  const u0=mat.uniforms,novo=x=>{const m=mat.clone();m.uniforms={...u0,...x};return m;},mR=novo({uRach:{value:1}});mR.transparent=true;mR.depthWrite=false;mR.polygonOffset=true;mR.polygonOffsetFactor=-2;mR.polygonOffsetUnits=-2; const NF=B.length*6,CAP=5200,X=malha(NF,mat),R=malha(NF,mR),Z=malha(CAP,novo({uBill:{value:1}}));R.o.renderOrder=6;
  for(const Y of [X,R]){let o=0;B.forEach((b,i)=>{q.set(...b.q);for(let k=0;k<24;k++,o++){Y.A.normal.setXYZ(o,...V(...b.n[k]).applyQuaternion(q).toArray());Y.A.aUv.setXYZ(o,b.u[k*3],b.u[k*3+1],b.u[k*3+2]);Y.A.aCor.setXYZW(o,b.cor[k*4],b.cor[k*4+1],b.cor[k*4+2],0);if(Y===X)Y.A.aSom.setX(o,b.som[k]);}});}
  const gi=B.map(b=>{q.set(...b.q);return b.p.map(v=>V(...v).applyQuaternion(q));}),TODAS=[X.o,R.o,Z.o];
  return {malhas:TODAS,conta:()=>({quebrados:est.filter(e=>!e.vivo).length,voaram:est.filter(e=>e.voa).length,rachados:est.filter(e=>e.vivo&&e.r.length).length,migalhas:P.length}),pon(t){ let o=0,w=0; B.forEach((b,i)=>{const c=pos(i,t),e=est[i];let g=-1;if(c)for(const r of e.r)if(r[0]<=t)g=r[1];const c0=c?c[0]:0,c1=c?c[1]:0,c2=c?c[2]:0;for(let k=0;k<24;k++,o++){const v=gi[i][k];if(c)X.A.position.setXYZ(o,c0+v.x,c1+v.y,c2+v.z);else X.A.position.setXYZ(o,0,0,0); if(g>=0){R.A.position.setXYZ(o,c0+v.x*1.004,c1+v.y*1.004,c2+v.z*1.004);R.A.aUv.setZ(o,C.T('destroy_stage_'+g));}else R.A.position.setXYZ(o,0,0,0);} });
    X.A.position.needsUpdate=R.A.position.needsUpdate=R.A.aUv.needsUpdate=true;
    for(const m of P){const x=(t-m.t)*TQ;if(x<0||x>=m.v||w>=CAP)continue;const f=1-.98**x,l=f/.02,y=m.g*(x/.02-l/.02);p.copy(m.o).addScaledVector(m.d,l).addScaledVector(n,-y); const T=m.T,[a,b]=m.u,s=.25,k=m.cor.map(v=>v*.75);
      [[-1,1,0,0],[-1,-1,0,1],[1,-1,1,1],[1,1,1,0]].forEach(([cx,cy,uu,vv],i)=>{const h=w*4+i;Z.A.position.setXYZ(h,p.x,p.y,p.z);Z.A.normal.setXYZ(h,n.x,n.y,n.z);Z.A.aCen.setXYZ(h,cx*m.e,cy*m.e,0);Z.A.aUv.setXYZ(h,a+(uu*.98+.01)*s,b+(vv*.98+.01)*s,T);Z.A.aCor.setXYZW(h,...k,.2);});w++;}
    Z.g.setDrawRange(0,w*6);for(const k in Z.A)Z.A[k].needsUpdate=true; }}; }
