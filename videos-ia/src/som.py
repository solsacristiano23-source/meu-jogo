"""Trilha e efeitos originais (sintetizados) + vozes. uso: som.py ep.json pastaVoz tempo.json saida.wav"""
import json,sys,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
ep,voz,tempo,out=sys.argv[1:]; ep=json.load(open(ep)); T=json.load(open(tempo)); SR=48000
N=int(T['dur']*SR); rng=np.random.default_rng(7)
mk=lambda:np.zeros((N,2)); fala,mus,fx=mk(),mk(),mk()
def bota(d,s,t,g=1,pan=0):
    i=int(t*SR); s=s[:max(0,N-i)]
    if s.ndim==1: s=np.stack([s*(1-max(0,pan)),s*(1+min(0,pan))],1)
    d[i:i+len(s)]+=s*g
f=lambda x,lo,hi,o=2: sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
lp=lambda x,c,o=2: sosfilt(butter(o,c,'low',fs=SR,output='sos'),x)
eixo=lambda d:np.arange(int(d*SR))/SR
def tecla(m,d=2.6,v=1):   # piano macio
    t=eixo(d);h=440*2**((m-69)/12);s=sum(np.sin(2*np.pi*h*k*(1+.0004*k*k)*t+k)*np.exp(-t*(1.3+k*.9))/k**1.7 for k in range(1,7))
    return s*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.2)*v
def pizz(m,v=1):
    t=eixo(.45);h=440*2**((m-69)/12);return sum(np.sin(2*np.pi*h*k*t)*np.exp(-t*(9+k*5))/k for k in range(1,5))*np.minimum(1,t/.003)*v
