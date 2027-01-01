"""Trilha do ep07: UM trecho contínuo da música do usuário, sem repetir nem pular nada; a explosão dela cai quando o Grok abre a porta.
uso: arranjo_festa.py musica tempo.json saida.wav"""
import sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import uniform_filter1d
SR=48000;mus,tj,out=sys.argv[1:4];T=json.load(open(tj));N=int((T['dur']+.02)*SR);EXP=96.464
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mus,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
E=next(e['t'] for e in T['ev'] if e['tipo']=='edit')-.02;i=int(round((EXP-E)*SR));x=m[i:i+N];x=np.pad(x,((0,N-len(x)),(0,0)));print('trecho',round(i/SR,2),'a',round((i+N)/SR,2),'vira em',round(E,2))
e=np.maximum(np.sqrt(uniform_filter1d((x**2).mean(1),int(4*SR),mode='nearest')),.012);x=x/e[:,None]**.65;x-=.45*sosfiltfilt(butter(1,[350,3500],'band',fs=SR,output='sos'),x,axis=0);x*=.036/np.sqrt((x**2).mean())
k=int(.25*SR);x[:k]*=np.linspace(0,1,k)[:,None];k=int(1.6*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**1.4
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le',out],input=x.astype('<f4').tobytes(),check=True)
