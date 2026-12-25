"""Música própria (phonk pesado, ré menor), presa à batida da edit. uso: musica.py tempo.json pasta808 saida.wav
pasta808 = package/TR808WAV do pacote npm @fluid-music/tr-808 (gravações gratuitas de Michael Fischer)"""
import sys,json,subprocess,wave,numpy as np
from scipy.signal import butter,sosfiltfilt,sosfilt,fftconvolve
tj,G,out=sys.argv[1:4];T=json.load(open(tj));SR=48000;B=.5368;N=int((T['dur']+.1)*SR);R=np.random.default_rng(11)
V=next(e['t'] for e in T['ev'] if e['tipo']=='edit');gk=next(o['fala'] for o in T['ord'] if o['id']=='k');n1=next(o['fala'] for o in T['ord'] if o['id']=='g')
def abre(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{G}/{f}.WAV','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);i=int(np.argmax(np.abs(x)>.02*np.abs(x).max()));return x[max(0,i-20):]/np.abs(x).max()
def fl(x,f,tipo,o=2):return sosfilt(butter(o,f,tipo,fs=SR,output='sos'),x)
def tom(x,r):return np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
kick,clap,hat,oh,cow,snare,cy=[abre(f) for f in('BD/BD5025','CP/CP','CH/CH','OH/OH25','CB/CB','SD/SD5075','CY/CY5075')]
kick=np.tanh(tom(kick,1.12)*3.2)*np.exp(-np.arange(len(tom(kick,1.12)))/SR*5.5);clap=np.tanh((clap[:SR//2]+.5*np.pad(snare,(0,SR))[:SR//2])*1.6)
_e=np.abs(np.fft.rfft(cow*np.hanning(len(cow)),1<<18));_f=np.fft.rfftfreq(1<<18,1/SR);_m=(_f>450)&(_f<650);F0=_f[_m][np.argmax(_e[_m])];print('sino',round(F0,1))
def pista():return np.zeros(N+SR*4)
P={k:pista() for k in('kick','perc','hat','cow','baixo','pad','sobe')}
def poe(k,x,t,v=1):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    if i<N:x=x[:len(P[k])-i];P[k][i:i+len(x)]+=x*v
hz=lambda m:440*2**((m-69)/12)
def sino(m,d,v=1):
    x=tom(cow,hz(m)/F0);L=min(len(x),int(d*SR));return np.tanh(x[:L]*2.2)*np.exp(-np.arange(L)/SR*3.2)*np.minimum(1,np.arange(L,0,-1)/400)
def baixo(m,d,suj=3.5,de=None):
    n=int(d*SR);t=np.arange(n)/SR;f=np.full(n,hz(m));
    if de:f=hz(m)+(hz(de)-hz(m))*np.exp(-t*16)
    f=f*(1+1.6*np.exp(-t*55));p=2*np.pi*np.cumsum(f)/SR;x=np.sin(p)+.25*np.sin(2*p);x=np.tanh(x*suj);x=x+.55*fl(np.tanh(fl(x,180,'high')*6),4200,'low');return x*np.exp(-t*1.1)*np.minimum(1,np.arange(n,0,-1)/900)
def acorde(ms,d):
    n=int(d*SR);t=np.arange(n)/SR;x=sum(((t*hz(m)*q+R.random())%1)*2-1 for m in ms for q in(.995,1,1.006));return fl(fl(x,850,'low'),140,'high')*np.sin(np.pi*np.clip(np.arange(n)/n,0,1))**.5*.12
# compassos de 4 tempos contados a partir da edit; (raiz do baixo, acorde)
H=[(38,(50,53,57)),(38,(50,53,57)),(34,(46,53,58)),(36,(48,52,55))]
M1=[(0,74),(3,74),(6,77),(8,74),(11,69),(14,72)];M2=[(0,74),(3,74),(6,77),(8,81),(10,79),(12,77),(14,75)];M3=[(0,70),(3,70),(6,74),(8,77),(11,74),(14,70)];M4=[(0,76),(3,76),(6,74),(8,76),(10,79),(12,76),(14,72)];MEL=[M1,M2,M3,M4]
q=B/4
for c in range(-int(V/B/4)-1,5):
    t0=V+c*4*B;r,ac=H[c%4];fase='edit' if c>=0 else 'grok' if t0>gk-.1 else 'fala' if t0>n1-B*2 else 'intro';pre=c==-1
    poe('pad',acorde(ac,4.3*B),t0,{'edit':.7,'grok':1,'fala':.9,'intro':1.3}[fase])
    if fase=='intro':
        poe('baixo',baixo(r,3*B,2),t0,.55);[poe('hat',hat,t0+i*B,.25) for i in range(4)];[poe('cow',sino(m-12,.5),t0+i*q,.30) for i,m in MEL[c%4][:3]];continue
    K={'fala':[0,4,8,12],'grok':[0,4,8,12,14],'edit':[0,4,8,12] if c%2==0 else [0,4,8,10,12,14]}[fase]
    for i in K:
        if not(pre and i>=12):poe('kick',kick,t0+i*q,1 if i%4==0 else .85)
    for i in(4,12):
        if not(pre and i>=12):poe('perc',clap,t0+i*q,.62)
    for i in range(16):
        if pre and i>=12:break
        if i%2==0 or(fase!='fala' and R.random()<.45):poe('hat',hat,t0+i*q,(.42 if i%4==2 else .26)*R.uniform(.85,1.1))
    if fase!='fala':[poe('hat',oh[:int(.22*SR)]*np.linspace(1,0,int(.22*SR)),t0+i*q,.30) for i in((2,6,10) if pre else(2,6,10,14))]
    if c%4==3 and not pre:[poe('hat',hat,t0+(14+i/3)*q,.2+.05*i) for i in range(6)]
    for i,d,dm in({'fala':[(2,2,0),(6,2,0),(10,2,0),(14,2,0)],'grok':[(2,2,0),(3,1,0),(6,2,12),(10,2,0),(11,1,0),(14,2,0)],'edit':[(2,2,0),(6,2,0),(8,2,12),(10,2,0),(12,1.5,7),(14,2,0)]}[fase]):
        if not(pre and i>=12):poe('baixo',baixo(r+dm,min(d,12-i if pre else 16)*q,{'fala':2.6,'grok':5,'edit':8}[fase],r+dm+(5 if i==10 else 0) or None),t0+i*q,{'fala':.62,'grok':.72,'edit':.80}[fase])
    if fase!='fala' or c%2==0:
        for i,m in MEL[c%4]:
            if not(pre and i>=12):poe('cow',sino(m,.55),t0+i*q,{'fala':.13,'grok':.30,'edit':.50}[fase]);fase=='edit' and poe('cow',sino(m-12,.5),t0+i*q,.35)
# subida invertida no tempo mudo antes da edit, e pratos nas entradas
rv=cy[:int(1.0*B*SR)][::-1]*np.linspace(0,1,int(1.0*B*SR))**2;poe('sobe',rv,V-B,1.1)
for t in(V-round((V-gk)/B)*B,V,V+8*B):poe('sobe',cy,t,.55);poe('kick',kick,t,.6)
for i in range(4):poe('perc',clap,V-B+i*q,.25+.12*i)
# bumbo abre espaço no baixo; eco e sala no sino; tudo aquecido junto
env=np.abs(P['kick']);env=np.maximum.reduceat(env,np.arange(0,len(env),480));e=np.zeros(len(env));a=0
for i,v in enumerate(env):a=max(v,a*.90);e[i]=a
duck=1-.65*np.clip(np.interp(np.arange(len(P['kick'])),np.arange(len(e))*480,e),0,1)
ir=R.standard_normal((int(1.5*SR),2))*np.exp(-np.arange(int(1.5*SR))/SR*4.2)[:,None];ir/=np.sqrt((ir**2).sum(0))
c=fl(P['cow'],320,'high');eco=np.zeros_like(c);[eco.__setitem__(slice(int(k*3*q*SR),None),eco[int(k*3*q*SR):]+c[:-int(k*3*q*SR)]*.32**k) for k in(1,2)]
sala=np.stack([fftconvolve(c*.5+P['pad']*.6+P['perc']*.25,ir[:,k])[:len(c)] for k in(0,1)],1)
c=np.tanh(c*1.8)*1.1;ag=lambda x,g:x+g*fl(x,1500,'high',1)
seco=ag(P['kick'],1.2)*.80+ag(P['perc'],.8)*.75+ag(fl(P['baixo'],38,'high'),.6)*duck*.50+(P['pad']*1.3+ag(c,.7)*.85)*(.55+.45*duck)
X=seco[:,None]+np.stack([P['hat']*.85+eco*.5,P['hat']*.70+eco*.3],1)+sala*.33+np.stack([P['sobe']]*2,1)*.4
X=np.tanh(X[:N]*1.35);X/=np.abs(X).max()/.9
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((X*32767).astype('<i2').tobytes());w.close();print('edit em',V,'dur',N/SR)
