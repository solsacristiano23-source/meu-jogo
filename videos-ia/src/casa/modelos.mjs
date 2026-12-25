// Lê modelos de blocos no formato do Minecraft (jogo e mods) e devolve faces prontas.
import fs from 'node:fs'; import path from 'node:path';
export function biblioteca({mc,cfm,adorn}){
  const van=JSON.parse(fs.readFileSync(`${mc}/blocks_models.json`)), ad={}; const anda=d=>{for(const e of fs.readdirSync(d,{withFileTypes:true})){const p=path.join(d,e.name);if(e.isDirectory()){if(!/^(\.git|build|run)$/.test(e.name))anda(p);}else{const m=p.match(/assets\/adorn\/models\/block\/(.+)\.json$/);if(m)ad[m[1]]=p;}}}; anda(adorn);
  const le=(ns,n)=>{ if(ns==='cfm')return JSON.parse(fs.readFileSync(`${cfm}/models/block/${n}.json`)); if(ns==='adorn'){if(!ad[n])throw Error('adorn '+n);return JSON.parse(fs.readFileSync(ad[n]));} if(!van[n])throw Error('sem modelo '+n); return van[n]; };
  const parte=(s,ns0)=>{let [ns,n]=s.includes(':')?s.split(':'):['minecraft',s];if(ns==='mc')ns='minecraft';return [ns,n.replace(/^block\//,'')];};
  const tex={}, png=(ns,n)=>{const k=ns+':'+n; if(!tex[k]){const f=ns==='cfm'?`${cfm}/textures/block/${n}.png`:ns==='adorn'?`${adorn}/common/src/main/resources/assets/adorn/textures/block/${n}.png`:`${mc}/blocks/${n}.png`;tex[k]='data:image/png;base64,'+fs.readFileSync(f).toString('base64');}return k;};
  const resolve=nome=>{ let [ns,n]=parte(nome),T={},El=null; for(let k=0;k<9;k++){const j=le(ns,n);T={...j.textures,...T};El??=j.elements;if(!j.parent||/builtin|block\/block$/.test(j.parent))break;[ns,n]=parte(j.parent);if(ns==='minecraft'&&n==='block')break;}
    const t=s=>{for(let i=0;i<9&&s?.startsWith?.('#');i++)s=T[s.slice(1)];if(typeof s==='object')s=s.sprite;return s;}, Q=[]; let cheio=false;
    for(const e of El||[]){ const [x1,y1,z1]=e.from,[x2,y2,z2]=e.to; if(x1<=0&&y1<=0&&z1<=0&&x2>=16&&y2>=16&&z2>=16)cheio=true;
      const F={north:[[x2,y2,z1],[x2,y1,z1],[x1,y1,z1],[x1,y2,z1],[0,0,-1],[16-x2,16-y2,16-x1,16-y1]],south:[[x1,y2,z2],[x1,y1,z2],[x2,y1,z2],[x2,y2,z2],[0,0,1],[x1,16-y2,x2,16-y1]],west:[[x1,y2,z1],[x1,y1,z1],[x1,y1,z2],[x1,y2,z2],[-1,0,0],[z1,16-y2,z2,16-y1]],east:[[x2,y2,z2],[x2,y1,z2],[x2,y1,z1],[x2,y2,z1],[1,0,0],[16-z2,16-y2,16-z1,16-y1]],up:[[x1,y2,z1],[x1,y2,z2],[x2,y2,z2],[x2,y2,z1],[0,1,0],[x1,z1,x2,z2]],down:[[x1,y1,z2],[x1,y1,z1],[x2,y1,z1],[x2,y1,z2],[0,-1,0],[x1,16-z2,x2,16-z1]]};
      for(const [d,f] of Object.entries(e.faces||{})){ const q=F[d],u=f.uv||q[5],uv=[[u[0],u[1]],[u[0],u[3]],[u[2],u[3]],[u[2],u[1]]],r=(f.rotation||0)/90; let P=q.slice(0,4).map(v=>v.map(a=>a/16)),N=[...q[4]];
        if(e.rotation){const R=e.rotation,o=R.origin.map(a=>a/16),A=R.angle*Math.PI/180,c=Math.cos(A),s=Math.sin(A),esc=R.rescale?1/Math.abs(c):1,rot=(v,k)=>{let [x,y,z]=v;return R.axis==='x'?[x,(y*c-z*s)*k,(y*s+z*c)*k]:R.axis==='y'?[(x*c+z*s)*k,y,(-x*s+z*c)*k]:[(x*c-y*s)*k,(x*s+y*c)*k,z];};P=P.map(v=>rot(v.map((a,i)=>a-o[i]),esc).map((a,i)=>a+o[i]));N=rot(N,1);}
        const s=t(f.texture);if(!s||s.startsWith?.('#'))continue;const [a,b]=parte(s);Q.push({p:P,n:N,uv:[0,1,2,3].map(i=>uv[(i+r)%4].map(v=>v/16)),t:png(a,b),c:f.cullface||null,s:e.shade===false?1:0}); } }
    return {q:Q,cheio}; };
  return {resolve,tex};
}
