"""Trilha própria: trap sombrio em ré menor com instrumentos GRAVADOS, presa à batida da edit. Cada personagem tem o seu arranjo.
uso: musica.py tempo.json pasta808 pastaOrquestra saida.wav
pasta808 = package/TR808WAV de @fluid-music/tr-808; pastaOrquestra = pasta com @minicut/music-samples-1 e -2 (VSCO-2-CE, CC0)"""
import sys,json,re,glob,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from functools import lru_cache
tj,G,O,out=sys.argv[1:5];T=json.load(open(tj));SR=48000;B=.5368;q=B/4;N=int((T['dur']+.1)*SR);R=np.random.default_rng(4)
V=next(e['t'] for e in T['ev'] if e['tipo']=='edit');F={o['id']:o['fala'] for o in T['ord']}
@lru_cache(None)
def abre(f,corte=.02):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);m=np.abs(x).max(1);i=int(np.argmax(m>corte*m.max()));return x[max(0,i-60):]/m.max()
def fl(x,f,tipo,o=2):return sosfilt(butter(o,f,tipo,fs=SR,output='sos'),x,axis=0)
def tom(x,r):
    i=np.arange(0,len(x)-1,r);return np.stack([np.interp(i,np.arange(len(x)),x[:,k]) for k in(0,1)],1)
