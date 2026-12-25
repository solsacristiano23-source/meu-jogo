# uso: python3 som.py pastaVoz tempo.json saida.wav  -- todo efeito é sintetizado aqui, nada baixado
import sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
voz,tj,out=sys.argv[1:];T=json.load(open(tj));SR=44100;N=int((T['dur']+.02)*SR);R=np.random.default_rng(3)
fx=np.zeros((N,2));mu=np.zeros((N,2));vo=np.zeros(N)
def t(d):return np.arange(int(d*SR))/SR
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a):return sosfilt(butter(2,a,fs=SR,output='sos'),x)
def ru(d):return R.normal(size=int(d*SR))
def poe(B,x,q,v=1,p=0):
    i=int(q*SR)
    if i>=N or i<0:return
    x=x[:N-i]*v;B[i:i+len(x),0]+=x*min(1,1-p);B[i:i+len(x),1]+=x*min(1,1+p)
def modo(fs,d,dec):
    a=t(d);return sum(np.sin(2*np.pi*f*a+k)*np.exp(-a*dec*(1+k*.35))/(1+k*.5) for k,f in enumerate(fs))
def batida():
    a=t(.5);x=modo([88+R.uniform(-6,6),147,231,390],.5,17)*.8+bp(ru(.5),300,2600)*np.exp(-a*55)*1.3;x+=np.roll(bp(ru(.5),1500,4200)*np.exp(-a*32),int(.045*SR))*.35;return x*.75
def ferro():return batida()*.55+modo([1340,2150,3370,4720],.5,13)*.12
def passo():a=t(.16);return bp(ru(.16),120,900)*np.exp(-a*38)*1.1+np.sin(2*np.pi*75*a)*np.exp(-a*45)*.5
def ranger(d,f):
    a=t(d);fr=f*(1+.35*np.sin(a*7)+.2*np.sin(a*17));p=np.cumsum(fr)/SR;x=np.sign(np.sin(2*np.pi*p))*(.5+.5*np.abs(np.sin(a*31)));return bp(x,400,2400)*np.sin(np.pi*a/d)*.35
def click():a=t(.06);return bp(ru(.06),1800,6500)*np.exp(-a*140)*1.6
def tranca():x=np.zeros(int(.35*SR));c=click();m=modo([720,1480,2600],.22,28)*.3;x[:len(c)]+=c;x[int(.1*SR):int(.1*SR)+len(m)]+=m;x[int(.1*SR):int(.1*SR)+len(c)]+=c*1.2;return x
def sino(f,d=.6,dec=7):return modo([f,f*2,f*3.01],d,dec)*.35
def imp():a=t(1.3);return np.sin(2*np.pi*(48*a+18*(1-np.exp(-a*9))))*np.exp(-a*3.2)+lp(ru(1.3),500)*np.exp(-a*14)*1.5
def grilos(d):
    a=t(d);x=np.zeros_like(a)
    for f,v,r in((4300,1,2.1),(3900,.7,1.6),(4750,.5,2.7)):x+=np.sin(2*np.pi*f*a)*(np.sin(2*np.pi*27*a)>0)*(np.sin(2*np.pi*r*a/2+f)>.25)*v
    return lp(x,6500)*.05