imp=rng.normal(size=(int(1.8*SR),2))*np.exp(-eixo(1.8)*3.4)[:,None]; imp=np.stack([lp(imp[:,k],3800) for k in (0,1)],1); imp/=np.sqrt((imp**2).sum(0))
rev=lambda x:np.stack([fftconvolve(x[:,k],imp[:,k])[:len(x)] for k in (0,1)],1)
# ---- música: 96 bpm; calma com o apresentador, pizzicato cômico nas respostas ----
b=60/96; ac=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]]; esc=[69,72,74,76,79,81,84]
def onde(t): return next((c for c in T['cenas'] if c['t0']<=t<c['t1']),T['cenas'][-1])
for k in range(int(T['dur']/b)):
    t=k*b; c=onde(t); a=ac[(k//4)%4]
    if c.get('bum') and t>c['pavio']-.05: continue
    if c['quem'] in('HOST','FIM'):
        if k%4==0: [bota(mus,tecla(n-12*(i==0),3,.35),t+i*.02,1,(i-1)*.3) for i,n in enumerate(a)]
        if rng.random()<.6: bota(mus,tecla(int(rng.choice(esc)),2.4,.28),t,1,rng.uniform(-.4,.4))
    else:
        tr={'CHATGPT':3,'GEMINI':5,'GROK':-4,'DEEPSEEK':-2,'CLAUDE':0}[c['quem']]
        bota(mus,pizz((a[0] if k%2==0 else a[2]-12)-12+tr,.55),t,1,-.2)
        for h,p in((.5,.75),(0,.3)):
            if rng.random()<p: bota(mus,pizz(int(rng.choice([a[1],a[2],a[0]+12]))+12+tr,.3),t+h*b,1,.3)
mus=mus+rev(mus)*.5
# cala a música no pavio
g=np.ones(N); 
for c in T['cenas']:
    if c.get('bum'): i,j=int(c['pavio']*SR),int(min(c['bum']+1.1,c['t1'])*SR); g[i:j]=0
g=np.convolve(g,np.ones(4800)/4800,'same'); mus*=g[:,None]
# ---- ambiente: vento e pássaros ----
v=lp(rng.normal(size=N),420)*(.7+.3*np.sin(np.arange(N)/SR*.7)); bota(fx,v,0,.05)
t=1.
while t<T['dur']-4:
    p=rng.uniform(-.8,.8); h=rng.uniform(2600,4200)
    for i in range(rng.integers(2,5)):
        e=eixo(.09); bota(fx,np.sin(2*np.pi*(h*e+900*np.sin(e*70)/70))*np.sin(np.pi*e/.09)**2,t+i*.13,.018,p)
    t+=rng.uniform(1.6,4.5)
# ---- efeitos ----
def bum():
    t=eixo(2.6); n=rng.normal(size=len(t)); x=lp(n,900)*np.exp(-t*3.2)*2.6+lp(n,160,3)*np.exp(-t*1.7)*5+f(n,900,6000)*np.exp(-t*13)*1.1
    x+=np.sin(2*np.pi*(38*t+34*(1-np.exp(-t*9))/9))*np.exp(-t*2.6)*1.5; return np.tanh(x*1.3)
def passo(): t=eixo(.13); return f(rng.normal(size=len(t)),500,3200)*np.exp(-t*34)*np.minimum(1,t/.008)
for e in T['ev']:
    if e['tipo']=='pavio':
        t=eixo(e['fim']-e['t']); k=t/t[-1]; bota(fx,f(rng.normal(size=len(t)),2800,11000)*(.15+.85*k**1.3)*(1+.25*np.sin(2*np.pi*31*t)),e['t'],.55)
    elif e['tipo']=='bum':
        x=bum()
        if e['final']: x=np.concatenate([x[:int(.12*SR)],lp(x[int(.12*SR):],500)*.8])
        s=np.stack([x,np.roll(x,190)],1); bota(fx,s,e['t'],.8)
        if not e['final']:
            for _ in range(16): bota(fx,lp(rng.normal(size=4000),1400)*np.exp(-np.arange(4000)/600),e['t']+rng.uniform(.5,1.5),rng.uniform(.1,.35),rng.uniform(-.7,.7))
    elif e['tipo']=='chat':
        for i,h in enumerate((880,1318)): q=eixo(.3); bota(fx,np.sin(2*np.pi*h*q)*np.exp(-q*14)*np.minimum(1,q/.003),e['t']+i*.07,.16)
    elif e['tipo']=='corte' and e['t']>0:
        q=eixo(.38); bota(fx,f(rng.normal(size=len(q)),500,5000)*np.sin(np.pi*q/.38)**3,max(0,e['t']-.2),.32)
for c in T['cenas']:  # passos do creeper chegando
    if c.get('pavio') and c['quem']!='HOST':
        t=c['t0']+.3
        while t<c['pavio']-.3: k=(t-c['t0'])/(c['pavio']-c['t0']); bota(fx,passo(),t,.12+.2*k,.3); t+=.39
for c in T['cenas']:
    if 'fala' not in c: continue
    raw=subprocess.run(['ffmpeg','-v','error','-i',f"{voz}/{c['id']}.mp3",'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    s=np.frombuffer(raw,np.float32).astype(float); s=sosfilt(butter(2,80,'high',fs=SR,output='sos'),s); s/=np.sqrt(np.mean(s[np.abs(s)>.02]**2))
    if c.get('bum'):   # a explosão corta a fala
        m=int((c['bum']-c['fala'])*SR)+600; s=s[:m]; s[-600:]*=np.linspace(1,0,min(600,len(s)))
    bota(fala,np.tanh(s*.16*1.6)/1.6,c['fala'])
env=np.convolve(np.abs(fala[:,0]),np.ones(9600)/9600,'same'); duck=1-.45*np.clip(env/.05,0,1)
x=fala*1.25+rev(fala)*.035+mus*.15*duck[:,None]+fx*.42
x=np.tanh(x*1.1); x[-SR//2:]*=np.linspace(1,0,SR//2)[:,None]
wavfile.write(out,SR,(np.clip(x,-1,1)*32000).astype(np.int16))
rms=lambda y:round(20*np.log10(np.sqrt(np.mean(y**2))+1e-9),1); print('dB voz',rms(fala*1.25),'musica',rms(mus*.15*duck[:,None]),'efeitos',rms(fx*.42))
