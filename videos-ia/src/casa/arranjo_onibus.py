"""Trilha do ep06: um trecho só da música do usuário, volume fixo; a virada dela (94 s) cai em "Esse é o meu filho!".
uso: arranjo_onibus.py musica tempo.json saida.wav"""
import sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import uniform_filter1d
SR=48000;mus,tj,out=sys.argv[1:4];T=json.load(open(tj));N=int((T['dur']+.02)*SR)
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mus,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
g=np.sqrt(uniform_filter1d((m**2).mean(1),int(.25*SR)))[::480];a=int(90*100);V=(a+int(np.argmax(g[a+25:a+800]-g[a:a+775]))+12)/100
E=next(e['t'] for e in T['ev'] if e['tipo']=='edit');i=int((V-E)*SR);x=m[i:i+N];x=np.pad(x,((0,N-len(x)),(0,0)));print('virada',V,'cai em',round(E,2),'começa em',round(i/SR,2))
e=np.sqrt(uniform_filter1d((x**2).mean(1),int(4*SR),mode='nearest'));x=x/np.maximum(e,.03)[:,None]**.8;x-=.45*sosfiltfilt(butter(1,[350,3500],'band',fs=SR,output='sos'),x,axis=0);x*=.034/np.sqrt((x**2).mean());k=int(.3*SR);x[:k]*=np.linspace(0,1,k)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le',out],input=x.astype('<f4').tobytes(),check=True)
