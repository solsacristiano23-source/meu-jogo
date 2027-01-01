"""Trilha própria: trap sombrio em ré menor com instrumentos GRAVADOS, presa à batida da edit. Uma levada só, do começo ao fim.
uso: musica.py tempo.json pasta808 pastaOrquestra saida.wav
pasta808 = package/TR808WAV de @fluid-music/tr-808; pastaOrquestra = pasta com @minicut/music-samples-1 e -2 (VSCO-2-CE, CC0)"""
import sys,json,re,glob,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from functools import lru_cache
tj,G,O,out=sys.argv[1:5];T=json.load(open(tj));SR=48000;B=.5368;q=B/4;N=int((T['dur']+.1)*SR);R=np.random.default_rng(4)
V=next(e['t'] for e in T['ev'] if e['tipo']=='edit');F={o['id']:o['fala'] for o in T['ord']}
@lru_cache(None)
def abre(f,corte=.02):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);m=np.abs(x).max(1);i=int(np.argmax(m>corte*m.max()));return x[max(0,i-60):]/m.max()
def fl(x,f,tipo,o=2):return sosfilt(butter(o,f,tipo,fs=SR,output='sos'),x,axis=0)
def tom(x,r):
    i=np.arange(0,len(x)-1,r);return np.stack([np.interp(i,np.arange(len(x)),x[:,k]) for k in(0,1)],1)
