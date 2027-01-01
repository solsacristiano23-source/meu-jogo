// Renderização: material único (sol + luz assada + sombra), céu, água, partículas, pós.
import * as THREE from 'three';
import { SOL } from './mundo.js';
export const U = { uT:{value:0}, uSol:{value:SOL}, uSM:{value:null}, uSMat:{value:new THREE.Matrix4()}, uSombra:{value:0}, uTex:{value:null}, uNor:{value:null}, uFoco:{value:new THREE.Vector3()}, uPes:{value:[0,1,2,3,4,5].map(()=>new THREE.Vector4(0,-99,0,.5))}, uClarao:{value:new THREE.Vector4(0,-99,0,0)} };
const COMUM = `
uniform float uT; uniform vec3 uSol; uniform sampler2D uSM; uniform mat4 uSMat; uniform vec3 uFoco; uniform vec4 uPes[6]; uniform vec4 uClarao;
const vec3 CSOL=vec3(1.0,.80,.55)*3.1; const vec3 CCEU=vec3(.62,.80,1.12)*.92;
vec3 ceu(vec3 d){ float h=max(d.y,0.); vec3 c=mix(vec3(.80,.86,.90),vec3(.16,.38,.78),pow(h,.52)); float s=max(dot(d,uSol),0.); c+=vec3(1.,.72,.42)*(pow(s,6.)*.28+pow(s,60.)*.5); c=mix(c,vec3(1.0,.83,.64),exp(-h*9.)*.35*(.4+.6*s)); return c*1.15; }
vec3 nevoa(vec3 c,vec3 w){ vec3 v=w-cameraPosition; float d=length(v); float f=1.-exp(-pow(d*.0105,1.6)); f=min(f,.86); return mix(c,ceu(normalize(vec3(v.x,abs(v.y)*.4+d*.03,v.z))),f); }
float ign(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
float sombra(vec3 w,vec3 n,float assada){ vec4 q=uSMat*vec4(w+n*.045,1.); vec3 p=q.xyz*.5+.5; vec2 e=abs(p.xy-.5)*2.; float k=smoothstep(1.,.86,max(e.x,e.y)); if(k<=0.) return assada;
 float a=ign(gl_FragCoord.xy)*6.283, s=0.; for(int i=0;i<8;i++){ float r=sqrt((float(i)+.5)/8.)*.00115, t=a+float(i)*2.4; s+=step(p.z-.0007,texture2D(uSM,p.xy+vec2(cos(t),sin(t))*r).r); } return mix(assada,s/8.,k); }
float contato(vec3 w,vec3 n){ float o=1.; for(int i=0;i<6;i++){ vec3 d=w-uPes[i].xyz; float r=dot(d.xz,d.xz); o*=1.-.62*exp(-r/(uPes[i].w*uPes[i].w))*exp(-abs(d.y)*2.5)*step(.5,n.y); } return o; }
vec3 clarao(vec3 w,vec3 n){ vec3 l=uClarao.xyz-w; float d=length(l); return vec3(1.,.55,.2)*uClarao.w*(.35+.65*max(dot(n,l/d),0.))/(1.+d*d*.35); }
`;
const VS_VENTO = `vec3 vento(vec3 p,float k){ float a=uT*1.7+p.x*.55+p.z*.4; return p+vec3(sin(a)+.5*sin(a*2.3+p.z),0.,cos(a*.8+1.)+.4*sin(a*1.9))*.05*k; }`;
export function materiais(){
  const bloco=corte=>new THREE.ShaderMaterial({ glslVersion:THREE.GLSL3, side:corte?THREE.DoubleSide:THREE.FrontSide, uniforms:{...U,uCorte:{value:corte?1:0}},
    vertexShader:`in vec4 aUv; in vec4 aLuz; out vec3 vUv; out vec4 vL; out vec3 vW; out vec3 vN; uniform float uT; ${VS_VENTO}
     void main(){ vUv=aUv.xyz; vL=aLuz; vec3 p=vento(position,aUv.w); vW=p; vN=normal; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`,
    fragmentShader:`precision highp sampler2DArray; layout(location=0) out vec4 fc; in vec3 vUv; in vec4 vL; in vec3 vW; in vec3 vN; uniform sampler2DArray uTex,uNor; uniform float uCorte,uSombra;
     #define texture2D texture
     ${COMUM}
     void main(){ vec2 px=vUv.xy*16.; vec2 fw=max(fwidth(px),vec2(1e-4)); float mag=max(fw.x,fw.y);
      vec2 sn=floor(px)+.5; vec2 f=px-sn; vec2 nit=sn+clamp(f/fw,-.5,.5)*1.; vec2 uv=mag<.7? (floor(px)+.5)/16.:vUv.xy; vec3 q=vec3(uv,floor(vUv.z+.5));
      vec2 dx=dFdx(vUv.xy),dy=dFdy(vUv.xy); vec4 t=textureGrad(uTex,q,dx,dy);
      if(uCorte>.5&&t.a<(mag>1.?.32:.5)) discard; if(uSombra>.5){ fc=vec4(1.); return; }
      vec3 alb=pow(t.rgb,vec3(2.2)); vec3 n=normalize(vN); float planta=0.;
      if(uCorte<.5){ vec3 b=textureGrad(uNor,q,dx,dy).xyz*2.-1.; b.xy*=smoothstep(1.4,.3,mag); vec3 T=abs(n.y)>.5?vec3(1,0,0):vec3(n.z,0,-n.x); vec3 Bt=abs(n.y)>.5?vec3(0,0,-1):vec3(0,1,0); n=normalize(n+(T*b.x+Bt*b.y)*.75); } else planta=1.;
      vec2 bd=abs(fract(px)-.5); if(uCorte<.5) alb*=1.-.10*smoothstep(.36,.5,max(bd.x,bd.y))*smoothstep(.25,.03,mag);
      vec3 g0=normalize(vN); float nl=max(dot(n,uSol),0.); if(planta>.5) nl=.62; float s=nl>0.?sombra(vW,planta>.5?uSol:g0,vL.a):0.;
      float ao=contato(vW,g0); vec3 v=normalize(cameraPosition-vW);
      vec3 c=alb*(CSOL*nl*s+vL.rgb*CCEU*1.5*ao+vec3(.10,.085,.06)*vL.g+clarao(vW,g0));
      if(planta>.5) c+=alb*vec3(1.,.9,.4)*pow(max(dot(-v,uSol),0.),3.)*s*1.6;
      else { vec3 h=normalize(v+uSol); float gl=dot(t.rgb,vec3(.33)); c+=CSOL*s*pow(max(dot(n,h),0.),38.)*.14*gl; float fr=pow(1.-max(dot(g0,v),0.),5.); c+=ceu(reflect(-v,n))*fr*.10*vL.g; }
      fc=vec4(nevoa(c,vW),1.); }` });
  const ator=new THREE.ShaderMaterial({ glslVersion:THREE.GLSL3, side:THREE.DoubleSide, uniforms:{...U,uBranco:{value:0}},
    vertexShader:`in vec3 aCor; out vec3 vC,vW,vN; void main(){ vC=aCor; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(modelMatrix)*normal); gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader:`layout(location=0) out vec4 fc; in vec3 vC,vW,vN; uniform float uSombra,uBranco;
     #define texture2D texture
     ${COMUM}
     void main(){ if(uSombra>.5){ fc=vec4(1.); return; } vec3 n=normalize(vN),v=normalize(cameraPosition-vW); float w=dot(n,uSol), nl=max(w,0.); float s=nl>0.?sombra(vW,n,1.):0.;
      vec3 amb=mix(vec3(.30,.36,.20),vec3(.72,.86,1.1),n.y*.5+.5)*mix(.55,1.,smoothstep(-.1,1.2,vW.y-7.)); 
      vec3 c=vC*(CSOL*nl*s*.66+amb*1.12+vec3(.5,.36,.26)*max(dot(n,normalize(vec3(-.5,.15,.8))),0.)*.75+clarao(vW,n));
      c+=vC*vec3(.9,.25,.12)*smoothstep(-.25,.15,w)*smoothstep(.35,.0,w)*.25;
      vec3 h=normalize(v+uSol); c+=CSOL*s*pow(max(dot(n,h),0.),24.)*.05; c+=vec3(1.,.85,.65)*pow(1.-max(dot(n,v),0.),4.)*.16;
      c=mix(c,vec3(1.35)*(.55+.45*max(n.y*.6+nl*.6,.25)),uBranco); fc=vec4(nevoa(c,vW),1.); }` });
  const agua=new THREE.ShaderMaterial({ glslVersion:THREE.GLSL3, transparent:true, depthWrite:true, uniforms:U,
    vertexShader:`in vec4 aLuz; out vec3 vW; void main(){ vW=position; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`,
    fragmentShader:`layout(location=0) out vec4 fc; in vec3 vW; uniform float uSombra;
     #define texture2D texture
     ${COMUM}
     float o(vec2 p){ float h=0.; h+=sin(dot(p,vec2(1.1,.6))+uT*1.3)*.5; h+=sin(dot(p,vec2(-.8,1.7))*1.6+uT*1.9)*.3; h+=sin(dot(p,vec2(2.3,-1.1))*2.1-uT*2.4)*.16; h+=sin(dot(p,vec2(-3.1,-2.7))*2.4+uT*3.)*.08; return h; }
     void main(){ if(uSombra>.5) discard; vec2 p=vW.xz; float e=.06; vec3 n=normalize(vec3(o(p)-o(p+vec2(e,0)),e*9.,o(p)-o(p+vec2(0,e)))); vec3 v=normalize(cameraPosition-vW);
      float f=.03+.97*pow(1.-max(dot(n,v),0.),5.); vec3 r=reflect(-v,n); r.y=abs(r.y); vec3 c=vec3(.02,.13,.17); float s=sombra(vW,vec3(0,1,0),1.); c+=vec3(.0,.10,.10)*s; c=mix(c,ceu(r),f); c+=CSOL*pow(max(dot(r,uSol),0.),260.)*6.*s; fc=vec4(nevoa(c,vW),mix(.78,1.,f)); }` });
  const ceu=new THREE.ShaderMaterial({ glslVersion:THREE.GLSL3, side:THREE.BackSide, depthWrite:false, uniforms:U,
    vertexShader:`out vec3 vD; void main(){ vD=position; vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.); gl_Position=p.xyww; }`,
    fragmentShader:`layout(location=0) out vec4 fc; in vec3 vD;
     #define texture2D texture
     ${COMUM}
     void main(){ vec3 d=normalize(vD); vec3 c=ceu(d); vec3 r=normalize(cross(vec3(0,1,0),uSol)),u=cross(uSol,r); vec2 q=vec2(dot(d,r),dot(d,u)); if(dot(d,uSol)>0.&&max(abs(q.x),abs(q.y))<.055) c=vec3(9.,7.4,5.); fc=vec4(c,1.); }` });
  const nuvem=new THREE.ShaderMaterial({ glslVersion:THREE.GLSL3, transparent:true, uniforms:U,
    vertexShader:`out vec3 vW,vN; void main(){ vec4 w=modelMatrix*instanceMatrix*vec4(position,1.); vW=w.xyz; vN=normal; gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader:`layout(location=0) out vec4 fc; in vec3 vW,vN;
     #define texture2D texture
     ${COMUM}
     void main(){ float k=dot(vN,uSol)*.5+.5; vec3 c=mix(vec3(.66,.72,.86),vec3(1.5,1.36,1.18),k); float d=length(vW.xz-cameraPosition.xz); fc=vec4(mix(c,ceu(normalize(vW-cameraPosition)),smoothstep(60.,230.,d)),.88*smoothstep(240.,150.,d)); }` });
  const part=new THREE.ShaderMaterial({ glslVersion:THREE.GLSL3, transparent:true, depthWrite:false, uniforms:{...U,uAtl:{value:null}}, side:THREE.DoubleSide,
    vertexShader:`in vec4 iPos; in vec4 iCor; in float iQ; out vec2 vU; out vec4 vC; void main(){ vec4 m=viewMatrix*vec4(iPos.xyz,1.); m.xy+=position.xy*iPos.w; vU=vec2((position.x+.5+mod(iQ,16.))/16.,(.5-position.y+floor(iQ/16.))/4.); vC=iCor; gl_Position=projectionMatrix*m; }`,
    fragmentShader:`layout(location=0) out vec4 fc; in vec2 vU; in vec4 vC; uniform sampler2D uAtl; void main(){ vec4 t=texture(uAtl,vU); if(t.a<.1) discard; fc=vec4(pow(t.rgb,vec3(2.2))*vC.rgb,vC.a*t.a); }` });
  const deb=new THREE.ShaderMaterial({ glslVersion:THREE.GLSL3, uniforms:U,
    vertexShader:`in vec4 aUv; in float iL; out vec3 vUv,vW,vN; void main(){ vUv=vec3(aUv.xy,iL); vec4 w=instanceMatrix*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(instanceMatrix)*normal); gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader:`precision highp sampler2DArray; layout(location=0) out vec4 fc; in vec3 vUv,vW,vN; uniform sampler2DArray uTex; uniform float uSombra;
     #define texture2D texture
     ${COMUM}
     void main(){ if(uSombra>.5){fc=vec4(1.);return;} vec3 a=pow(texture(uTex,vec3(vUv.xy,floor(vUv.z+.5))).rgb,vec3(2.2)); vec3 n=normalize(vN); float nl=max(dot(n,uSol),0.); fc=vec4(nevoa(a*(CSOL*nl*sombra(vW,n,1.)+vec3(.5,.6,.75)*(.8+.4*n.y)+clarao(vW,n)*2.),vW),1.); }` });
  return { solido:bloco(false), corte:bloco(true), ator, agua, ceu, nuvem, part, deb };
}
export class Motor {
  constructor(w,h){
    this.w=w;this.h=h; const r=this.r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true}); r.setSize(w,h,false); r.autoClear=false; r.toneMapping=THREE.NoToneMapping; r.outputColorSpace=THREE.LinearSRGBColorSpace;
    this.cam=new THREE.PerspectiveCamera(40,w/h,.1,400); this.sol=new THREE.OrthographicCamera(-17,17,17,-17,1,120);
    this.sm=new THREE.WebGLRenderTarget(2048,2048,{depthTexture:new THREE.DepthTexture(2048,2048,THREE.UnsignedIntType),minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter}); U.uSM.value=this.sm.depthTexture;
    this.rt=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,samples:4,depthTexture:new THREE.DepthTexture(w,h,THREE.UnsignedIntType)});
    const mk=k=>new THREE.WebGLRenderTarget(w/k|0,h/k|0,{type:THREE.HalfFloatType,depthBuffer:false}); this.d=mk(2); this.b1=mk(4); this.b2=mk(4); this.c1=mk(10); this.c2=mk(10);
    this.q=new THREE.Mesh(new THREE.PlaneGeometry(2,2)); this.qs=new THREE.Scene(); this.qs.add(this.q); this.q.frustumCulled=false; this.qc=new THREE.Camera();
    const f=(u,fs)=>new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,depthTest:false,depthWrite:false,uniforms:u,vertexShader:`out vec2 u; void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`layout(location=0) out vec4 fc; in vec2 u; ${fs}`});
    const V=v=>({value:v}), COC=`uniform float uF,uA; float z(vec2 p){ float d=texture(tZ,p).r; return .1*400./(400.-d*399.9); } float coc(float d){ return clamp((d-uF)/d*uA,-1.,1.); }`;
    this.mDof=f({tC:V(null),tZ:V(null),uF:V(4),uA:V(.5),uP:V(new THREE.Vector2(1/w,1/h))},`uniform sampler2D tC,tZ; uniform vec2 uP; ${COC}
      void main(){ float c0=coc(z(u)); vec3 s=min(texture(tC,u).rgb,vec3(6.)); float W=1.; const float M=17.; for(int i=0;i<26;i++){ float r=sqrt((float(i)+.5)/26.),a=float(i)*2.39996; vec2 o=vec2(cos(a),sin(a))*r*M; vec2 p=u+o*uP; float c=coc(z(p)); float m=max(abs(c)*M-r*M+1.,0.); if(c>c0+.02) m=min(m,max(abs(c0)*M-r*M+1.,0.)); m=clamp(m,0.,1.); vec3 t=min(texture(tC,p).rgb,vec3(6.)); s+=t*m; W+=m; } fc=vec4(s/W,abs(c0)); }`);
    this.mBri=f({tC:V(null)},`uniform sampler2D tC; void main(){ vec3 c=min(texture(tC,u).rgb,vec3(8.)); float l=max(c.r,max(c.g,c.b)); fc=vec4(c*smoothstep(1.1,2.4,l),1.); }`);
    this.mBlu=f({tC:V(null),uD:V(new THREE.Vector2())},`uniform sampler2D tC; uniform vec2 uD; void main(){ vec3 s=vec3(0.); float W=0.; for(int i=-6;i<=6;i++){ float g=exp(-float(i*i)/14.); s+=texture(tC,u+uD*float(i)).rgb*g; W+=g; } fc=vec4(s/W,1.); }`);
    this.mFim=f({tC:V(null),tD:V(null),tB:V(null),tG:V(null),tZ:V(null),uF:V(4),uA:V(.5),uFl:V(0),uPreto:V(0),uS:V(0),uP:V(new THREE.Vector2(1/w,1/h))},`uniform sampler2D tC,tD,tB,tG,tZ; uniform float uFl,uPreto,uS; uniform vec2 uP; ${COC}
      vec3 aces(vec3 x){ return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.); }
      void main(){ vec3 c=texture(tC,u).rgb; vec4 d=texture(tD,u); c=mix(c,d.rgb,smoothstep(.05,.22,d.a)); c+=texture(tB,u).rgb*.20+texture(tG,u).rgb*.22; c+=vec3(1.,.8,.55)*uFl; c=aces(c*.60); c=pow(c,vec3(1./2.2)); float l=dot(c,vec3(.3,.6,.1)); c=mix(vec3(l),c,1.10); c=mix(c,c*c*(3.-2.*c),.22); c*=mix(vec3(.96,.99,1.06),vec3(1.04,1.01,.95),l); vec2 q=(u-.5)*vec2(.8,1.); c*=1.-dot(q,q)*.62; float n=fract(sin(dot(u*vec2(917.,1511.)+uS,vec2(12.9898,78.233)))*43758.5453)-.5; c+=n*.018; fc=vec4(c*(1.-uPreto),1.); }`);
  }
  passo(m,alvo){ this.q.material=m; this.r.setRenderTarget(alvo); this.r.render(this.qs,this.qc); }
  quadro(cena,o){ const r=this.r,f=o.sombraEm; // sombra ancorada na grade de texels p/ não tremer
    this.sol.position.copy(f).addScaledVector(SOL,60); this.sol.lookAt(f); this.sol.updateMatrixWorld(); U.uSMat.value.multiplyMatrices(this.sol.projectionMatrix,this.sol.matrixWorldInverse.copy(this.sol.matrixWorld).invert());
    U.uSombra.value=1; U.uSM.value=null; cena.semSombra.visible=false; r.setRenderTarget(this.sm); r.clear(); r.render(cena,this.sol); cena.semSombra.visible=true; U.uSombra.value=0; U.uSM.value=this.sm.depthTexture;
    r.setRenderTarget(this.rt); r.clear(); r.render(cena,this.cam);
    const D=this.mDof.uniforms,F=this.mFim.uniforms; D.tC.value=F.tC.value=this.rt.texture; D.tZ.value=F.tZ.value=this.rt.depthTexture; D.uF.value=F.uF.value=o.foco; D.uA.value=F.uA.value=o.abertura;
    this.passo(this.mDof,this.d); this.mBri.uniforms.tC.value=this.d.texture; this.passo(this.mBri,this.b1);
    const B=this.mBlu.uniforms, bl=(a,b,x,y)=>{ B.tC.value=a.texture; B.uD.value.set(x,y); this.passo(this.mBlu,b); };
    bl(this.b1,this.b2,1/this.b1.width,0); bl(this.b2,this.b1,0,1/this.b1.height); bl(this.b1,this.c1,1/this.c1.width,0); bl(this.c1,this.c2,0,1/this.c1.height);
    F.tD.value=this.d.texture; F.tB.value=this.b1.texture; F.tG.value=this.c2.texture; F.uFl.value=o.flash||0; F.uPreto.value=o.preto||0; F.uS.value=(o.n%97)*.013; this.passo(this.mFim,null); }
}
