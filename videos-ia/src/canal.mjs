// foto do canal: os cinco no alto de um prédio, à noite. uso: MODULOS=... node canal.mjs quadrada.png redonda.png
import { createRequire } from 'node:module';import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const {chromium}=createRequire(import.meta.url)('playwright'),src=import.meta.dirname,NM=process.env.MODULOS||src+'/../node_modules',MC=path.join(NM,'minecraft-assets/minecraft-assets/data/1.21.9');
const pagina=async()=>{
  const THREE=await import('three'),{jogador,item}=await import('/s/jogador.js');
  const T=2048,P=1/16,img=u=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>e(Error(u));i.src=u;}),lona=(w,h=w)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')];};
  const px=async(u,n)=>{const im=await img(u);n=n||im.width;const [c,g]=lona(n);g.drawImage(im,0,0,n,n,0,0,n,n);return g.getImageData(0,0,n,n).data;};
  let sem=7;const rnd=()=>(sem=(sem*16807)%2147483647)/2147483647;
  const R=new THREE.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});R.setSize(T,T);R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.15;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.setClearColor(0,0);
  const cena=new THREE.Scene(),cam=new THREE.PerspectiveCamera(27.2,1,.1,200);cam.position.set(0,.35,7.6);cam.lookAt(0,1.07,0);
  const mat=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.72,side:THREE.DoubleSide}),luz=new THREE.MeshBasicMaterial({vertexColors:true,toneMapped:false}),acesos=[];
  cena.add(new THREE.HemisphereLight(0x9db4ff,0x7a4a55,1.7));
  const sol=(c,f,x,y,z,som)=>{const l=new THREE.DirectionalLight(c,f);l.position.set(x,y,z);if(som){l.castShadow=true;l.shadow.mapSize.set(4096,4096);Object.assign(l.shadow.camera,{left:-3,right:3,top:4,bottom:-3,near:.1,far:30});l.shadow.normalBias=.02;l.shadow.radius=5;}cena.add(l);};
  sol(0xffd9b0,3.0,-3.2,3.4,6,1);sol(0xa9c8ff,5.5,1.2,4.5,-6);sol(0x7aa2ff,1.6,5,1.5,-1.5);sol(0xff9a5a,1.5,-5,.4,-1.5);
  // prédio de blocos
  const tex=async n=>{const t=new THREE.Texture(await img('/b/'+n+'.png'));t.magFilter=THREE.NearestFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.anisotropy=8;t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.needsUpdate=true;return t;};
  const bloco=async(n,x0,y0,z0,x1,y1,z1)=>{const w=x1-x0,h=y1-y0,d=z1-z0,m=[[d,h],[d,h],[w,d],[w,d],[w,h],[w,h]];const t=await tex(n);const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m.map(([a,b])=>{const q=t.clone();q.repeat.set(a,b);q.needsUpdate=true;return new THREE.MeshStandardMaterial({map:q,roughness:.85});}));o.position.set((x0+x1)/2,(y0+y1)/2,(z0+z1)/2);o.castShadow=o.receiveShadow=true;cena.add(o);};
  await bloco('polished_blackstone_bricks',-4,-5,-3,4,-.5,.5);await bloco('chiseled_stone_bricks',-4,-.5,-3,4,-.25,.56);await bloco('smooth_stone',-4,-.25,-3,4,0,.62);await bloco('polished_blackstone_bricks',-.5,0,-1,.5,.5,-.1);
  // capa ao vento
  const capa=(cor,cor2,fase,vira=1)=>{const g=new THREE.BufferGeometry(),p=[],c=[],q=new THREE.Color(),W=10,H=16,pt=(u,v)=>{let x=0,y=0,a=0;for(let i=0;i<v;i++){a=.98*Math.min(1,i/8)+Math.sin(i*.55+fase)*.16*(i/H);x+=Math.sin(a)*P*1.12;y-=Math.cos(a)*P*1.12;}const k=v/H,q=(u-W/2)*P*(.95+.12*k);return[vira*x+q*Math.cos(a*.8),y+vira*q*Math.sin(a*.8),-.16-k*.30+Math.sin(u*.8+v*.35+fase)*.06*k];};
    for(let v=0;v<H;v++)for(let u=0;u<W;u++){const b=u===0||u===W-1||v>=H-2;q.set(b?cor2:cor).multiplyScalar(.93+.12*((u*7+v*13)%5)/4);const a=pt(u,v),d=pt(u+1,v),e=pt(u+1,v+1),f=pt(u,v+1);p.push(...a,...f,...e,...a,...e,...d);for(let i=0;i<6;i++)c.push(q.r,q.g,q.b);}
    g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));g.computeVertexNormals();const m=new THREE.Mesh(g,mat);m.castShadow=m.receiveShadow=true;return m;};
  const trata=raiz=>{const ms=[];raiz.traverse(m=>{if(m.isMesh&&m.geometry.attributes.aCor)ms.push(m);});for(const m of ms){m.castShadow=m.receiveShadow=true;const g=m.geometry,a=g.attributes.aCor,L=[],N=[],id=g.index.array,col=new Float32Array(a.count*3);for(let i=0;i<col.length;i++)col[i]=Math.min(1.5,a.array[i])*(Math.max(a.array[i-i%3],a.array[i-i%3+1],a.array[i-i%3+2])>1?.74:1);g.setAttribute('color',new THREE.BufferAttribute(col,3));
    for(let i=0;i<id.length;i+=3){const k=id[i];(Math.max(a.getX(k),a.getY(k),a.getZ(k))>1?L:N).push(id[i],id[i+1],id[i+2]);}g.setIndex(N);if(L.length){const h=g.clone();h.setIndex(L);const b=new THREE.Mesh(h,luz);acesos.push(b);m.add(b);}}};
  const H=-.57,gente=[ // nome, x, y, z, giro, pose, capa
    ['grok',0,.5,-.5,0,{olhar:[0,.03],braco:[-.12,0,-.22],bracoE:[.05,0,.24]},['#23252e','#8fa3c8',.4]],
    ['claude',-1.08,0,-.35,.16,{olhar:[.0,0],braco:[.05,0,-.22],bracoE:[.05,0,.2]},['#c8502a','#7d2a14',1.6,-1]],
    ['chatgpt',1.08,0,-.35,-.16,{olhar:[0,0],braco:[.05,0,-.2],bracoE:[.05,0,.22]},['#128a5e','#0a4a38',2.6]],
    ['deepseek',-0.555,H,.70,.12,{olhar:[-.05,.02],braco:[-.35,0,-.16],bracoE:[-.35,0,.03],pernas:[-.95,-.80]},['#d0202a','#f2c230',.9,-1]],
    ['gemini',0.555,H,.70,-.12,{olhar:[.05,.02],braco:[-.35,0,-.03],bracoE:[-.35,0,.16],pernas:[-.80,-.95]},['#7a4fe0','#f07ac0',3.2]]];
  for(const [n,x,y,z,g,pose,cp] of gente){const j=jogador(await px('/k/'+n+'.png'),mat);j.pose(pose);if(pose.pernas){j.pd.rotation.set(pose.pernas[0],.08,0);j.pe.rotation.set(pose.pernas[1],-.08,0);}j.root.position.set(x,y,z);j.root.rotation.y=g;if(n==='grok'){const e=item(await px('/i/diamond_sword.png',16),mat,{diagonal:true,escala:1.25});e.rotation.set(1.9,Math.PI/2,0,'YXZ');j.md.add(e);}trata(j.root);const c=capa(...cp);c.position.set(0,23.4*P,0);j.corpo.add(c);cena.add(j.root);}
  // cidade ao fundo
  const jan=[];for(let k=0;k<5;k++){const [c,g]=lona(128,256),[e,h]=lona(128,256);g.fillStyle=['#2a2f48','#33304c','#25304a','#3a3350','#2b2b44'][k];g.fillRect(0,0,128,256);h.fillStyle='#000';h.fillRect(0,0,128,256);for(let y=0;y<256;y+=8)for(let x=0;x<128;x+=8){g.fillStyle=`rgba(0,0,0,${rnd()*.16})`;g.fillRect(x,y,8,8);}
    for(let y=8;y<250;y+=24)for(let x=8;x<120;x+=16){const on=rnd()<.46;g.fillStyle=on?'#ffcf7a':'#161b30';g.fillRect(x,y,8,12);if(on){h.fillStyle=['#ffc266','#ffd99a','#ff9f4a','#9fd4ff'][rnd()*4|0];h.fillRect(x,y,8,12);}}
    const t=[c,e].map(q=>{const t=new THREE.CanvasTexture(q);t.magFilter=THREE.NearestFilter;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;t.colorSpace=THREE.SRGBColorSpace;return t;});jan.push(new THREE.MeshStandardMaterial({map:t[0],emissiveMap:t[1],emissive:0xffffff,emissiveIntensity:1.5,roughness:1,fog:true}));}
  cena.fog=new THREE.Fog(0x4a3a78,16,75);
  const cid=new THREE.Group();cena.add(cid);for(const [z,n,alt] of [[-20,9,1.0],[-30,12,2.6],[-44,16,4.8]])for(let i=0;i<n;i++){const l=(9.6-z)*.235*2,x=((i+.5)/n-.5)*l+(rnd()-.5),w=l/n*(.75+rnd()*.35),c=Math.abs(x)/(l/2),topo=alt*(.35+c*1.45)+rnd()*2.6+.3,h=22,m=new THREE.Mesh(new THREE.BoxGeometry(w,h,w),jan[rnd()*5|0]);m.position.set(x,topo-h/2,z);const u=m.geometry.attributes.uv;for(let k=0;k<u.count;k++)u.setXY(k,u.getX(k)*Math.max(.5,Math.round(w*2.6)/8),1-(1-u.getY(k))*2.6);cid.add(m);if(rnd()<.35){const a=new THREE.Mesh(new THREE.BoxGeometry(.09,1.6,.09),new THREE.MeshStandardMaterial({color:0x222639}));a.position.set(x,topo+.8,z);cid.add(a);const b=new THREE.Mesh(new THREE.BoxGeometry(.2,.2,.2),new THREE.MeshBasicMaterial({color:0xff4040,toneMapped:false,fog:false}));b.position.set(x,topo+1.6,z);cid.add(b);}}
  // céu
  const [cv,g]=lona(T),ceu=g.createLinearGradient(0,0,0,T*.78);for(const [k,c] of [[0,'#0a1238'],[.38,'#1f2a70'],[.68,'#5b3f96'],[.88,'#b0588f'],[1,'#ee8d6a']])ceu.addColorStop(k,c);g.fillStyle=ceu;g.fillRect(0,0,T,T);
  g.globalCompositeOperation='screen';g.globalAlpha=.9;g.drawImage(await img('/d/ceu.jpg'),1500,200,900,900,0,0,T,T);g.globalAlpha=1;
  const lx=T*.5,ly=T*.315,lr=T*.245,hal=g.createRadialGradient(lx,ly,lr*.8,lx,ly,lr*2.3);hal.addColorStop(0,'rgba(190,205,255,.75)');hal.addColorStop(.3,'rgba(130,140,240,.32)');hal.addColorStop(1,'rgba(90,80,200,0)');g.fillStyle=hal;g.fillRect(0,0,T,T);g.globalCompositeOperation='source-over';
  const [lc,lg]=lona(T);lg.filter='brightness(1.9) contrast(.82)';lg.beginPath();lg.arc(lx,ly,lr*.985,0,7);lg.clip();lg.drawImage(await img('/d/lua.png'),lx-lr,ly-lr,lr*2,lr*2);lg.filter='none';lg.globalCompositeOperation='source-atop';lg.fillStyle='rgba(255,232,190,.42)';lg.fillRect(0,0,T,T);g.drawImage(lc,0,0);
  R.render(cena,cam);g.drawImage(R.domElement,0,0);
  // brilho: só o que está aceso, desfocado
  const pre=new THREE.MeshBasicMaterial({color:0,fog:false});cena.traverse(m=>{if(m.isMesh&&!acesos.includes(m)&&!(m.parent===cid))m.material=pre;});cena.fog.color.set(0);cena.traverse(l=>{if(l.isLight)l.intensity=0;});R.setClearColor(0,1);R.render(cena,cam);
  g.globalCompositeOperation='lighter';for(const [r,a] of [[8,.16],[30,.20],[90,.20]]){g.filter=`blur(${r}px)`;g.globalAlpha=a;g.drawImage(R.domElement,0,0);}g.filter='none';g.globalAlpha=1;
  g.globalCompositeOperation='source-over';const v=g.createRadialGradient(T/2,T*.46,T*.34,T/2,T/2,T*.56);v.addColorStop(0,'rgba(8,6,30,0)');v.addColorStop(1,'rgba(8,6,30,.42)');g.fillStyle=v;g.fillRect(0,0,T,T);
  window.saida=red=>{const [c,q]=lona(1024);q.imageSmoothingQuality='high';if(red){q.beginPath();q.arc(512,512,511,0,7);q.clip();}q.drawImage(cv,0,0,1024,1024);return c.toDataURL('image/png').split(',')[1];};window.ok=1;
};
const pastas={m:NM+'/three/build',k:src+'/../skins',b:MC+'/blocks',i:MC+'/items',d:src+'/../midia',s:src},html=`<!doctype html><script type="importmap">{"imports":{"three":"/m/three.module.js"}}</script><script type="module">(${pagina})()</script>`;
const srv=http.createServer((q,r)=>{const [,d,b]=q.url.split('/');if(!b){r.setHeader('content-type','text/html');return r.end(html);}r.setHeader('content-type',{png:'image/png',jpg:'image/jpeg'}[b.split('.').pop()]||'text/javascript');fs.createReadStream(path.join(pastas[d]||src,path.basename(b))).on('error',()=>{r.statusCode=404;r.end();}).pipe(r);});await new Promise(k=>srv.listen(0,'127.0.0.1',k));
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
try{const p=await b.newPage();p.on('pageerror',e=>console.log(e.stack||e));p.on('console',m=>m.type()==='error'&&console.log(m.text()));await p.goto(`http://127.0.0.1:${srv.address().port}/`);await p.waitForFunction('window.ok',null,{timeout:55000});
for(const i of [0,1])fs.writeFileSync(process.argv[2+i],Buffer.from(await p.evaluate(r=>saida(r),i),'base64'));}finally{await b.close();srv.close();}
