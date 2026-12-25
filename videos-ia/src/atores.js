// Personagens pixel a pixel (camada externa em relevo), rosto animado e Creeper.
import * as THREE from 'three';
import { hash } from './mundo.js';
export const P=1/16;
const rgb=h=>[(h>>16&255)/255,(h>>8&255)/255,(h&255)/255];
const vari=(h,x,y,s,f=.09)=>{ const k=1+(hash(x,y,s)-.5)*2*f; return rgb(h).map(v=>Math.min(1,v*k)); };
export class Geo { constructor(){this.p=[];this.n=[];this.c=[];this.i=[];}
  quad(a,b,c,d,n,col){ const o=this.p.length/3; this.p.push(...a,...b,...c,...d); for(let k=0;k<4;k++){this.n.push(...n);this.c.push(...col);} this.i.push(o,o+1,o+2,o,o+2,o+3); }
  cubo(x0,y0,z0,x1,y1,z1,col){ this.quad([x1,y0,z1],[x1,y0,z0],[x1,y1,z0],[x1,y1,z1],[1,0,0],col);this.quad([x0,y0,z0],[x0,y0,z1],[x0,y1,z1],[x0,y1,z0],[-1,0,0],col);this.quad([x0,y1,z1],[x1,y1,z1],[x1,y1,z0],[x0,y1,z0],[0,1,0],col);this.quad([x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1],[0,-1,0],col);this.quad([x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1],[0,0,1],col);this.quad([x1,y0,z0],[x0,y0,z0],[x0,y1,z0],[x1,y1,z0],[0,0,-1],col); }
  // caixa w,h,d (px) centrada em x/z, topo em y=topo; cor(face,x,y)->[r,g,b]|null; rel>0 = relevo
  caixa(w,h,d,topo,cor,rel=0){ const X=w/2,Z=d/2;
    const F={ f:[w,h,(x,y)=>[-X+x,topo-y,Z],[1,0,0],[0,0,1]], t:[w,h,(x,y)=>[X-x,topo-y,-Z],[-1,0,0],[0,0,-1]], d:[d,h,(x,y)=>[X,topo-y,Z-x],[0,0,-1],[1,0,0]], e:[d,h,(x,y)=>[-X,topo-y,-Z+x],[0,0,1],[-1,0,0]], c:[w,d,(x,y)=>[-X+x,topo,-Z+y],[1,0,0],[0,1,0]], b:[w,d,(x,y)=>[-X+x,topo-h,Z-y],[1,0,0],[0,-1,0]] };
    for(const [k,[a,b,o,u,n]] of Object.entries(F)) for(let y=0;y<b;y++)for(let x=0;x<a;x++){ const c=cor(k,x,y); if(!c) continue;
      const p=o(x,y),q=o(x+1,y+1), m=v=>v.map(t=>t*P);const fino=(a0,b0,a1,b1,c1)=>{const S=cor.sub&&cor.sub(k,x,y);if(!S){this.quad(a0,b0,a1,b1,n,c1);return;}const L=(p,q,t)=>p.map((v,i)=>v+(q[i]-v)*t),pt=(u,v)=>L(L(b1,a1,u),L(a0,b0,u),v);for(let j=0;j<2;j++)for(let i=0;i<2;i++)this.quad(pt(i/2,(j+1)/2),pt((i+1)/2,(j+1)/2),pt((i+1)/2,j/2),pt(i/2,j/2),n,S[j*2+i]);};
      if(rel){ // camada de fora: casca inflada como no jogo, com borda onde o desenho acaba (sem peças sobrepostas)
        const cy=topo-h/2,I=([a,b,e])=>[a*(X+rel)/X,cy+(b-cy)*(h/2+rel)/(h/2),e*(Z+rel)/Z],Q=[o(x,y+1),o(x+1,y+1),o(x+1,y),o(x,y)],V=Q.map(v=>m(I(v))),B=Q.map(m),v=k==='c'?[0,0,1]:k==='b'?[0,0,-1]:[0,-1,0],tem=(a1,b1)=>a1>=0&&b1>=0&&a1<a&&b1<b&&cor(k,a1,b1),e=c.map(t=>t*.8); fino(...V,c);
        for(const [i,j,dx,dy,w] of [[0,1,0,1,v],[1,2,1,0,u],[2,3,0,-1,v.map(t=>-t)],[3,0,-1,0,u.map(t=>-t)]])if(!tem(x+dx,y+dy))this.quad(V[i],B[i],B[j],V[j],w,e); }
      else { const p1=o(x,y+1),p2=o(x+1,y+1),p3=o(x+1,y),p4=o(x,y); fino(m(p1),m(p2),m(p3),m(p4),c); } } return this; }
  fim(){ const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(this.p,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(this.n,3)); g.setAttribute('aCor',new THREE.Float32BufferAttribute(this.c.map(v=>v**2.2),3)); g.setIndex(this.i); return g; } }

