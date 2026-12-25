// Física de corpo rígido de verdade (motor Rapier): cada bloco tem peso, atrito e bate nos outros e na mão do robô.
let R=null; export async function liga(){ if(!R){const m=await import('/m/rapier.mjs');await m.default.init();R=m.default;} }
// blocos/fixos: {c,q,h}; mini: {c,h,v,w,t}; maos(t): caixas que se movem [{c,q,h}]. Devolve a posição e o giro de cada um a cada passo.
export function simula({blocos,fixos,mini=[],maos,g,t0,t1,hz=60,depois}){ const w=new R.World({x:g[0],y:g[1],z:g[2]}); w.timestep=1/hz; w.numSolverIterations=6;
  const cx=(b,k)=>R.ColliderDesc.cuboid(b.h[0]*k,b.h[1]*k,b.h[2]*k).setFriction(.85).setRestitution(.05),v=a=>({x:a[0],y:a[1],z:a[2]}),qq=a=>({x:a[0],y:a[1],z:a[2],w:a[3]});
  for(const b of fixos)w.createCollider(cx(b,1),w.createRigidBody(R.RigidBodyDesc.fixed().setTranslation(...b.c).setRotation(qq(b.q))));
  const D=blocos.map(b=>{const r=w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(...b.c).setRotation(qq(b.q)).setLinearDamping(.12).setAngularDamping(.35).setSleeping(true));w.createCollider(cx(b,.965).setDensity(b.d||1),r);return r;});
  const M=mini.map(()=>null),K=maos(t0).map(m=>{const r=w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(...m.c).setRotation(qq(m.q)));w.createCollider(cx(m,1),r);return r;});
  const n=Math.ceil((t1-t0)*hz)+2,T=blocos.length+mini.length,F=new Float32Array(n*T*7);
  for(let i=0;i<n;i++){ const t=t0+i/hz; maos(t).forEach((m,j)=>{K[j].setNextKinematicTranslation(v(m.c));K[j].setNextKinematicRotation(qq(m.q));}); if(depois)w.gravity=v(depois(t));
    mini.forEach((m,j)=>{if(!M[j]&&t>=m.t){const r=M[j]=w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(...m.c).setLinvel(...m.v).setAngvel(v(m.w)).setLinearDamping(.25).setAngularDamping(.4));w.createCollider(cx(m,1).setDensity(.5),r);}});
    w.step(); let o=i*T*7; for(const r of [...D,...M]){ if(r){const p=r.translation(),q=r.rotation();F.set([p.x,p.y,p.z,q.x,q.y,q.z,q.w],o);} o+=7; } }
  w.free(); return {n:T,em(t){ const p=Math.max(0,Math.min(n-1.001,(t-t0)*hz)),i=Math.floor(p),u=p-i,a=i*T*7,b=a+T*7; return j=>{const A=a+j*7,B=b+j*7; if(!F[A+6]&&!F[A+3]&&!F[A+4]&&!F[A+5])return null; const s=F[A+3]*F[B+3]+F[A+4]*F[B+4]+F[A+5]*F[B+5]+F[A+6]*F[B+6]<0?-1:1,r=[];for(let k=0;k<7;k++)r.push(F[A+k]+(F[B+k]*(k>2?s:1)-F[A+k])*u);const l=Math.hypot(r[3],r[4],r[5],r[6]);for(let k=3;k<7;k++)r[k]/=l;return r;}; }}; }
