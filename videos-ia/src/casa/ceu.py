"""Prepara o céu: Via Láctea + estrelas (mapa de estrelas real por cima), nuvens e a foto da lua. uso: ceu.py lua.jpg estrelas.png saida"""
import sys,numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
lua,est,out=sys.argv[1:];R=np.random.default_rng(11);W,H=4096,2048
vol=R.random((64,64,64)).astype(np.float32)
def fbm(p,f,o,g=.5):
    s=0;a=1;t=0
    for i in range(o):s=s+a*map_coordinates(vol,[(c*f+17.3*i)%64 for c in p],order=1,mode='grid-wrap');t+=a;a*=g;f*=2.03
    return s/t
th,ph=np.meshgrid(np.linspace(0,np.pi,H//2),np.linspace(-np.pi,np.pi,W//2,endpoint=False),indexing='ij')
d=[np.sin(th)*np.cos(ph),np.cos(th),np.sin(th)*np.sin(ph)]
pol=np.array([.80,.36,.42]);pol/=np.linalg.norm(pol);nuc=np.array([-.55,.42,-.72]);nuc-=pol*(nuc@pol);nuc/=np.linalg.norm(nuc)
lat=sum(a*b for a,b in zip(d,pol));cen=sum(a*b for a,b in zip(d,nuc))*.5+.5
n1=fbm(d,5,6,.58);n2=fbm(d,11,6,.62);larg=.13+.12*cen**3
faixa=np.exp(-(lat/larg)**2)*(.35+.9*cen**2)*np.clip(n1*2.4-.62,0,1.5);fenda=np.exp(-((lat+.02-(n1-.5)*.18)/(.035+.05*cen))**2)*np.clip(n2*3.2-1.05,0,1);b=faixa*(1-.86*fenda)
cor=np.stack([b*(.62+.38*cen),b*.62,b*(.78-.22*cen)],-1)*.30;neb=np.clip(fbm(d,9,5)-.62,0,1)*np.exp(-(lat/.1)**2);cor+=neb[...,None]*np.array([.9,.25,.5])*.5
img=np.stack([np.asarray(Image.fromarray(cor[...,k].astype(np.float32)).resize((W,H),Image.BICUBIC)) for k in range(3)],-1)
bb=np.asarray(Image.fromarray(b.astype(np.float32)).resize((W,H)))
e=np.asarray(Image.open(est).convert('RGB').resize((W,H))).astype(np.float32)/255;e=e**1.6;lin=np.sin(np.linspace(0,np.pi,H))[:,None];img+=e*(.20+.9*np.clip(bb,0,1))[...,None]*(lin**.5)[...,None]
# estrelas fortes, com cor e tamanho variados
N=2600;y=np.arccos(R.uniform(-1,1,N));x=R.uniform(0,W,N);m=np.minimum(R.pareto(1.5,N)*.14+.12,2.6);t=R.random(N);S=np.zeros_like(img)
for i in range(N):
    c=np.array([1,.80,.58]) if t[i]<.2 else np.array([.66,.79,1.]) if t[i]>.6 else np.ones(3);r=.55+.45*m[i]**.5;yy=y[i]/np.pi*H;fx=min(8,1/max(.08,np.sin(y[i])));q=int(np.ceil(r*3));qx=int(np.ceil(q*fx))
    Y,X=np.mgrid[int(yy)-q:int(yy)+q+1,int(x[i])-qx:int(x[i])+qx+1];g=np.exp(-(((Y-yy))**2+((X-x[i])/fx)**2)/(r*r))*m[i];S[np.clip(Y,0,H-1),X%W]+=g[...,None]*c
img+=S;Image.fromarray((np.clip(img,0,1)**(1/2.2)*255).astype(np.uint8)).save(out+'/ceu.jpg',quality=95)
# nuvens que emendam nas bordas: toro 4D aproximado com ruído periódico
n=1024;s=np.zeros((n,n),np.float32);a=1;f=4;tot=0
for i in range(8):
    g=R.random((f,f)).astype(np.float32);Y,X=np.mgrid[0:n,0:n]*f/n;u=lambda v:np.floor(v)+(v%1)**2*(3-2*(v%1));s+=a*map_coordinates(g,[u(Y),u(X)],order=1,mode='grid-wrap');tot+=a;a*=.55;f*=2
s/=tot;s=(s-s.min())/(s.max()-s.min());Image.fromarray((s*255).astype(np.uint8)).save(out+'/nuvens.png')
L=np.asarray(Image.open(lua).convert('L')).astype(np.float32);ys,xs=np.where(gaussian_filter(L,3)>14);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();z=max(x1-x0,y1-y0);cx,cy=(x0+x1)//2,(y0+y1)//2;q=z//2+4;Image.fromarray(L[max(0,cy-q):cy+q,max(0,cx-q):cx+q].astype(np.uint8)).resize((640,640),Image.LANCZOS).save(out+'/lua.png')
