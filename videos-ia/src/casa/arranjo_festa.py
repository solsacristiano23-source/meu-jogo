"""Trilha do ep07: a música do usuário. A parte calma fica embaixo da festa vazia e a explosão cai quando o Grok abre a porta; o fim da música fecha o vídeo.
uso: arranjo_festa.py musica tempo.json saida.wav"""
import sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import uniform_filter1d
SR=48000;mus,tj,out=sys.argv[1:4];T=json.load(open(tj));N=int((T['dur']+.02)*SR);C=4*60/70;EXP=96.464;CALMO=EXP-6*C;FIM=139.0
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mus,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
E=next(e['t'] for e in T['ev'] if e['tipo']=='edit')-.02;P=[]   # (segundo da música, segundo do vídeo)
P.append((EXP-4*C,E-4*C));t=E-4*C
while t>0:t-=2*C;P.insert(0,(CALMO,t))    # os dois compassos só de instrumento se repetem até o começo
n=round((FIM-EXP-(T['dur']-E-.9))/C)        # pula compassos inteiros para a música terminar junto com o vídeo
def som(a,b):a,b=int(round(a*SR)),int(round(b*SR));return m[a:b]
corte=min(range(2,6),key=lambda k:-float((lambda A,B:(A*B).sum()/np.sqrt((A**2).sum()*(B**2).sum()))(*[np.log1p(np.abs(np.fft.rfft(som(EXP+j*C-.5,EXP+j*C+.3)[:38000].mean(1)))[:3000]) for j in(k,k+n)])))
P+=[(EXP+(corte+n)*C,E+corte*C)];x=np.zeros((N+SR,2));xf=.03
for i,(a,v) in enumerate(P):
    fim=P[i+1][1] if i+1<len(P) else T['dur'];y=som(a-xf,a+fim-v+xf).copy();k=int(2*xf*SR)
    if i:y[:k]*=np.sin(np.linspace(0,np.pi/2,k))[:,None]
    y[-k:]*=np.cos(np.linspace(0,np.pi/2,k))[:,None];j=int(round((v-xf)*SR))
    if j<0:y=y[-j:];j=0
    y=y[:len(x)-j];x[j:j+len(y)]+=y
x=x[:N];print('vira em',round(E,2),'trechos',[(round(a,2),round(v,2)) for a,v in P],'pula',n,'compassos em',corte)
# volume fixo: parte calma e parte forte com quase o mesmo peso; espaço para a voz
e=np.sqrt(uniform_filter1d((x**2).mean(1),int(3*SR),mode='nearest'));iv=int(E*SR);e[:iv]=np.sqrt(uniform_filter1d((x[:iv]**2).mean(1),int(4*SR),mode='nearest'));e[iv:]=np.sqrt(uniform_filter1d((x[iv:]**2).mean(1),int(4*SR),mode='nearest'));e=np.maximum(e,.012)
q=x/e[:,None]**.85;s=.45*sosfiltfilt(butter(1,[350,3500],'band',fs=SR,output='sos'),q,axis=0);q-=s;q[:iv]*=.030/np.sqrt((q[:iv]**2).mean());q[iv:]*=.040/np.sqrt((q[iv:]**2).mean())
k=int(.25*SR);q[:k]*=np.linspace(0,1,k)[:,None];k=int(.5*SR);q[-k:]*=np.linspace(1,0,k)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le',out],input=q.astype('<f4').tobytes(),check=True)
