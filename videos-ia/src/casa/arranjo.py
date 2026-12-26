"""Arruma a música do usuário para o vídeo: começo em volta (cortado no compasso), silêncio total na virada e a melhor parte na edit.
uso: arranjo.py musica tempo.json saida.wav silencio(id da fala que é dita no silêncio) compasso inicio explosao"""
import sys,json,subprocess,wave,numpy as np
mus,tj,out,cala=sys.argv[1:5];BAR,INI,EXP=map(float,sys.argv[5:8]);SR=48000;T=json.load(open(tj))
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mus,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
corte=next(o['t0'] for o in T['ord'] if o['id']==cala)-.02;vira=next(e['t'] for e in T['ev'] if e['tipo']=='edit');N=int((T['dur']+.1)*SR);y=np.zeros((N,2),np.float32);X=int(.012*SR)
def poe(t,ini,dur):   # emenda de 12 ms em cima do compasso, sem buraco nem estalo
    a=int(ini*SR)-X;b=int((ini+dur)*SR);j=int(t*SR)-X;s=m[max(a,0):b].copy();j+=max(0,a)-a;s[:X]*=np.linspace(0,1,X)[:,None];s[-X:]*=np.linspace(1,0,X)[:,None]
    if j<0:s=s[-j:];j=0
    s=s[:N-j];y[j:j+len(s)]+=s
n=int(np.ceil(corte/BAR));blocos=[]
while len(blocos)<n:blocos+=[0,1,2,3] if len(blocos)<8 else [4,5,6,7]   # calmo duas vezes, depois a parte com ritmo até o corte
for i,b in enumerate(blocos[:n]):poe(i*BAR,INI+b*BAR,BAR)
k=int(corte*SR);y[k-X:k]*=np.linspace(1,0,X)[:,None];y[k:]=0
j=int(vira*SR);s=m[int(EXP*SR):][:N-j];y[j:j+len(s)]=s
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close();print('corte',corte,'explosão',vira,'fim',T['dur'])
