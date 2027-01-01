"""Trilha original do ep09 (mesmo instrumento do ep07), tocada com notas gravadas de piano, violoncelo e violinos (VSCO-2-CE, CC0). Começa só no piano, triste;
quando o Grok chega (evento 'edit') a harmonia abre e as cordas entram; o último acorde soa no fim, na tela preta.
uso: musica_portao.py tempo.json saida.wav pastaVSCO1 pastaVSCO2"""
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
b=60/72;C=4*b   # 72 batidas por minuto; o compasso 0 é a chegada do Grok
AC={'Em':(40,[59,64,67]),'C':(36,[60,64,67]),'G':(43,[59,62,67]),'D/F#':(42,[57,62,66]),'Am':(45,[60,64,69]),'D':(38,[57,62,66]),'G/B':(47,[59,62,67]),'Cadd':(36,[60,62,67]),'Dsus':(38,[57,62,67]),'Bm':(47,[59,62,66])}
# (compasso, acorde, tempos, melodia [(tempo, nota, duração)])
SEQ=[(-7,'Em',4,[(1,71,2),(3,74,1)]),(-6,'C',4,[(0,76,3),(3,74,1)]),(-5,'G',4,[(0,71,2),(2,67,1),(3,69,1)]),(-4,'D/F#',4,[(0,69,4)]),(-3,'Em',4,[(0,71,2),(2,74,1),(3,79,1)]),(-2,'C',4,[(0,76,2.5),(2.5,74,.5),(3,72,1)]),(-1,'Dsus',2,[(0,74,2)]),(-.5,'D',2,[(0,69,2)]),
 (0,'G',4,[(0,74,1.5),(1.5,71,.5),(2,79,2)]),(1,'D/F#',4,[(0,78,2),(2,74,1),(3,76,1)]),(2,'Em',4,[(0,79,1.5),(1.5,78,.5),(2,76,2)]),(3,'C',4,[(0,76,1),(1,79,1),(2,83,2)]),(4,'G/B',4,[(0,81,1),(1,79,1),(2,74,2)]),(5,'Am',2,[(0,76,1),(1,79,1)]),(5.5,'Dsus',2,[(0,81,1),(1,83,1)]),
 (6,'Cadd',4,[(0,86,2),(2,83,1),(3,84,1)]),(7,'D',4,[(0,83,1.5),(1.5,81,.5),(2,78,1),(3,81,1)]),(8,'Em',2,[(0,79,2)]),(8.5,'D/F#',2,[(0,78,1),(1,81,1)]),(9,'Cadd',2,[(0,83,1),(1,81,1)]),(9.5,'G',0,[(0,79,8)])]
for c,h,nt,mel in SEQ:
    bx,vs=AC[h];t=E+c*C;al=c>=0;alto=c>=6;fim=nt==0;d=(nt or 9)*b;hu=lambda:R.normal(0,.007);f=.62 if not al else(.80 if not alto else .95)
    toca('p',bx,t+hu(),d,f*.85,so=.7)
    if al:toca('p',bx+12 if bx<43 else bx+7,t+hu(),d,f*.42)
    if fim:[toca('p',m,t+i*.10,9,.40-.02*i,so=1.2) for i,m in enumerate([55,59,62,67,71,74])]
    else:
        pad=[vs[0],vs[2],vs[1],vs[2]] if not al else [vs[0],vs[1],vs[2],vs[1]];q=b if not al else b/2
        for i in range(int(round(nt*b/q))):toca('p',pad[i%4],t+i*q+hu(),q*2.1,f*.42*(1.15 if i%4==0 else 1)*R.uniform(.9,1.05),so=.5)
    for z,m,e in mel:
        toca('p',m,t+z*b+hu(),e*b,f*R.uniform(.94,1.04),so=.8)
        if alto and not fim:toca('p',m-12,t+z*b+hu(),e*b,.40,so=.6)
    if c>=-4:g=.14 if not al else .36 if not alto else .46;toca('c',bx if bx>=43 else bx+12,t-.12,d+.2,g,at=.6 if c else .25,so=.9);toca('c',vs[0],t-.12,d+.2,g*.65,at=.7,so=.9)
    if al:
        g=.13 if c<3 else .20 if not alto else .27
        for m in(vs[1],vs[2],vs[1]+12):toca('v',m,t-.15,d+.25,g,at=.8,so=1)
        if c>=3 and not fim:
            for z,m,e in mel:toca('v',m,t+z*b-.05,e*b+.06,.20 if not alto else .32,at=.16,so=.35)
        if fim:toca('v',79,t-.05,d,.22,at=.3,so=1)
# sala: cauda curta feita do próprio som
n=int(2.4*SR);ir=R.standard_normal((n,2))*np.exp(-np.arange(n)/SR*2.6)[:,None];ir=sosfiltfilt(butter(1,[250,4200],'band',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
x=X['p']+X['c']+X['v'];we=np.stack([fftconvolve(x[:,i],ir[:,i])[:len(x)] for i in(0,1)],1);x=(x+.30*we)[:N]
x=sosfiltfilt(butter(2,38,'high',fs=SR,output='sos'),x,axis=0);x-=.30*sosfiltfilt(butter(1,[500,3000],'band',fs=SR,output='sos'),x,axis=0)
# volume fixo do começo ao fim (só as notas respiram)
e=np.sqrt(uniform_filter1d((x**2).mean(1),int(6*SR),mode='nearest'));x=x/np.maximum(e,.02*e.max())[:,None]**.62;x*=.036/np.sqrt((x**2).mean());pk=.30;x=np.tanh(x/pk)*pk
k=int(1.1*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**1.3
print('compasso',round(C,3),'virada',round(E,2),'último acorde',round(E+9.5*C,2),'pico',np.abs(x).max().round(3));subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le',out],input=x.astype('<f4').tobytes(),check=True)
