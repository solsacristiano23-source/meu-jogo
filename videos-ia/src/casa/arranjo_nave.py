"""Trilha do ep04: a música do usuário, sem mexer nela, só escolhendo os trechos.
A primeira explosão cai na edit do Grok, a música para seca, e a segunda explosão cai na edit da Gemini.
uso: arranjo_nave.py musica tempo.json saida.wav   (batida .5368 s; explosões em 34,36 e 103,07 s)"""
import sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import uniform_filter1d
SR=48000;B=.5368;D1,D2=34.36,103.07;mus,tj,out=sys.argv[1:4];T=json.load(open(tj));O={o['id']:o for o in T['ord']};N=int((T['dur']+.02)*SR)
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mus,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
E1=O['k']['fim']+.15;E0=next(e['t'] for e in T['ev'] if e['tipo']=='edit');volta=O['i']['fala']+1.75
def acha(d):  # instante exato do ataque do grave, a menos de 80 ms do previsto
    x=np.abs(m[int((d-.08)*SR):int((d+.08)*SR)].mean(1));e=uniform_filter1d(x,96);return d-.08+int(np.argmax(np.diff(e[::48])))*48/SR
d1,d2=acha(D1),acha(D2);print('explosões',round(d1,3),round(d2,3),'edits',round(E1,3),round(E0,3))
def pega(a,b,ref,em):i=int(round((ref+a-em)*SR));n=int((b-a)*SR);x=np.zeros((n,2));p=m[max(0,i):i+n];k=max(0,-i);x[k:k+len(p)]=p[:n-k];return x
def fundo(x,alvo=.034):
    e=np.sqrt(uniform_filter1d((x**2).mean(1),int(5*SR),mode='nearest'));x=x/np.maximum(e,.03)[:,None]**.6;x-=.45*sosfiltfilt(butter(1,[350,3500],'band',fs=SR,output='sos'),x,axis=0);return x/np.sqrt((x**2).mean())*alvo
forte=lambda x,a:x/np.sqrt((x**2).mean())*a
def rampa(x,a,b):
    a,b=int(a*SR),int(b*SR);x=x.copy();x[:a]*=np.linspace(0,1,a)[:,None]
    if b:x[-b:]*=np.linspace(1,0,b)[:,None]
    return x
M=np.zeros((N,2));poe=lambda x,t:M.__setitem__(slice(int(t*SR),int(t*SR)+len(x)),x[:N-int(t*SR)])
poe(rampa(fundo(pega(0,E1,d1,E1)),.5,.004),0);poe(rampa(forte(pega(E1,E1+10*B,d1,E1),.14),.002,.012),E1)
poe(rampa(fundo(pega(volta,E0,d2,E0)),.5,.004),volta);poe(rampa(forte(pega(E0,N/SR,d2,E0),.155),.002,.05),E0)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le',out],input=M.astype('<f4').tobytes(),check=True)
