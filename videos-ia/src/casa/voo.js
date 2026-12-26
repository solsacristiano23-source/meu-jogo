// Voo de super-herói. Poses, tempos e curvas portados do mod Palladium (ThreeTAG, GPL-3.0, ramo 1.20/main):
// HoveringAnimation (heroic), FlightAnimation (heroic), LevitationAnimation e FlightHandler. Este arquivo segue a GPL-3.0.
// O jogo usa y para baixo e frente em -z; aqui é o contrário, então os giros em y e z trocam de sinal.
import * as THREE from 'three';
const G=Math.PI/180,P=1/16,V=(x,y,z)=>new THREE.Vector3(x,y,z),cl=x=>Math.min(1,Math.max(0,x));
export const inBack=x=>2.70158*x*x*x-1.70158*x*x, inOutCubic=x=>x<.5?4*x*x*x:1-(-2*x+2)**3/2, outCirc=x=>Math.sqrt(1-(cl(x)-1)**2);
// t em segundos; o mod conta em tiques (20 por segundo): sin(tique/10)
export const pairar=t=>{const h=Math.sin(t*2);return {bd:[-2.5,-10,-7.5+2.5*h],be:[5,10,7.5-2.5*h],pd:[20-5*h,-15,5,-2.9,13,2],pe:[2.5+5*h,0,2,1.95,12,0]};};
export const deitado=()=>({bd:[-180,0,15],be:[0,17.5,5],pd:[5,-2.5,-2.5,-1.95,12,1],pe:[5,2.5,2.5,1.95,12,1],tor:[-5,0,0]});
const Q=a=>new THREE.Quaternion().setFromEuler(new THREE.Euler(a[0]*G,a[1]*G,a[2]*G,'ZYX'));
export function pose(p,o,k){ if(k<=0)return; for(const n in o){const a=o[n],m=p[n];m.quaternion.slerp(Q(a),Math.min(1,k));if(a.length>3)m.position.lerp(V(a[3]*P,a[4]*P,a[5]*P),Math.min(1,k));} }
// impulso: sobe 0,2 por tique (de 1 a 3 em meio segundo) e cai 0,4 por tique (um quarto de segundo)
export const impulso=(t,liga,desliga=1e9)=>Math.max(0,cl((t-liga)/.5)-cl((t-desliga)/.25));
// curva: o corpo inclina para o lado em que o olhar já virou e a trajetória ainda não
export function inclina(pos,t,F,olho=.28){ const v=u=>pos(u+.02).sub(pos(u-.02)).normalize(),a=v(t),b=v(t+olho),B=V(0,1,0).addScaledVector(F,-F.y).normalize(),L=V().crossVectors(F,B),g=Math.acos(Math.min(1,a.dot(b))); return Math.min(.5,g)*90*G*1.7*Math.sign(L.dot(b.clone().sub(a))); }
// c = centro do corpo; F = para onde voa; an = 0 pairando de pé, 1 deitado em voo
export function voar(p,c,F,an,t,tomba=0,frente){ F=F.clone().normalize(); const cima=V(0,1,0),fz=(frente||V(F.x,0,F.z)).clone().normalize(),qa=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(V().crossVectors(cima,fz),cima,fz));
  let Z=V(0,-1,0).addScaledVector(F,F.y); if(Z.lengthSq()<.02)Z=fz.clone(); Z.normalize(); const qb=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(V().crossVectors(F,Z),F,Z)),d=qb.clone().multiply(qa.clone().invert()); if(d.w<0)d.set(-d.x,-d.y,-d.z,-d.w);
  const an_=2*Math.acos(Math.min(1,d.w)),e=inBack(cl(an)),q=p.root.quaternion; q.copy(qa); if(an_>1e-4){const s=Math.sin(an_/2);q.premultiply(new THREE.Quaternion().setFromAxisAngle(V(d.x/s,d.y/s,d.z/s),an_*e));} q.multiply(new THREE.Quaternion().setFromAxisAngle(cima,tomba*e));
  p.root.position.copy(c).addScaledVector(cima.clone().applyQuaternion(q),-1); pose(p,pairar(t),1); pose(p,deitado(),inOutCubic(cl(an))); p.cab.rotation.set(-1.35*Math.max(0,e),-tomba*e*.6,0,'YXZ'); }
