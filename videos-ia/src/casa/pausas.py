"""Aperta ou abre as pausas de uma fala já gravada, sem mexer na voz. uso: pausas.py entrada/x saida/x '{"índice da palavra": pausa antes dela}' [ritmo]
Pausas sem número: as de fim de frase caem para no máximo .26 s."""
import sys,json,subprocess,numpy as np
SR=48000;a,b=sys.argv[1:3];alvo={int(k):v for k,v in json.loads(sys.argv[3]).items()};r=float(sys.argv[4]) if len(sys.argv)>4 else 1
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',a+'.mp3','-ac','1','-ar',str(SR),'-af',f'atempo={r}','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy();W=[[p/r,d/r,s] for p,d,s in json.load(open(a+'.json'))]
q=SR//200;e=np.sqrt(np.convolve(x**2,np.ones(4*q)/(4*q),'same'))[::q];lim=.03*np.percentile(e,97);mudo=e<lim
V=[];i=0
while i<len(mudo):   # trechos mudos
    if mudo[i]:
        j=i
        while j<len(mudo) and mudo[j]:j+=1
        if j-i>=16:V.append((i/200,j/200))
        i=j
    else:i+=1
C=[]  # (início, fim, palavra que vem depois)
for s,f in V:
    if s<.02 or f>len(x)/SR-.02 or f-s<.15:continue
    k=min(range(1,len(W)),key=lambda n:abs(W[n][0]-f));C.append([s,f,k])
print(a[-1],'mudos',[(round(s,2),round(f,2),W[k][2]) for s,f,k in C])
out=[];ant=0;M=[(0,0)];T=0;fd=int(.012*SR)
ini=next((f for s,f in V if s<.02),0);fim=next((s for s,f in V if f>len(x)/SR-.02),len(x)/SR);ant=max(0,ini-.03)
M=[(ant,0)]
for s,f,k in C:
    p=f-s;maior=p>=max(g-h for h,g,j in C if j==k);n=alvo.get(k,min(p,.26)) if maior else min(p,.12)
    c0,c1=s+min(.05,p/3),f-min(.05,p/3);y=x[int(ant*SR):int(c0*SR)].copy();g=max(.0,n-(c0-s)-(f-c1));y[-fd:]*=np.linspace(1,0,fd);
    if out:y[:fd]*=np.linspace(0,1,fd)
    out.append(y);T+=len(y)/SR;M.append((c0,T));out.append(np.zeros(int(g*SR),np.float32));T+=int(g*SR)/SR;M.append((c1,T));ant=c1
y=x[int(ant*SR):int(min(len(x)/SR,fim+.12)*SR)].copy();y[:fd]*=np.linspace(0,1,fd);y[-fd:]*=np.linspace(1,0,fd);out.append(y);T+=len(y)/SR;M.append((ant+len(y)/SR,T))
m=lambda t:float(np.interp(t,[u for u,_ in M],[v for _,v in M]));Z={k:max((f-s,f) for s,f,j in C if j==k)[1] for _,_,k in C};R=[]
for i,(p,d,s) in enumerate(W):   # palavra depois de pausa começa exatamente onde o som volta
    u=m(Z.get(i,p)-.01) if i in Z else m(p);v=m(p+d);R.append([round(u,3),round(max(.05,min(v,T)-u),3),s])
for i in range(len(R)-1):R[i][1]=round(max(.05,min(R[i][1],R[i+1][0]-R[i][0])),3)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',b+'.mp3'],input=np.concatenate(out).tobytes(),check=True);json.dump(R,open(b+'.json','w'),ensure_ascii=False)
print('  ',round(len(x)/SR,2),'->',round(T,2),' '.join(f'{p:.2f}{s}' for p,_,s in R))