NT={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def banco(padrao):
    d={}
    for f in sorted(glob.glob(f'{O}/**/{padrao}',recursive=True)):
        m=re.search(r'_([A-G]#?)(-?\d)_',f);k=NT[m[1]]+12*(int(m[2])+2) if m else 21+2*int(re.search(r'_(\d+)\.wav',f)[1]);d.setdefault(k,[]).append(f)
    assert d,padrao;return d
I={'piano':banco('Upright Piano/Player*_0[0-3]?.wav'),'spic':banco('spic_*_v2_*.wav'),'spicF':banco('spic_*_v1_*.wav'),'cello':banco('susvib_*_v1_*.wav'),'viol':banco('VlnEns*_v1.wav'),'trom':banco('tenortbn*_v2_*.wav'),'tuba':banco('Tuba3*_v2_*.wav'),'trompa':banco('MOHorn*_v2_*.wav')}
P={k:np.zeros((N+SR*6,2)) for k in('piano','cordas','spic','metal','baixo','bumbo','perc','prato','voz','anjo','violino','sobe')}
def poe(p,x,t,v=1,pan=0,solto=0):
    i=int((t+R.normal(0,solto))*SR)
    if i<0:x=x[-i:];i=0
    if i<N:x=x[:len(P[p])-i];P[p][i:i+len(x)]+=x*v*np.array([1-max(0,pan),1+min(0,pan)])
def nota(ins,m,d,sol=.12):
    b=I[ins];k=min(b,key=lambda a:(abs(a-m),a));L=b[k];x=abre(L[int(R.integers(len(L)))]);n=int((d+sol)*SR);x=tom(x[:int(n*2**((m-k)/12))+4],2**((m-k)/12))[:n].copy();s=int(sol*SR);
    if len(x)>s:x[-s:]*=np.linspace(1,0,s)[:,None]**1.5
    return x
def toca(p,ins,m,t,d,v=1,pan=0,solto=.007,sol=.12,adi=0):poe(p,nota(ins,m,d,sol),t-adi,v*R.uniform(.86,1.1),pan,solto)
g8=lambda f:abre(f'{G}/{f}.WAV')
kick=np.tanh(g8('BD/BD5025')[:int(.38*SR)]*2.4);kick=kick*np.linspace(1,0,len(kick))[:,None]**.7;clap,caixa,hat,oh,prato=g8('CP/CP')[:SR//2],g8('SD/SD5075')[:SR//3],g8('CH/CH'),g8('OH/OH25')[:int(.24*SR)],g8('CY/CY5075')
bd=[abre(f) for f in sorted(glob.glob(f'{O}/**/bdrum_fff_*.wav',recursive=True))]
def g808(m,d,suj,de=None):
    n=int(d*SR);t=np.arange(n)/SR;h=lambda m:440*2**((m-69)/12);f=np.full(n,h(m))
    if de:f=h(de)+(h(m)-h(de))*np.clip((t-.04)/.10,0,1)
    x=np.sin(2*np.pi*np.cumsum(f*(1+1.2*np.exp(-t*60)))/SR)*np.exp(-t*1.3);x=np.tanh(x*suj)+.35*fl(np.tanh(fl(x,120,'high')*suj*2),2500,'low');return (x*np.minimum(1,np.arange(n,0,-1)/1500)*np.minimum(1,np.arange(n)/90))[:,None]*np.ones(2)
# tema de 8 compassos: (tempo em semicolcheias, nota, duração)
TEMA=[[(0,62,3),(3,65,3),(6,69,3),(9,70,2),(11,69,3),(14,65,2)],[(0,65,3),(3,62,3),(6,70,4),(10,69,2),(12,65,4)],[(0,67,3),(3,70,3),(6,74,5),(11,72,1),(12,70,2),(14,67,2)],[(0,69,4),(4,73,2),(6,76,4),(10,74,2),(12,73,4)],
 [(0,74,6),(6,77,2),(8,76,3),(11,74,3),(14,69,2)],[(0,70,6),(6,74,3),(9,72,1),(10,70,6)],[(0,67,4),(4,70,3),(7,69,1),(8,67,4),(13,64,1),(14,65,2)],[(0,64,6),(8,61,8)]]
HARM=[(38,(50,57,65)),(34,(46,53,62)),(31,(43,55,62)),(33,(45,52,61))]
sw=lambda i:i*q+(.018 if i%2 else 0)   # balanço: a semicolcheia fraca atrasa
# uma música só: a mesma levada do começo ao fim, que vai ganhando camadas a cada 8 compassos (não segue quem fala). A fala do Grok é o último bloco, a edit é o refrão
C0=-int(V/B/4)-1
def viu(m):return m-12 if m>79 else m
def inverso(m,t,d,v):x=nota('piano',m,d*1.6,sol=.05)[:int(d*SR)][::-1].copy();x*=np.linspace(0,1,len(x))[:,None]**1.7;poe('piano',x,t-len(x)/SR,v,-.1)
VIRADA=[((13,'c',.30),(14,'c',.42),(15,'c',.36)),((12,'c',.34),(13.5,'c',.22),(14,'p',.40),(15,'c',.45)),((14,'c',.25),(14.5,'c',.32),(15,'c',.40),(15.5,'c',.48)),((10,'c',.20),(13,'p',.35),(15,'c',.42))]
BUMBOS=[(0,6,10),(0,3,6,10,11),(0,7,10),(0,3,10,14)]
for c in range(C0,5):
    t=V+c*4*B;r,ac=HARM[c%4];tm=TEMA[c%8];bl=(c+40)//8;fim=c==-1;lim=12 if fim else 16;ten=-4<=c<0
    w='E' if c>=0 else 'k' if c>=-8 else 'i' if t<2.2 else 'b';prim=w=='b' and t-4*B<2.2;cheio=w in'kE'
    vazio=w=='b' and c in(-33,-21)          # a batida some um instante, longe das trocas de personagem
    # piano: a mão esquerda rola o acorde, a direita fica um fio atrás da batida
    if w!='E':
        for k,m in enumerate(ac):toca('piano','piano',m,t+.006+k*R.uniform(.012,.024),3.5*B,R.uniform(.30,.40),-.2)
        if c%4 in(1,3) and w!='i':toca('piano','piano',ac[2],t+sw(10),1.2*B,.26,-.2);toca('piano','piano',ac[1],t+sw(10)+.014,1.2*B,.24,-.2)
    for n,(i,m,d) in enumerate(tm):
        if i>=lim or(w=='i' and c==C0) or(ten and c>=-2):continue
        forca=.44+.16*(m-60)/17+(.06 if i%4==0 else 0)          # sobe a melodia, aperta mais
        if w!='E':
            atras=R.uniform(.006,.020)
            if w!='i' and n in(2,4) and R.random()<.38:toca('piano','piano',m-1,t+sw(i)-.055,.07,forca*.55,.15,sol=.05)      # apojatura
            toca('piano','piano',m,t+sw(i)+atras,d*q+.35,forca,.15,.005,sol=.3)
            if bl%2 and i%8==0:toca('piano','piano',m+12,t+sw(i)+atras+.008,d*q+.2,forca*.55,.2,sol=.3)                       # oitava solta
        else:toca('metal','trom',m-12,t+sw(i),d*q,.75,-.15,.004,adi=.02);toca('metal','trompa',m,t+sw(i),d*q,.55,.2,.004,adi=.03);toca('piano','piano',m+12,t+sw(i),.6,.6,.1,.003,sol=.3)
    if w=='b' and c%4==3:                                     # recorte: o fim da frase repetido em pedacinhos, como sample cortado
        m=tm[-1][1]+12 if tm[-1][1]<68 else tm[-1][1]
        if c%8==3:[toca('piano','piano',m,t+(12+k*.75)*q,.075,.42-.05*k,.3-.2*k,.001,sol=.02) for k in range(5)]
    if c%4==0 and w!='i':inverso(ac[2]+12,t,1.5*B,.30)
    # resposta: violoncelo ou trompa completam a frase do piano
    if w!='E' and w!='i' and not ten:
        resp={1:((12,65,2),(14,64,2)),3:((10,69,2),(12,67,2),(14,64,2)),5:((8,58,3),(11,60,2),(13,62,3)),7:((8,61,3),(11,64,2),(13,61,3))}.get(c%8,())
        for i,m,d in resp:
            if i<lim:toca('cordas' if bl%2 else 'metal','cello' if bl%2 else 'trompa',m,t+sw(i),d*q,.42 if bl%2 else .20,-.25,.008,adi=.05,sol=.25)
    [toca('cordas','cello',m,t,4*B,.45 if w=='E' else .34 if cheio else .25,p,adi=.07,sol=.5) for m,p in zip(ac,(-.3,0,.3))]
    if cheio or bl%2==0 and w=='b':[toca('cordas','viol',m+12,t,4*B,.22 if cheio else .10,p,adi=.07,sol=.5) for m,p in zip(ac[1:],(-.4,.4))]
    if w!='i':
        for i in(range(16) if w=='E' else (0,2,3,6,8,10,11,14) if cheio or c%2 else (0,3,6,8,11,14)):
            if i<lim and not(vazio and i>=8):toca('spic','spic',r+12+(12 if i%8 in(3,6) else 0),t+sw(i),.22,(.75 if i%4==0 else .48)*(1 if cheio else .62),-.25,.007);w=='E' and toca('spic','spicF',ac[1]+12*(i%4==2),t+sw(i),.2,.42,.35,.005)
        g_=1 if cheio else .55
        if w!='E':[toca('metal','trom',m,t+sw(i),d*q,.50*g_,-.1,.007,adi=.03) for i,m,d in((0,r,5),(6,r+12,2),(10,r,5)) if i<lim and m>33 and(cheio or i!=6 or c%2)]
        toca('metal','tuba',r,t,(3.5 if w=='E' else 3)*B,.7 if w=='E' else .55*g_,.1,adi=.03,sol=.3)
    # bateria: caixa arrasta um tiquinho, fantasmas, viradas que não se repetem
    K=() if w=='i' else ((0,3,6,8,11,14) if c%2 else (0,3,6,10,12)) if w=='E' else {-4:(0,4,8,12),-3:(0,4,8,12),-2:(0,2,4,6,8,10,12,14),-1:()}[c] if ten else BUMBOS[(c+bl)%4]
    for n,i in enumerate(K):
        if i<lim and not(vazio and i>=6):
            poe('bumbo',kick,t+sw(i),R.uniform(.80,1),0,.004);prox=min([k for k in K if k>i]+[lim])
            if not ten or c==-4 and i==0:poe('baixo',g808(r if r>=33 else r+12,min(5,prox-i+.6)*q,{'k':2.6,'E':4.5}.get(w,2.2),(r+12 if r>=33 else r+24) if(i==10 and c%2) else None),t+sw(i),{'k':.8,'E':.95}.get(w,.68))
    if w!='i':
        if not fim and not vazio and not ten:poe('perc',clap,t+sw(8)+.010,R.uniform(.55,.65),.05,.005);poe('perc',caixa,t+sw(8)+.004,.45,-.05,.004)
        if w=='E':poe('perc',caixa,t+sw(4),.3);poe('perc',clap,t+sw(12),.4)
        for i in(3,5,7,11,13):
            if i<lim and not vazio and not ten and R.random()<.30:poe('perc',caixa[:int(.09*SR)],t+sw(i),R.uniform(.05,.11),-.1,.008)       # nota fantasma
        if c%4==3 and not fim:[poe('perc',caixa if x=='c' else clap,t+i*q+.004,v*(1 if cheio else .8),.1*k-.15,.006) for k,(i,x,v) in enumerate(VIRADA[(c//4)%4])]
        if c%4==1:poe('perc',g8('RS/RS'),t+sw(14),.30,.35,.006)
        rolo=R.choice([6,14,99]) if c%2 else 99;i=0
        while i<lim:
            if vazio and i>=10:break
            v=.30*(1 if i%4==0 else .68)*R.uniform(.65,1.2)
            if i==rolo:n=int(R.choice([3,4]));[poe('perc',hat,t+(i+2*j/n/1.0*.5)*q,v*(.55+.18*j),.3) for j in range(n)]
            elif i%2==0 and R.random()<.95 or R.random()<(.30 if cheio else .16):poe('perc',hat,t+sw(i),v,.3+R.uniform(-.08,.08),.006)
            i+=1
        if not fim and c%2:poe('perc',oh*np.linspace(1,0,len(oh))[:,None],t+sw(R.choice([10,14])),.22,-.3,.005)
    if prim or w in'kE' and c in(-8,0):poe('prato',prato,t,.30 if prim else .55);poe('bumbo',bd[0],t,.5 if prim else .9)
    elif w=='b' and c%8==0:poe('prato',prato,t,.20)
    if w=='E' and c==2:poe('bumbo',bd[-1],t,.7);poe('prato',prato,t,.4)
# vocal sem letra: vogais cantadas (midia/vocal), afinadas na melodia com deslize entre as notas e o vibrato original
import pyworld as pw,os
MV=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../midia/vocal/');VOG=[('a',.45,4.10),('a',5.75,8.40),('a',9.95,13.25),('b',.65,3.85),('b',5.10,8.20),('b',9.50,12.85),('b',14.10,17.35)]
@lru_cache(None)
def mundo(k):
    n,a,b=VOG[k];x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',MV+n+'.flac','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)[int(a*SR):int(b*SR)].copy()
    f0,t=pw.harvest(x,SR,f0_floor=120,f0_ceil=500);sp=pw.cheaptrick(x,f0,t,SR);ap=pw.d4c(x,f0,t,SR);f=np.where(f0>0,f0,np.median(f0[f0>0]));return f,sp,ap
def canto(notas,k,brilho=1.0):
    """notas: (duração em s, midi). Uma vogal só, ligando as notas"""
    f,sp,ap=mundo(k);D=sum(d for d,_ in notas)+.35;n=int(D/.005);ix=np.linspace(4,len(f)-5,n) if n>len(f)-9 else np.arange(4,4+n);i0=ix.astype(int)
    alvo=np.concatenate([np.full(int(round(d/.005)),float(m)) for d,m in notas]);alvo=np.pad(alvo,(0,max(0,n-len(alvo))),mode='edge')[:n];g=np.hanning(19);alvo=np.convolve(np.pad(alvo,9,mode='edge'),g/g.sum(),'valid')
    des=12*np.log2(f/np.convolve(np.pad(f,60,mode='edge'),np.ones(121)/121,'valid'))[i0];t=np.arange(n)*.005;alvo=alvo+np.clip(des,-.5,.5)*.8+.16*np.sin(2*np.pi*5.3*t+R.random()*6)*np.clip((t-.5)/.6,0,1)-.9*np.exp(-t/.05)
    y=pw.synthesize(440*2**((alvo-69)/12),sp[i0].copy(order='C'),ap[i0].copy(order='C'),SR,5.0);y=y/np.sqrt((y**2).mean())*.1;a,b=int(.07*SR),int(.38*SR);y[:a]*=np.linspace(0,1,a);y[-b:]*=np.linspace(1,0,b)**1.5;return y
def poev(notas,t,v,pan,k):y=canto([(d*q,m) for d,m in notas],k);poe('voz',np.stack([y,y],1),t,v,pan,.008)
FR={0:[(6,69),(2,70),(4,69),(4,65),(10,62)],4:[(8,74),(8,69),(12,70)],2:[(12,67),(4,70),(8,69)],6:[(4,70),(8,67),(4,65),(8,64)]}
for c in range(C0,0):
    t=V+c*4*B;ch=c>=-8;bl=(c+40)//8
    if t<2.2:continue
    if c<-4 and c%8 in((0,4) if not ch else (0,2,4)):
        k=(c//2)%len(VOG);poev(FR[c%8],t,1 if not ch else 1.25,-.1,k)
        if bl%2 or ch:poev([(d,m-12 if m>66 else m-5 if m in(65,62) else m) for d,m in FR[c%8][:1]]+[(d,m-12) for d,m in FR[c%8][1:]],t+.012,.45,.3,(k+3)%len(VOG))
    if c%4==3 and c<-4:                       # recortes curtos de "ah", como sample
        for j,(i,m) in enumerate(((10,69),(11.5,69),(13,73),(14.5,69)) if bl%2 else ((8,64),(10,69),(13,73))):poev([(1.0,m)],t+i*q,.8,(-.35,.35)[j%2],j%3)
# refrão na edit: coro de três vozes, na frente
L1=[(4,69),(12,74),(6,74),(2,72),(8,70)];L2=[(6,70),(4,67),(6,70),(8,69),(10,73)]
for ini,L,k in((0,L1,3),(8*B,L2,5)):
    poev(L,V+ini,2.3,0,k);poev(L,V+ini+.017,1.1,-.5,0);poev([(d,m-12) for d,m in L],V+ini+.011,1.0,.5,2)
poev([(4,69)],V-B*1.02,1.2,0,4)
# coro angelical: três vozes agudas e macias, cada uma dobrada por outra gravação levemente desafinada, abrindo e fechando a cada compasso
ANJO=[(69,74,77),(70,74,77),(70,74,79),(69,73,76)]
@lru_cache(None)
def anjo(h):
    d=4*B;L=int((d+1.1)*SR);o=np.zeros((L,2))
    for k,m in enumerate(ANJO[h]):
        for j,(vg,ds) in enumerate(((k%7,-.07),((k+3)%7,.08))):
            y=canto([(d+.75,m+ds)],vg)[:L];y=fl(y,2400-300*k,'low',1);a=int(.55*SR);b=int(1.0*SR);y[:a]*=np.linspace(0,1,a)**1.3;y[-b:]*=np.linspace(1,0,b);p=(-.6,.1,.55)[k]*(1 if j else -.8);o[:len(y)]+=y[:,None]*np.array([1-max(0,p),1+min(0,p)])*(1,.9,.7)[k]
    return o
for c in range(C0,5):poe('anjo',anjo(c%4),V+c*4*B-.12,1 if c<0 else 1.5)
# violino melancólico: um arco só por frase, a nota escorrega para a próxima e a força cresce e morre
def violino(notas,t,v,pan=.25):
    ms=[m for _,m in notas];md=(max(ms)+min(ms))/2;b=I['viol'];k=min(b,key=lambda a:abs(a-md));x=abre(b[k][0]);D=sum(d for d,_ in notas)*q+.45;n=int(D*SR);al=np.concatenate([np.full(int(d*q*SR),float(m)) for d,m in notas]);al=np.pad(al,(0,max(0,n-len(al))),mode='edge')[:n]
    j=int(.085*SR);al=uniform(uniform(al,j),j);u=np.arange(n)/SR;al=al+.13*np.sin(2*np.pi*5.6*u)*np.clip((u-.35)/.5,0,1);pos=np.cumsum(2**((al-k)/12));fim_=len(x)-int(.25*SR)
    if pos[-1]>fim_:                       # gravação curta: vai e volta no trecho sustentado
        a0=int(.9*SR);w=fim_-a0;z=pos-a0;pos=np.where(z<0,pos,a0+w-np.abs((np.maximum(z,0)%(2*w))-w))
    y=np.stack([np.interp(pos,np.arange(len(x)),x[:,c_]) for c_ in(0,1)],1);cr=np.interp(np.arange(n)/n,[0,.08,.45,.8,1],[0,.55,1,.75,0])[:,None]**1.2;y=y*cr;poe('violino',y/np.sqrt((y**2).mean())*.1,t-.05,v,pan,.010)
def uniform(a,j):h=np.ones(j)/j;return np.convolve(np.pad(a,(j//2,j-1-j//2),mode='edge'),h,'valid')
VI={2:[(6,74),(2,72),(9,70),(9,69),(6,73)],6:[(6,79),(2,77),(8,74),(8,76),(2,74),(6,73)]}
for c in range(C0,0):
    if c%8 in VI and V+c*4*B>1.0 and c<-4:violino(VI[c%8],V+c*4*B,1.0 if c<-8 else 1.15)
violino([(8,69),(8,70)],V+C0*4*B if V+C0*4*B>=0 else .05,.8)
violino([(8,81),(8,77),(6,82),(2,81),(8,77)],V,1.7);violino([(8,79),(6,74),(2,77),(8,76),(10,73)],V+8*B,1.7)
# a subida: caixa que dobra de velocidade, coro e violino escalando nota por nota até a dominante, pratos ao contrário cada vez maiores
S0=V-16*B;FIM=V-.5*B                              # meio tempo de silêncio total antes da queda
cres=lambda t:np.clip((t-S0)/(FIM-S0),0,1)
def rufo(a,b,passo):
    x=a
    while x<b-1e-6:
        k=cres(x);poe('sobe',tom(caixa,1+.35*k)[:int(.16*SR)],x,(.16+.75*k**1.4)*R.uniform(.85,1.08)*(1.12 if round((x-a)/passo)%4==0 else .9),R.uniform(-.12,.12),.003);x+=passo
rufo(S0,V-12*B,B);rufo(V-12*B,V-8*B,B/2);rufo(V-8*B,V-4*B,B/4);rufo(V-4*B,V-2*B,B/4);rufo(V-2*B,FIM,B/8)
[poe('sobe',clap,S0+i*B,.25+.5*cres(S0+i*B),.05) for i in range(1,15,2)]
def prato_inv(fim,d,v):
    L=int(d*SR);x=np.pad(prato,((0,max(0,L-len(prato))),(0,0)))[:L][::-1]*np.linspace(0,1,L)[:,None]**1.6;poe('sobe',x,fim-L/SR,v)
prato_inv(V-8*B,3*B,.55);prato_inv(V-4*B,3*B,.75);prato_inv(FIM,3.6*B,1.5)
ESC=[62,64,65,67,69,70,73,76]
for of,v,k,pn in((0,1.0,3,-.2),(12,.55,0,.35),(-12+7,.0,2,0)):
    if not v:continue
    y=canto([(8*q,m+of if m+of<84 else m) for m in ESC[:-1]]+[(6*q,ESC[-1]+(0 if of==0 else 5))],k)[:int((FIM-S0)*SR)];y=y*(.18+.95*np.linspace(0,1,len(y))**1.5);y[-900:]*=np.linspace(1,0,900);poe('sobe',np.stack([y,y],1),S0,v*2.6,pn)
for i in range(62):                              # tremolo das cordas
    m=ESC[min(7,i//8)];t_=S0+i*q
    if t_<FIM-.05:poe('sobe',nota('spicF' if i%2 else 'spic',m,.16,.05)[:int(.2*SR)],t_,(.12+.62*cres(t_)**1.2)*(1.15 if i%4==0 else .9),.25 if i%2 else -.25,.004)
for a,(n1_,n2_) in enumerate(((74,76),(77,79),(81,82),(85,88))):
    L=[(8,n1_),(8 if a<3 else 5.5,n2_)];violino(L,S0+a*4*B,.55+.42*a,.1)
for i,v in((0,.35),(4,.45),(8,.6),(10,.65),(12,.8),(13,.85),(14,.95)):poe('sobe',bd[i%2],S0+i*B,v*.9)
# miniexpectativas ao longo da música: um prato ao contrário respira antes de cada bloco
for c in(-40,-32,-24,-16,-8):prato_inv(V+c*4*B,2.2*B,.30 if c>-40 else .5)
# a queda: bumbo sinfônico, grave que despenca, prato
[poe('bumbo',x,V,1.1) for x in bd[:2]];tq=np.arange(int(1.6*SR))/SR;quedas=np.sin(2*np.pi*np.cumsum(34+70*np.exp(-tq*5))/SR)*np.exp(-tq*1.7);poe('baixo',(np.tanh(quedas*2.2)*np.minimum(1,np.arange(len(tq),0,-1)/2000))[:,None]*np.ones(2),V,1.1);poe('prato',prato,V,.8)
# entrada do Grok: um golpe grave logo no começo da fala, na batida
gk=V-round((V-F['k'])/B)*B;poe('bumbo',bd[-1],gk,.8);toca('metal','tuba',38,gk,2*B,.7,sol=.4)
# mistura: fita velha no piano (afinação que balança), bumbo abre espaço, sala, cola
n=len(P['piano']);t=np.arange(n);w_=SR*(.0016*np.sin(2*np.pi*.55*t/SR)+.00022*np.sin(2*np.pi*5.1*t/SR));P['piano']=np.stack([np.interp(t+w_,t,P['piano'][:,k]) for k in(0,1)],1);P['piano']=fl(np.tanh(P['piano']*1.5),6500,'low')
e=np.abs(P['bumbo']).max(1);e=np.maximum.reduceat(e,np.arange(0,n,480));a=0
for i,v in enumerate(e):a=max(v,a*.88);e[i]=a
dk=(1-.5*np.clip(np.interp(t,np.arange(len(e))*480,e),0,1))[:,None]
nv=lambda k:P[k]/np.sqrt((P[k][np.abs(P[k]).max(1)>.01]**2).mean())
ir=R.standard_normal((int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR*3.8)[:,None];ir=fl(fl(ir,5500,'low'),250,'high');ir/=np.sqrt((ir**2).sum(0))
env=nv('piano')*.5+nv('cordas')*.6+nv('spic')*.45+nv('metal')*.5+nv('perc')*.12;sala=np.stack([fftconvolve(env[:,k],ir[:,k])[:n] for k in(0,1)],1)
vz=fl(P['voz'],220,'high');vz=vz/np.sqrt((vz[np.abs(vz).max(1)>.02]**2).mean());eco=np.zeros_like(vz)
for k_ in(1,2,3):z=int(k_*3*q*SR);eco[z:]+=vz[:-z,::(-1 if k_%2 else 1)]*.34**k_
ig=int(V*SR);esc=fl(vz,3200,'low');esc[ig:]=vz[ig:]*.85;sv=np.stack([fftconvolve((esc+eco)[:,k],ir[:,k])[:n] for k in(0,1)],1)
an=nv('anjo');vi=fl(nv('violino'),200,'high');sa=np.stack([fftconvolve((an*1.0+vi*.55)[:,k],ir[:,k])[:n] for k in(0,1)],1)
X=(an*.17+vi*.36+sa*.27)*(.8+.2*dk)+(esc*.40+fl(eco,2600,'low')*.30+sv*.34)*(.75+.25*dk)+nv('piano')*.62*(.6+.4*dk)+fl(nv('cordas'),160,'high')*.42*dk+fl(nv('spic'),90,'high')*.50*dk+nv('metal')*.62*dk+fl(nv('baixo'),32,'high')*.58*dk+nv('bumbo')*.62+nv('perc')*.36+nv('prato')*.16+sala*.42
# filtro da subida: o grave vai sumindo da música toda; no meio tempo final, silêncio; a sala guarda só o rastro
k=np.clip((t/SR-S0)/(FIM-S0),0,1)*(t/SR<V);k=k[:,None];ag=fl(X,420,'high');X=X*(1-k**.7)+ag*k**.7*(1-.15*k)
sb=P['sobe']/np.sqrt((P['sobe'][int((V-2*B)*SR):int(FIM*SR)]**2).mean());ss=np.stack([fftconvolve(sb[:,c_],ir[:,c_])[:n] for c_ in(0,1)],1);X=X+fl(sb,110,'high')*.62+ss*.30
cala=np.interp(t/SR,[FIM-.03,FIM+.015,V-.004,V],[1,.0,.0,1])[:,None];X=X*cala+ss*.10*(1-cala)
X=X[:N];X=X+.7*fl(X,2200,'high',1);X/=np.sqrt((X**2).mean());X=np.tanh(X*.42);X/=np.abs(X).max()/.9
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((X*32767).astype('<i2').tobytes());w.close();print('edit',V,'grok',gk,[(k,round(float(np.abs(v).max()),1)) for k,v in P.items()])