def fade(x,a=.15):
    n=min(int(a*SR),len(x)//2);x=x.copy();x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);return x
for e in T['ev']:
    k,q,v,ate=e['tipo'],e['t'],e.get('v',1),e.get('ate',e['t']+1);d=max(.2,ate-q);p=R.uniform(-.25,.25)
    if k=='batida':poe(fx,batida(),q,v*.75,p)
    elif k=='batidaFerro':poe(fx,ferro(),q,v*.8,p)
    elif k=='passo':poe(fx,passo(),q,v*.5,p)
    elif k=='portaBate':poe(fx,batida(),q,1.0)
    elif k=='tranca':poe(fx,tranca(),q,.8)
    elif k=='portaAbre':poe(fx,ranger(.45,190),q,.55);poe(fx,click(),q,.4)
    elif k=='click':poe(fx,click(),q,.9);poe(fx,click(),q+.05,.5)
    elif k=='grilos':poe(fx,fade(grilos(d),.5),q,.8)
    elif k=='papel':poe(fx,fade(bp(ru(.7),2200,8000)*(.5+.5*np.sin(t(.7)*40)),.12),q,.16)
    elif k=='pega':poe(fx,passo(),q,1);poe(fx,sino(880,.2,20),q,.2)
    elif k=='jingle':[poe(fx,sino(f),q+i*.1,.28) for i,f in enumerate((523,659,784,1047))]
    elif k=='celular':[poe(fx,sino(f,.3,14),q+i*.14,.3) for i,f in enumerate((880,660))]
    elif k=='contas':[poe(fx,click(),q+i*.09+R.uniform(0,.03),R.uniform(.12,.35),R.uniform(-.3,.3)) for i in range(int(d/.09))]
    elif k=='tic':[poe(fx,modo([1900 if i%2 else 1500,3100],.05,90),q+i*.165,.3) for i in range(int(d/.165))]
    elif k=='quebra':poe(fx,modo([1720,2890,4400],.9,6),q,.4);poe(fx,batida(),q,.8);poe(fx,modo([1500,2700],.3,16),q+.75,.2)
    elif k=='cai':poe(fx,modo([1250,2210,3650],.5,11),q,.3);poe(fx,modo([1250,2210,3650],.4,15),q+.16,.16);poe(fx,passo(),q,.8)
    elif k=='ronco':
        for i in range(2):
            a=t(.9);poe(fx,lp(np.sign(np.sin(2*np.pi*52*a))*(1+.6*np.sin(2*np.pi*23*a)),420)*np.sin(np.pi*a/.9)**2,q+i*1.25,.14)
    elif k=='coracoes':[poe(fx,sino(R.choice([1319,1568,1760,2093]),.18,24),q+i*.31+R.uniform(0,.1),.09,R.uniform(-.5,.5)) for i in range(int(d/.31))]
    elif k=='sobe':a=t(1.3);poe(fx,fade(np.sin(2*np.pi*(330*a+260*a*a)),.1),q,.09)
    elif k=='apaga':a=t(.45);poe(fx,np.sin(2*np.pi*(700*a-650*a*a))*np.exp(-a*4),q,.3)
    elif k=='uoosh':poe(fx,fade(bp(ru(.5),400,2500),.22),q,.18)
    elif k=='disca':[poe(fx,fade((np.sin(2*np.pi*f*t(.11))+np.sin(2*np.pi*g*t(.11)))*.5,.01),q+i*.17,.16) for i,(f,g) in enumerate(((697,1209),(852,1477),(941,1336)))]
    elif k=='chama':[poe(fx,fade(np.sin(2*np.pi*425*t(.7)),.03),q+i*1.4,.09) for i in range(2)]
    elif k=='arrasta':
        a=t(d);x=bp(ru(d),90,700)*(.6+.4*np.sin(a*38))*1.2+bp(np.sign(np.sin(2*np.pi*np.cumsum(120+25*np.sin(a*9))/SR)),200,900)*.18;poe(fx,fade(x,.08),q,.45);poe(fx,batida(),ate,.8)
    elif k=='impacto':poe(fx,imp(),q,.75)
    elif k=='corte':pass
# trilha: um clima por personagem
def nota(m):return 440*2**((m-69)/12)
def pad(ns,d,br=900):
    a=t(d);x=sum(np.sin(2*np.pi*nota(n)*a*(1+z)+n)+.4*np.sin(4*np.pi*nota(n)*a*(1-z)) for n in ns for z in(-.002,.002));return fade(lp(x/len(ns)/2,br),min(.6,d/3))
def pluck(m,d=.35,dec=9,tri=1):
    a=t(d);f=nota(m);x=sum(np.sin(2*np.pi*f*h*a)/h**1.6*(1 if tri else h%2) for h in range(1,6));return x*np.exp(-a*dec)*np.minimum(1,a*400)
def bumbo(v=1):a=t(.28);return np.sin(2*np.pi*(46*a+9*(1-np.exp(-a*30))))*np.exp(-a*13)*v
def chim():a=t(.05);return bp(ru(.05),6000,13000)*np.exp(-a*90)
EV={}
for e in T['ev']:EV.setdefault(e['tipo'],[]).append(e)
for o in T['ord']:
    a,b,D=o['t0'],o['t1'],o['t1']-o['t0'];q=o['id']
    if q=='n':
        poe(mu,pad([38,45,50,53],D,420),a,.30);poe(mu,pad([33],D,200),a,.3);s=a
        while s<b-.2:poe(mu,bumbo(.7),s,.5);poe(mu,bumbo(.45),s+.22,.5);s+=1.0
        s=a+.4;i=0
        while s<b:poe(mu,pluck([74,77,81,76][i%4],1.4,3),s,.05,.3*(-1)**i);s+=1.0;i+=1
    elif q=='g':
        s=a;i=0;L=[60,64,67,72,69,67,64,62]
        while s<b-.15:poe(mu,pluck(L[i%8]+(0 if i//8%2 else 5)),s,.13,.2*(-1)**i);(i%4==0) and poe(mu,pluck(36+(0 if i//8%2 else 5),.4,7),s,.25);(i%4==2) and poe(mu,chim(),s,.12);s+=.19;i+=1
    elif q=='d':
        s=a;i=0;L=[62,64,67,69,71,74,71,67,69,64,62,59]
        while s<b-.2:poe(mu,pluck(L[i*5%12]+12,.7,6),s,.10,.3*(-1)**i);(i%4==0) and poe(mu,bumbo(),s,.35);(i%8==0) and poe(mu,pad([38,45],1.9,500),s,.16);s+=.24;i+=1
        poe(mu,modo([196,311,466,587],2.4,2.0),a,.12)
    elif q=='m':
        s=a;i=0;L=[69,72,76,81,79,76]
        fim=[e['t'] for e in EV.get('apaga',[])][0]
        while s<fim-.12:(i%4==0) and poe(mu,bumbo(),s,.6);(i%2==1) and poe(mu,chim(),s,.2);poe(mu,pluck(L[i%6]+[0,-4,-5,-2][i//16%4],.2,14),s,.09,.4*(-1)**i);(i%4==2) and poe(mu,pluck([45,41,40,43][i//16%4],.24,8),s,.26);s+=.117;i+=1
    elif q=='c':
        ac=[[57,60,64],[53,57,60],[55,59,62],[52,55,59]];s=a;i=0
        while s<b-.3:
            d=min(2.1,b-s);poe(mu,pad([n for n in ac[i%4]]+[ac[i%4][0]-12],d,800),s,.17)
            for j,n in enumerate(ac[i%4]+[ac[i%4][1]+12]):
                if s+j*.525<b-.3:poe(mu,pluck(n+12,1.2,3.5),s+j*.525,.09,.2)
            s+=2.1;i+=1
    else:
        vira=[e['t'] for e in EV['heroi']][0];d=vira-a;poe(mu,pad([31,38,43],d+.2,350),a,.36);x=t(d);poe(mu,bp(ru(d),200,1500)*(x/d)**3,a,.10);s=a
        while s<vira-.2:poe(mu,bumbo(),s,.55);poe(mu,bumbo(.5),s+.2,.5);s+=.95
        ac=[[43,50,55,58],[39,46,51,55],[46,53,58,62],[41,48,53,57]];s=vira;i=0;calma=[e['t'] for e in EV['grilos']][-1]
        while s<b-.1:
            d=min(1.8,b-s)
            if d<.4:break
            f=.55 if s>calma else 1;poe(mu,pad(ac[i%4]+[ac[i%4][0]-12],d+.25,1500),s,.42*f)
            if s<calma:
                for j in range(4):poe(mu,bumbo(1.2),s+j*.45,.6);poe(mu,chim(),s+j*.45+.225,.2);poe(mu,pluck(ac[i%4][0],.3,8),s+j*.45+.225,.25)
            s+=1.8;i+=1
# voz
for o in T['ord']:
    r=subprocess.run(['ffmpeg','-v','error','-i',f"{voz}/{o['id']}.mp3",'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout;x=np.frombuffer(r,np.float32).astype(float)
    x=sosfilt(butter(2,75,'high',fs=SR,output='sos'),x);ref=np.sqrt(np.mean(x[np.abs(x)>.02]**2));x*=.17/ref;x=np.tanh(x*1.25)/1.1;i=int(o['fala']*SR);x=x[:N-i];vo[i:i+len(x)]+=x
for o in T['ord']:mu[int(o['t0']*SR):int(o['t1']*SR)]*={'g':1.5,'d':1.5,'c':1.9}.get(o['id'],1)
env=np.sqrt(np.maximum(lp(vo**2,5),0));dk=1/(1+env*7);mu=mu*(.55*dk)[:,None];fx=fx*(1/(1+env*2.6))[:,None]
ir=ru(.7)*np.exp(-t(.7)*8);ir/=np.sqrt((ir**2).sum());sala=fftconvolve(fx.mean(1),ir)[:N]*.16
m=mu+fx*.85+sala[:,None]+vo[:,None]*1.0;m[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))[:,None];n=int(.5*SR);m[-n:]*=np.linspace(1,0,n)[:,None]
m=np.tanh(m*1.25)*.86;subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000',out],input=m.astype(np.float32).tobytes(),check=True)
def db(x):return round(20*np.log10(np.sqrt(np.mean(x**2))+1e-9),1)
for o in T['ord']:
    a,b=int(o['fala']*SR),int(o['fim']*SR);print(o['id'],'voz',db(vo[a:b]),'mus',db(mu[a:b]),'fx',db(fx[a:b]*.85))
