"""Trilha original do ep07, tocada com notas gravadas de piano, violoncelo e violinos (VSCO-2-CE, CC0). Começa só no piano, triste;
quando o Grok chega (evento 'edit') a harmonia abre e as cordas entram; o último acorde soa no cartão preto.
uso: musica_festa.py tempo.json saida.wav pastaVSCO1 pastaVSCO2"""
import sys,json,glob,re,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
SR=48000;tj,out,A,B=sys.argv[1:5];T=json.load(open(tj));N=int((T['dur']+.02)*SR);E=next(e['t'] for e in T['ev'] if e['tipo']=='edit');R=np.random.default_rng(7)
PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11);PC['F#']=6;BANCO={'p':{},'c':{},'v':{}}
for D in (A,B):
    for f in glob.glob(D+'/Keys/Upright Piano/Player_dyn2_rr1_0*.wav'):
        n=int(f[-7:-4]);
        if n<=38:BANCO['p'][21+2*n]=f
for k,q in(('c','Cello Section/susvib/susvib_*_v1_1.wav'),('v','Violin Section/susVib/*_v1.wav')):
    for f in glob.glob(B+'/Strings/'+q):
        a,o=re.search(r'_([A-G]#?)(\d)_v1',f).groups();BANCO[k][12*(int(o)+2)+PC[a]]=f
mem={}
def nota(k,m):
    if (k,m) not in mem:
        b=min(BANCO[k],key=lambda q:abs(q-m));r=2**((m-b)/12);x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',BANCO[k][b],'-ac','2','-af',f'aresample={SR},asetrate={int(SR*r)},aresample={SR}','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
        a=np.abs(x).max(1);i=int(np.argmax(a>.03*a.max()));x=x[max(0,i-200):];w=x[:int(.8*SR)] if k=='p' else x[int(.5*SR):int(2*SR)];mem[k,m]=x/np.sqrt((w**2).mean())
    return mem[k,m]
X={k:np.zeros((N+SR*8,2)) for k in 'pcv'}
def toca(k,m,t,d,v,at=.004,so=.35):
    if t<0:return
    x=nota(k,m)[:int((d+so)*SR)]*v;n=len(x);e=np.ones(n);a=int(at*SR);e[:a]=np.linspace(0,1,a)**.7;s=min(n-a,int(so*SR));e[-s:]*=np.linspace(1,0,s)**1.5;i=int(t*SR);n=min(n,len(X[k])-i);X[k][i:i+n]+=(x*e[:,None])[:n]
C=E/9;b=C/4   # nove compassos até o Grok chegar
AC={'Bm':(47,[59,62,66]),'G':(43,[59,62,67]),'D':(38,[57,62,66]),'A':(45,[57,61,64]),'Em':(40,[59,64,67]),'Gm':(43,[58,62,67]),'F#m':(42,[57,61,66]),'A/C#':(49,[57,61,64]),'D/F#':(42,[57,62,69]),'Dadd':(38,[57,62,64,66])}
pd=lambda m:45<=m
# melodia: (tempo no compasso, nota, duração em tempos)
seq=[('Bm',[(0,78,2),(2,74,2)]),('G',[(0,71,3),(3,74,1)]),('D',[(0,73.99,2),(2,69,2)]),('A',[(0,73,3),(3,76,1)]),
 ('Bm',[(0,78,2),(2,74,1),(3,76,1)]),('G',[(0,71,4)]),('Em',[(0,67,1),(1,71,1),(2,76,2)]),('F#m',[(0,73,2),(2,69,2)]),('A',[(0,76,1.5),(2,73,1),(3,76,1)]),
 ('D',[(0,78,1.5),(1.5,81,.5),(2,81,2)]),('A/C#',[(0,79,1),(1,78,1),(2,76,2)]),('Bm',[(0,74,1.5),(1.5,76,.5),(2,78,2)]),('G',[(0,83,2),(2,81,1),(3,79,1)]),
 ('D/F#',[(0,81,2),(2,78,1),(3,76,1)]),('Em',[(0,79,1.5),(1.5,78,.5),(2,76,2)]),('G',[(0,78,1),(1,76,1),(2,74,2)]),('A',[(0,76,2),(2,81,1),(3,79,1)]),('G',[(0,78,1),(1,79,1),(2,83,2)]),('Gm',[(0,82,2),(2,79,2)]),('Dadd',[(0,78,8)])]
for c,(h,mel) in enumerate(seq):
    bx,vs=AC[h];t=c*C;al=c>=9;fim=c==len(seq)-1;hu=lambda:R.normal(0,.008)
    toca('p',bx,t+hu(),4*b if not fim else 9,.75 if al else .55,so=.6);
    if al:toca('p',bx+12 if bx<43 else bx+7,t+hu(),4*b,.35)
    # dedilhado em colcheias
    pad=[vs[0],vs[1],vs[2],vs[1]]*2 if al else [vs[0],vs[2],vs[1],vs[2]]
    if fim:[toca('p',m,t+i*.16,9,.42-.03*i,so=2) for i,m in enumerate(vs+[69,74])]
    else:
        q=b/2 if al else b
        for i,m in enumerate(pad):toca('p',m,t+i*q+hu(),q*(2.2 if i<len(pad)-1 else 1),(.30 if al else .32)*(1.15 if i%4==0 else 1)*R.uniform(.9,1.05),so=.5)
    for z,m,d in mel:toca('p',int(round(m)),t+z*b+hu(),d*b if not fim else 9,(.80 if al else .72)*R.uniform(.94,1.04),so=.7)
    # cordas: violoncelo aparece de leve no meio, violinos só depois da virada
    if c>=4:toca('c',bx if bx>=43 else bx+12,t-.12,4*b+.15 if not fim else 6,.16 if not al else .42,at=.7,so=.9);toca('c',vs[0],t-.12,4*b+.15 if not fim else 6,.10 if not al else .28,at=.8,so=.9)
    if al:
        for m,v in((vs[1],.20),(vs[2],.20),(vs[1]+12,.16)):toca('v',m,t-.15,4*b+.2 if not fim else 6,v*(.6 if c<11 else 1),at=.9,so=1)
        if c>=13 and not fim:
            for z,m,d in mel:toca('v',int(m),t+z*b-.05,d*b+.05,.20,at=.18,so=.35)
        if c in(13,15,16,17):toca('c',vs[2],t+2*b,2*b,.22,at=.4,so=.6)
# sala: cauda curta feita do próprio som
n=int(2.4*SR);ir=R.standard_normal((n,2))*np.exp(-np.arange(n)/SR*2.6)[:,None];ir=sosfiltfilt(butter(1,[250,4200],'band',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
x=X['p']+X['c']+X['v'];we=np.stack([fftconvolve(x[:,i],ir[:,i])[:len(x)] for i in(0,1)],1);x=(x+.30*we)[:N]
x=sosfiltfilt(butter(2,38,'high',fs=SR,output='sos'),x,axis=0);x-=.30*sosfiltfilt(butter(1,[500,3000],'band',fs=SR,output='sos'),x,axis=0)
# volume fixo do começo ao fim (só as notas respiram)
e=np.sqrt(uniform_filter1d((x**2).mean(1),int(6*SR),mode='nearest'));x=x/np.maximum(e,.02*e.max())[:,None]**.85;x*=.036/np.sqrt((x**2).mean());pk=.30;x=np.tanh(x/pk)*pk
k=int(1.1*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**1.3
print('compasso',round(C,3),'virada',round(E,2),'último acorde',round(19*C,2),'pico',np.abs(x).max().round(3));subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le',out],input=x.astype('<f4').tobytes(),check=True)