NT={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def banco(padrao):
    d={}
    for f in sorted(glob.glob(f'{O}/**/{padrao}',recursive=True)):
        m=re.search(r'_([A-G]#?)(-?\d)_',f);k=NT[m[1]]+12*(int(m[2])+2) if m else 21+2*int(re.search(r'_(\d+)\.wav',f)[1]);d.setdefault(k,[]).append(f)
    assert d,padrao;return d
I={'piano':banco('Upright Piano/Player*_0[0-3]?.wav'),'spic':banco('spic_*_v2_*.wav'),'spicF':banco('spic_*_v1_*.wav'),'cello':banco('susvib_*_v1_*.wav'),'viol':banco('VlnEns*_v1.wav'),'trom':banco('tenortbn*_v2_*.wav'),'tuba':banco('Tuba3*_v2_*.wav'),'trompa':banco('MOHorn*_v2_*.wav')}
P={k:np.zeros((N+SR*6,2)) for k in('piano','cordas','spic','metal','baixo','bumbo','perc','prato')}
def poe(p,x,t,v=1,pan=0,solto=0):
    i=int((t+R.normal(0,solto))*SR)
    if i<0:x=x[-i:];i=0
    if i<N:x=x[:len(P[p])-i];P[p][i:i+len(x)]+=x*v*np.array([1-max(0,pan),1+min(0,pan)])
def nota(ins,m,d,sol=.12):
    b=I[ins];k=min(b,key=lambda a:(abs(a-m),a));L=b[k];x=abre(L[int(R.integers(len(L)))]);n=int((d+sol)*SR);x=tom(x[:int(n*2**((m-k)/12))+4],2**((m-k)/12))[:n].copy();s=int(sol*SR);
    if len(x)>s:x[-s:]*=np.linspace(1,0,s)[:,None]**1.5
    return x
def toca(p,ins,m,t,d,v=1,pan=0,solto=.007,sol=.12,adi=0):poe(p,nota(ins,m,d,sol),t-adi,v*R.uniform(.86,1.1),pan,solto)
g8=lambda f:abre(f'{G}/{f}.WAV')
kick=np.tanh(g8('BD/BD5025')[:int(.38*SR)]*2.4);kick=kick*np.linspace(1,0,len(kick))[:,None]**.7;clap,caixa,hat,oh,prato=g8('CP/CP')[:SR//2],g8('SD/SD5075')[:SR//3],g8('CH/CH'),g8('OH/OH25')[:int(.24*SR)],g8('CY/CY5075')
bd=[abre(f) for f in sorted(glob.glob(f'{O}/**/bdrum_fff_*.wav',recursive=True))]
def g808(m,d,suj,de=None):
    n=int(d*SR);t=np.arange(n)/SR;h=lambda m:440*2**((m-69)/12);f=np.full(n,h(m))
    if de:f=h(de)+(h(m)-h(de))*np.clip((t-.04)/.10,0,1)
    x=np.sin(2*np.pi*np.cumsum(f*(1+1.2*np.exp(-t*60)))/SR)*np.exp(-t*1.3);x=np.tanh(x*suj)+.35*fl(np.tanh(fl(x,120,'high')*suj*2),2500,'low');return (x*np.minimum(1,np.arange(n,0,-1)/1500)*np.minimum(1,np.arange(n)/90))[:,None]*np.ones(2)
# tema de 8 compassos: (tempo em semicolcheias, nota, duração)
TEMA=[[(0,62,3),(3,65,3),(6,69,3),(9,70,2),(11,69,3),(14,65,2)],[(0,65,3),(3,62,3),(6,70,4),(10,69,2),(12,65,4)],[(0,67,3),(3,70,3),(6,74,5),(11,72,1),(12,70,2),(14,67,2)],[(0,69,4),(4,73,2),(6,76,4),(10,74,2),(12,73,4)],
 [(0,74,6),(6,77,2),(8,76,3),(11,74,3),(14,69,2)],[(0,70,6),(6,74,3),(9,72,1),(10,70,6)],[(0,67,4),(4,70,3),(7,69,1),(8,67,4),(13,64,1),(14,65,2)],[(0,64,6),(8,61,8)]]
HARM=[(38,(50,57,65)),(34,(46,53,62)),(31,(43,55,62)),(33,(45,52,61))]
sw=lambda i:i*q+(.018 if i%2 else 0)   # balanço: a semicolcheia fraca atrasa
def quem(t):
    r='n'
    for k in 'gdmck':
        if t>=F[k]-B*1.2:r=k
    return r
ant=None
for c in range(-int(V/B/4)-1,5):
    t=V+c*4*B;w='E' if c>=0 else quem(t);r,ac=HARM[c%4];tm=TEMA[c%8];fim=c==-1;viradaS=not fim and c<0 and quem(t+4*B)!=w;lim=12 if fim else 16
    # piano: acorde arpejado de leve + tema
    if w!='E':
        for k,m in enumerate(ac):toca('piano','piano',m,t+k*.016,3.6*B,.42 if w in'nc' else .30,-.2)
        if w=='g':[toca('piano','piano',ac[1+(i//4)%2],t+sw(i),.25,.30,-.2) for i in(4,8,12)]
    if w!='n' or c%2:
        for i,m,d in tm:
            if i>=lim or(w in'gm' and R.random()<.12):continue
            if w in 'ngck':toca('piano','piano',m+(12 if w=='g' else 0),t+sw(i),d*q+.35,{'n':.5,'g':.50,'c':.62,'k':.55}[w],.15,sol=.3)
            if w=='d':toca('piano','piano',m+12,t+sw(i),.5,.52,.2,sol=.3);toca('spic','spic',m-12,t+sw(i),.3,.35,-.3)
            if w=='m':toca('cordas','viol',m+12,t+sw(i),d*q,.40,.25,adi=.05);toca('piano','piano',m+12,t+sw(i),.4,.35,-.1)
            if w=='E':toca('metal','trom',m-12,t+sw(i),d*q,.75,-.15,.004,adi=.02);toca('metal','trompa',m,t+sw(i),d*q,.55,.2,.004,adi=.03);toca('piano','piano',m+12,t+sw(i),.6,.6,.1,.003,sol=.3)
    # cordas longas e curtas
    if w in 'nckE':[toca('cordas','cello',m,t,4*B,.34 if w!='E' else .45,p,adi=.07,sol=.5) for m,p in zip(ac,(-.3,0,.3))]
    if w in 'kE':[toca('cordas','viol',m+12,t,4*B,.22,p,adi=.07,sol=.5) for m,p in zip(ac[1:],(-.4,.4))]
    if w in 'dkE':
        pd={'d':(0,3,6,10,12),'k':(0,2,3,6,8,10,11,14),'E':range(16)}[w]
        for i in pd:
            if i<lim:toca('spic','spic',r+12+(12 if i%8 in(3,6) else 0),t+sw(i),.22,(.75 if i%4==0 else .48),-.25,.005);w=='E' and toca('spic','spicF',ac[1]+12*(i%4==2),t+sw(i),.2,.42,.35,.005)
    if w=='k':[toca('metal','trom',m,t+sw(i),d*q,.50,-.1,.005,adi=.03) for i,m,d in((0,r,5),(6,r+12,2),(10,r,5)) if i<lim and m>33];toca('metal','tuba',r,t,3*B,.55,.1,adi=.03,sol=.3)
    if w=='E':toca('metal','tuba',r,t,3.5*B,.7,.1,adi=.03,sol=.3)
    # bateria: meio tempo nas falas, cheia no Grok e na edit
    K={'n':(),'g':(0,7,10),'d':(0,3,10),'m':(0,6,8,14),'c':(0,),'k':(0,3,6,10,11) if c%2 else (0,6,10),'E':(0,3,6,8,11,14) if c%2 else (0,3,6,10,12)}[w]
    for i in K:
        if i<lim:poe('bumbo',kick,t+sw(i),R.uniform(.85,1),0,.003);poe('baixo',g808(r if r>=33 else r+12,min(4.5,lim-i)*q,{'k':2.6,'E':4.5}.get(w,1.6),r+12 if i==10 else None),t+sw(i),{'k':.8,'E':.95}.get(w,.6))
    if w not in 'nc' and not fim:
        poe('perc',clap,t+sw(8),.62,.05,.004);poe('perc',caixa,t+sw(8),.45,-.05,.003)
        if w=='E':poe('perc',caixa,t+sw(4),.3);poe('perc',clap,t+sw(12),.4)
        if c%4==3:poe('perc',caixa,t+sw(15),.28)
    if w=='c':poe('perc',g8('RS/RS'),t+sw(8),.35,.2)
    if w!='n':
        i=0
        while i<lim:
            v={'c':.16}.get(w,.30)*(1 if i%4==0 else .7)*R.uniform(.7,1.15)
            if w in'mkE' and i in(6,14) and R.random()<.5:[poe('perc',hat,t+(i+j/3)*q,v*(.6+.2*j),.3) for j in range(6)]
            elif i%2==0 or(w in'kE' and R.random()<.3):poe('perc',hat,t+sw(i),v,.3,.004)
            i+=1 if w in'kE' else 2
        if w in'mkE' and not fim:poe('perc',oh*np.linspace(1,0,len(oh))[:,None],t+sw(10),.22,-.3)
    if w!=ant and c>-40:poe('prato',prato,t,.22 if w not in'kE' else .55);w in'kE' and poe('bumbo',bd[0],t,.9)
    if w=='E' and c==2:poe('bumbo',bd[-1],t,.7);poe('prato',prato,t,.4)
    if viradaS and w!='n':[poe('perc',caixa,t+sw(i),.18+.07*k) for k,i in enumerate((12,13,14,15))]
    ant=w
# respiro antes da edit: tudo para e a caixa puxa; metais crescem
rv=prato[:int(B*SR)][::-1]*np.linspace(0,1,int(B*SR))[:,None]**2;poe('prato',rv,V-B,1.0);[poe('perc',caixa,V-B+i*B/6,.2+.09*i) for i in range(6)]
# entrada do Grok: um golpe grave logo no começo da fala, na batida
gk=V-round((V-F['k'])/B)*B;poe('bumbo',bd[-1],gk,.8);toca('metal','tuba',38,gk,2*B,.7,sol=.4)
# mistura: fita velha no piano (afinação que balança), bumbo abre espaço, sala, cola
n=len(P['piano']);t=np.arange(n);w_=SR*(.0016*np.sin(2*np.pi*.55*t/SR)+.00022*np.sin(2*np.pi*5.1*t/SR));P['piano']=np.stack([np.interp(t+w_,t,P['piano'][:,k]) for k in(0,1)],1);P['piano']=fl(np.tanh(P['piano']*1.5),6500,'low')
e=np.abs(P['bumbo']).max(1);e=np.maximum.reduceat(e,np.arange(0,n,480));a=0
for i,v in enumerate(e):a=max(v,a*.88);e[i]=a
dk=(1-.5*np.clip(np.interp(t,np.arange(len(e))*480,e),0,1))[:,None]
nv=lambda k:P[k]/np.sqrt((P[k][np.abs(P[k]).max(1)>.01]**2).mean())
ir=R.standard_normal((int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR*3.8)[:,None];ir=fl(fl(ir,5500,'low'),250,'high');ir/=np.sqrt((ir**2).sum(0))
env=nv('piano')*.5+nv('cordas')*.6+nv('spic')*.45+nv('metal')*.5+nv('perc')*.12;sala=np.stack([fftconvolve(env[:,k],ir[:,k])[:n] for k in(0,1)],1)
X=nv('piano')*.62*(.6+.4*dk)+fl(nv('cordas'),160,'high')*.42*dk+fl(nv('spic'),90,'high')*.50*dk+nv('metal')*.62*dk+fl(nv('baixo'),32,'high')*.58*dk+nv('bumbo')*.62+nv('perc')*.36+nv('prato')*.16+sala*.42
X=X[:N];X=X+.7*fl(X,2200,'high',1);X/=np.sqrt((X**2).mean());X=np.tanh(X*.42);X/=np.abs(X).max()/.9
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((X*32767).astype('<i2').tobytes());w.close();print('edit',V,'grok',gk,[(k,round(float(np.abs(v).max()),1)) for k,v in P.items()])
