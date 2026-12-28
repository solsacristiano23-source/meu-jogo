"""Junta os gritos gravados num só, guarda a abertura da boca no json do episódio e separa o "Não!".
uso: grito.py grito.wav ep.json pastaVozes inicioNao fimNao"""
import sys,json,re,subprocess,numpy as np
SR=48000;src,ep,out=sys.argv[1:4];na,nb=map(float,sys.argv[4:6]);x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
def grava(y,n):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',f'{out}/{n}.mp3'],input=y.astype('<f4').tobytes(),check=True)
def env(y):
    n=SR//30;v=np.array([np.sqrt((y[i:i+n]**2).mean()) for i in range(0,len(y),n)]);v=np.clip(v/np.percentile(v,85),0,1);return [round(float(q),2) for q in np.convolve(np.pad(v,1,mode='edge'),[.25,.5,.25],'valid')]
h=480;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);on=e>.04*np.percentile(e,98);P=[];i=0
while i<len(on):
    if on[i]:
        j=i
        while j<len(on) and on[j:j+12].any():j+=1
        if j-i>=15:
            p=x[max(0,i-2)*h:(j+6)*h].copy();k=int(.03*SR);p[-k:]*=np.linspace(1,0,k);P+=[p,np.zeros(int(.14*SR),np.float32)]
        i=j
    i+=1
y=np.concatenate(P);grava(y,'grito');z=x[int(na*SR):int(nb*SR)].copy();k=int(.05*SR);z[-k:]*=np.linspace(1,0,k);grava(z,'nao')
d=json.load(open(ep));d['grito']=env(y);d['nao']=env(z);s=json.dumps(d,ensure_ascii=False,indent=1)
s=re.sub(r'"(grito|nao)": \[[^\]]*\]',lambda m:re.sub(r'\s+','',m[0]).replace(':',': '),s);open(ep,'w').write(s);print(len(y)/SR,len(z)/SR)