// desenhos no peito (8x12)
const PEITO={
 CHATGPT:['........','...gg...','..gGGg..','..GggG..','..gGGg..','...gg...'], GEMINI:['........','...w....','..wbw...','.wbbbw..','..wbw...','...w....'],
 GROK:['........','........','.w....w.','..w..w..','...ww...','...ww...','..w..w..','.w....w.'], DEEPSEEK:['........','.....w.w','..www.w.','.wwwwww.','.wbwwww.','..wwww..'],
 CLAUDE:['........','..c.c...','...cc.c.','.ccCCc..','..cCCcc.','.c.cc...','...c.c..'], HOST:['........'] };
const PAL={g:0x9ff0d8,G:0xffffff,w:0xf4f8ff,b:0x3d7bff,c:0xffe6cf,C:0xffffff};
export const ELENCO={
 HOST:{pele:0xc98d63,cab:0x4a2c17,roupa:0xd8a520,manga:0xf0ece0,calca:0x34506e,sap:0x3a2a20,olho:0x4b2e18,cor:'#ffd23e',bone:0xc0302a,barba:1},
 CHATGPT:{pele:0xe6b590,cab:0x2b2320,roupa:0x0f8f72,manga:0xf2f4f3,calca:0x33383d,sap:0x1b1b1d,olho:0x1b6b58,cor:'#3fe0b0',gravata:1},
 GEMINI:{pele:0xf0c6a6,cab:0x5b63f0,roupa:0x3f7df5,manga:0x3f7df5,calca:0xe9ecfb,sap:0x8a5cf0,olho:0x3b5bdb,cor:'#8ab4ff',longo:1},
 GROK:{pele:0xd3a27e,cab:0x17171a,roupa:0x1d1d21,manga:0x141416,calca:0x2b2b31,sap:0x0c0c0d,olho:0x202020,cor:'#ffffff',oculos:'sol'},
 DEEPSEEK:{pele:0xedc49e,cab:0x1c2f78,roupa:0x3557e8,manga:0x2947cc,calca:0x20264a,sap:0xe8e8f0,olho:0x223388,cor:'#6f8cff',oculos:'grau'},
 CLAUDE:{pele:0xe9bd98,cab:0x8a4a26,roupa:0xd97757,manga:0xc96848,calca:0x5a4636,sap:0x3d2c22,olho:0x5a3a20,cor:'#ff9d73',cachecol:1},
};
export function criar(nome,mat){
  const E=ELENCO[nome], mesh=g=>new THREE.Mesh(g instanceof Geo?g.fim():g,mat), G=()=>new Geo();
  const root=new THREE.Group(), corpo=new THREE.Group(); root.add(corpo); root.scale.setScalar(.94);
  const joint=(pai,x,y,z=0)=>{ const j=new THREE.Group(); j.position.set(x*P,y*P,z*P); pai.add(j); return j; };
  const hip=joint(corpo,0,12), sig=PEITO[nome];
  const tor=G().caixa(8,12,4,12,(f,x,y)=>{ 
    if(f==='f'&&E.gravata){ if((x===3||x===4)&&y<8) return vari(0x0b3f36,x,y,2); if((x===2||x===5)&&y<2) return rgb(0xffffff); }
    if(y>=11&&f!=='c') return vari(0x2a211b,x,y,3); const sh=f==='f'||f==='t'?1:.94; return vari(E.roupa,x,y,f.charCodeAt(0),.08).map(v=>v*sh*(1-.012*y)); });
  if(sig) tor.caixa(8,12,4,12,(f,x,y)=>{ if(f!=='f'||nome==='CHATGPT') return null; const c=sig[y-1]?.[x]; return c&&c!=='.'?rgb(PAL[c]):null; },.28);
  if(nome==='CHATGPT') tor.caixa(8,12,4,12,(f,x,y)=>f==='f'&&x>=5&&x<=6&&y>=4&&y<=5?rgb(0x9ff0d8):null,.3);
  if(nome==='GROK'||nome==='GEMINI'||nome==='DEEPSEEK') tor.caixa(8.6,2,4.8,12.6,(f,x,y)=>f==='c'||f==='b'?null:x<9?vari(nome==='GROK'?0x2a2a30:E.manga,x,y,7):null,.35);
  if(E.cachecol){ tor.caixa(9,2,5,12.8,(f,x,y)=>f==='c'||f==='b'?null:vari((x+y)%3?0xf3e3cc:0xe0c6a2,x,y,8),.4); tor.cubo(1*P,5*P,2.1*P,3.2*P,11.5*P,2.9*P,rgb(0xf3e3cc)); tor.cubo(1*P,4.3*P,2.1*P,3.2*P,5*P,2.9*P,rgb(0xd97757)); }
  hip.add(mesh(tor));
  // cabeça
  const head=joint(hip,0,12);
  const h=G().caixa(8,8,8,8,(f,x,y)=>{ let c=E.pele; const s=f==='f'?1:.95; if(f==='f'&&y===4&&(x===3||x===4)) return vari(c,x,y,5,.03).map(v=>v*.88); if(f==='f'&&y===5&&(x===1||x===6)) return vari(c,x,y,5,.02).map((v,i)=>v*[1.02,.9,.88][i]); return vari(c,x,y,f.charCodeAt(0)+9,.035).map(v=>v*s); });
  const cabelo=(f,x,y)=>{ const n=hash(x,y,nome.length*7+f.charCodeAt(0)); if(f==='c') return 1; if(f==='b') return 0;
    if(f==='f') return nome==='GEMINI'?(y<2&&!(x===4&&y===1))||x===0||x===7&&y<7 : nome==='GROK'?y<2-(x%2): nome==='CLAUDE'?y<2&&!(y===1&&x>2&&x<5)||(y===2&&(x===0||x===7)):y<1||(y===1&&(x<3||x===7));
    if(E.longo) return 1; if(f==='t') return y<6+(n>.5?1:0); const fr=f==='d'?x:7-x; return y<(fr<2?4:5)+(n>.6?1:0)&&!(y>2&&fr===3&&y<5); };
  h.caixa(8,8,8,8,(f,x,y)=>{ if(!cabelo(f,x,y)) return null; let c=vari(E.cab,x,y,f.charCodeAt(0)+3,.16); if(E.longo){ const k=f==='c'?0:y/8; const a=rgb(0x4f7bff),b=rgb(0xc060e8); c=a.map((v,i)=>(v+(b[i]-v)*k)*(1+(hash(x,y,3)-.5)*.2)); } return c; },.55);
  if(E.longo) for(let k=0;k<7;k++) h.cubo((-4+k*1.15)*P,(-3-hash(k,1,4)*2)*P,-4.8*P,(-2.9+k*1.15)*P,1*P,-3.6*P,rgb(k%2?0xc060e8:0xa65cee));
  if(nome==='GROK') for(let k=0;k<9;k++) h.cubo((-4+k*.9)*P,8*P,(-3+hash(k,2,5)*5)*P,(-2.9+k*.9)*P,(9.2+hash(k,3,5)*1.2)*P,(-1.6+hash(k,2,5)*5)*P,vari(0x222226,k,1,1,.2));
  if(E.barba) h.caixa(8,8,8,8,(f,x,y)=>(f==='f'&&(y===7||(y>4&&(x===0||x===7))))||((f==='d'&&x<3||f==='e'&&x>4)&&y>4)?vari(E.cab,x,y,4,.15):null,.35);
  if(E.bone){ h.caixa(8,3,8,8.6,(f,x,y)=>f==='b'?null:vari(E.bone,x,y,6,.07),.75); h.cubo(-4.4*P,6*P,4*P,4.4*P,6.7*P,7.6*P,rgb(0x9c2420)); h.cubo(-1.5*P,6.9*P,4.7*P,1.5*P,8.6*P,4.95*P,rgb(0xcfcfcf)); }
  if(E.oculos==='sol'){ h.cubo(-3.6*P,3.1*P,4.05*P,-.4*P,5*P,4.7*P,[.03,.03,.05]); h.cubo(.4*P,3.1*P,4.05*P,3.6*P,5*P,4.7*P,[.03,.03,.05]); h.cubo(-4.5*P,4.5*P,4.05*P,4.5*P,5.1*P,4.65*P,[.02,.02,.02]); for(const s of [-1,1]) h.cubo((s>0?4:-4.6)*P,4.4*P,-1*P,(s>0?4.6:-4)*P,5*P,4.6*P,[.02,.02,.02]); h.cubo(-3.2*P,4.1*P,4.7*P,-2.4*P,4.6*P,4.74*P,[.6,.7,.9]); h.cubo(.8*P,4.1*P,4.7*P,1.6*P,4.6*P,4.74*P,[.6,.7,.9]); }
  if(E.oculos==='grau') { for(const s of [-1,1]){ const a=s>0?.35:-3.75,b=a+3.4; const c=[.08,.09,.16]; h.cubo(a*P,5*P,4.1*P,b*P,5.35*P,4.6*P,c); h.cubo(a*P,2.6*P,4.1*P,b*P,2.95*P,4.6*P,c); h.cubo(a*P,2.6*P,4.1*P,(a+.35)*P,5.3*P,4.6*P,c); h.cubo((b-.35)*P,2.6*P,4.1*P,b*P,5.3*P,4.6*P,c); h.cubo((s>0?4:-4.6)*P,4.4*P,-1*P,(s>0?4.6:-4)*P,4.8*P,4.6*P,c);} h.cubo(-.4*P,4.2*P,4.1*P,.4*P,4.6*P,4.6*P,[.08,.09,.16]); }
  head.add(mesh(h));
  // rosto móvel
  const peca=(w,hh,col,x,y,z,e=.02)=>{ const g=G(); g.cubo(-w/2*P,-hh/2*P,0,w/2*P,hh/2*P,e*P,col); const m=mesh(g); m.position.set(x*P,y*P,z*P); head.add(m); return m; };
  const olhos=[-1,1].map(s=>({ s, b:peca(1.9,1.7,[.96,.97,1],s*2,4,4.02), p:peca(.95,1.45,rgb(E.olho),s*2,4,4.06), q:peca(.5,.6,[.02,.02,.02],s*2,4,4.09), l:peca(.32,.32,[1,1,1],s*2+.2,4.4,4.12), t:peca(2,1.75,rgb(E.pele).map(v=>v*.92),s*2,4,4.15), c:peca(2.1,.5,rgb(E.cab).map(v=>v*.7),s*2,5.4,4.05,.4) }));
  const boca=peca(1,1,[.22,.04,.05],0,1.6,4.03), dente=peca(1,.3,[.97,.96,.93],0,1.8,4.07), ling=peca(1,.35,[.8,.3,.32],0,1.3,4.06), canto=[-1,1].map(s=>peca(.55,.55,[.22,.04,.05],s*2,2.2,4.035));
  // braços e pernas com cotovelo e joelho
  const membro=(pai,x,y,manga,mao,k)=>{ const a=joint(pai,x,y), up=G().caixa(4,6,4,k?0:2,(f,X,Y)=>vari(manga,X,Y,f.charCodeAt(0)+k,.07)); a.add(mesh(up)); const b=joint(a,0,k?-6:-4);
    b.add(mesh(G().caixa(3.96,6,3.96,.05,(f,X,Y)=>f==='c'?vari(manga,X,Y,4):vari(X<4&&(Y>=mao||f==='b')?(k?E.sap:E.pele):manga,X,Y,f.charCodeAt(0)+k+2,.06)))); return [a,b]; };
  const [be,ce]=membro(hip,6,10,E.manga,3,0),[bd,cd]=membro(hip,-6,10,E.manga,3,0),[pe,je]=membro(corpo,2,12,E.calca,3,1),[pd,jd]=membro(corpo,-2,12,E.calca,3,1);
  // caixa() com largura fracionada desenha 4 px: ok
  if(nome==='HOST'){ const m=G(); m.cubo(-.6*P,-7*P,1*P,.6*P,-5.9*P,6*P,[.1,.1,.12]); m.cubo(-1.2*P,-7.6*P,6*P,1.2*P,-5.3*P,8.4*P,[.35,.36,.4]); cd.add(mesh(m)); }
  if(nome==='CLAUDE'){ const m=G(); m.cubo(-3*P,-7*P,1.5*P,3*P,-6*P,6.5*P,rgb(0x7b3f2a)); m.cubo(-2.8*P,-6.9*P,1.9*P,3.1*P,-6.1*P,6.3*P,[.93,.89,.78]); ce.add(mesh(m)); }
  if(nome==='CHATGPT'){ const m=G(); m.cubo(-2.6*P,-7.4*P,2*P,2.6*P,-.8*P,2.5*P,rgb(0x8b5a30)); m.cubo(-2.2*P,-7*P,2.5*P,2.2*P,-1.6*P,2.6*P,[.96,.95,.9]); for(let i=0;i<5;i++) m.cubo(-1.7*P,(-2.6-i)*P,2.6*P,(1.5-(i%2))*P,(-2.3-i)*P,2.63*P,[.25,.3,.32]); ce.add(mesh(m)); }
  const J={hip,head,be,bd,ce,cd,pe,pd,je,jd};
  return { nome, root, corpo, J,
    // pose: ângulos; rosto: boca 0..1, pisca 0..1, olhar [x,y], sobr (humor), sorriso
    pose(p){ for(const k in J){ const a=p[k]||[0,0,0]; J[k].rotation.set(a[0],a[1],a[2]); } corpo.position.y=p.y||0; },
    rosto({boca:o=0,pisca=0,olhar=[0,0],sobr=0,sorriso=0,larga=0}){
      for(const e of olhos){ e.p.position.x=e.q.position.x=(e.s*2+olhar[0]*.45)*P; e.l.position.x=(e.s*2+olhar[0]*.45+.2)*P; e.p.position.y=e.q.position.y=(4+olhar[1]*.12)*P; e.t.scale.y=Math.max(.001,pisca); e.t.position.y=(4+.87*(1-pisca))*P; e.t.visible=pisca>.02; e.c.position.y=(5.35+Math.abs(sobr)*.15+(sobr>0?sobr*.35:0))*P; e.c.rotation.z=e.s*(sobr<0?-sobr*.4:-Math.max(0,sobr-.95)*.7); }
      const w=2.2+sorriso*1.3+larga-o*.5, hh=.38+o*1.55; boca.scale.set(w,hh,1); boca.position.y=(1.75-o*.35)*P; canto.forEach((q,i)=>{const s=i?1:-1;q.visible=Math.abs(sorriso)>.25;q.position.set(s*(w/2+.12)*P,(1.75-o*.35+(sorriso>0?hh/2+.12:-hh/2-.08))*P,q.position.z);}); dente.visible=o>.18; dente.scale.set(w*.86,1,1); dente.position.y=(1.75-o*.35+hh/2-.18)*P; ling.visible=o>.4; ling.scale.set(w*.6,1,1); ling.position.y=(1.75-o*.35-hh/2+.2)*P; }
  };
}
export function creeper(mat,img){
  const px=(u,v)=>{ const i=(v*64+u)*4; return [img[i]/255,img[i+1]/255,img[i+2]/255]; };
  const cx=(w,h,d,u,v)=>(f,x,y)=>({f:()=>px(u+d+x,v+d+y),t:()=>px(u+d+w+d+x,v+d+y),d:()=>px(u+d+w+x,v+d+y),e:()=>px(u+x,v+d+y),c:()=>px(u+d+x,v+y),b:()=>px(u+d+w+x,v+y)})[f]();
  const root=new THREE.Group(), M=g=>new THREE.Mesh(g.fim(),mat); root.scale.setScalar(.94);
  root.add(Object.assign(M(new Geo().caixa(8,12,4,18,cx(8,12,4,16,16)))));
  const head=new THREE.Group(); head.position.y=18*P; root.add(head); const hg=new Geo().caixa(8,8,8,8,cx(8,8,8,0,0)); head.add(M(hg));
  const pernas=[[-2,4],[2,4],[-2,-4],[2,-4]].map(([x,z])=>{ const j=new THREE.Group(); j.position.set(x*P,6*P,z*P); j.add(M(new Geo().caixa(4,6,4,0,cx(4,6,4,0,16)))); root.add(j); return j; });
  return { root, head, andar(f,a){ pernas.forEach((p,i)=>p.rotation.x=Math.sin(f+(i%3?Math.PI:0))*a); } };
}
