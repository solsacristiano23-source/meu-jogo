"""Encadeia trechos de gente de verdade jogando Minecraft (gravações MIT da OpenAI, "Video PreTraining") numa linha do tempo por pessoa da rua.
uso: monta.py PASTA_DOS_NPY saida.json b1 b2"""
import numpy as np,glob,json,sys,os
from multiprocessing import Pool
PASTA,SAI,B1,B2=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); g2=np.pi/180
wrap=lambda a:(a+np.pi)%(2*np.pi)-np.pi
def acervo():
    C=[]
    for f in sorted(glob.glob(PASTA+'/*.npy')):
        a=np.load(f)
        if a.ndim<2 or len(a)<60 or np.isnan(a[:,1]).mean()>.5:continue
        # no jogo: yaw 0 = +z, cresce para -x. aqui: 0 = +z, cresce para +x
        yaw=-np.unwrap(a[:,4]*g2);pit=a[:,5]*g2;P=a[:,1:4];d=np.zeros(len(a));d[1:]=np.linalg.norm(np.diff(P,axis=0),axis=1);dy=np.zeros(len(a));dy[1:]=np.abs(np.diff(yaw))+np.abs(np.diff(pit))
        ruim=(a[:,13]>0)|np.isnan(P).any(1)|(d>.75);ruim[1:]|=np.diff(a[:,0])!=1
        quieto=(d<.004)&(dy<.002);rest=np.convolve(quieto,np.ones(5),'valid')>=5;R=np.flatnonzero(rest)+2
        if len(R)<2:continue
        cort=[R[0]]
        for r in R[1:]:
            if r-cort[-1]>=14:cort.append(r)
        cort=np.array(cort);cum=np.cumsum(ruim)
        for i,s in enumerate(cort):
            for e in cort[i+1:i+7]:
                if e-s>190:break
                if e-s<16 or cum[e]-cum[s]>0:continue
                w=slice(s,e+1);y=P[w,1]-P[s,1]
                if abs(y[-1])>.02 or y.min()<-.05 or y.max()>1.3:continue
                pul=y>.02
                if pul.mean()>.35 or (y[~pul]!=0).any() and np.abs(y[~pul]).max()>.02:continue
                cl=a[w,8];at=cl.mean()
                if at>.22 or a[w,10].mean()>.6:continue
                C.append(dict(f=os.path.basename(f)[:30],n=e-s,x=P[w,0]-P[s,0],y=y,z=P[w,2]-P[s,2],yaw=yaw[w]-yaw[s],y0=yaw[s],p=pit[w].copy(),ag=a[w,10],cl=np.maximum(0,np.diff(cl,prepend=cl[0])),mx=np.ptp(P[w,0])+np.ptp(P[w,2]),vm=d[s+1:e+1].max(),giro=dy[s+1:e+1].max(),mov=(d[s+1:e+1]>.02).mean(),ini=float(np.argmax((d[s+1:e+1]>.02)|(dy[s+1:e+1]>.02)))/20))
    return C
# caixa x0,x1,z0,z1; começo; para onde gosta de olhar (alvo no céu); quanto anda; até quando aparece
G={'alex':dict(at=0.35,cx=(20.7,23.2,2.35,3.7),p=(21.5,2.9),d=(20.5,-12),t=(0,16),ev=1),'steve':dict(at=1,cx=(14.6,18.7,2.35,3.7),p=(17.4,2.9),d=(19,-12),t=(0,16),ev=1),
 'noor':dict(at=0.8,cx=(22.2,26.6,.9,1.95),p=(24.5,1.35),d=(23,-12),t=(0,16),ev=1),'kai':dict(at=1,cx=(24.2,29.2,3.0,3.75),p=(28.4,3.35),d=(24,-12),t=(0,16),ev=1,anda=(24.8,3.3)),
 'sunny':dict(at=0.3,cx=(17.0,20.6,.9,1.95),p=(19.2,1.4),d=(19,-12),t=(0,16),ev=1),'makena':dict(at=0.5,cx=(9.9,13.6,2.35,3.7),p=(11.4,3.0),d=(10.5,-12),t=(15,26)),
 'efe':dict(at=1,cx=(6.4,8.6,2.35,3.7),p=(7.4,2.9),d=(8,-12),t=(15,26)),'zuri':dict(at=0.7,cx=(3.4,6.0,2.7,3.7),p=(4.2,3.2),d=(7.5,-12),t=(15,26),anda=(5.4,3.0))}
SUBIR=-20*g2   # quem gravou estava olhando o chão à frente; aqui a novidade está no céu
def tenta(q):
    nome,sem,outros=q;g=G[nome];R=np.random.default_rng(sem);T=int((g['t'][1]-g['t'][0])*20)+10;x0,x1,z0,z1=g['cx'];pos=np.array(g['p'],float)+R.uniform(-.15,.15,2);alvo=lambda p:np.arctan2(g['d'][0]-p[0],g['d'][1]-p[1])
    yaw=alvo(pos)+R.normal(0,.35);pit=None;L=[];n=0;custo=0;usados={};ev=[(b-g['t'][0]+R.uniform(.16,.42))*20 for b in((B1,B2) if g.get('ev') else ())]
    while n<T:
        prox=min([e-n for e in ev if e>=n-2],default=999);best=None
        for j in R.permutation(len(CL))[:1100]:
            c=CL[j]
            if j in usados or usados.get(c['f'],0)>2:continue
            if prox<999 and 6<prox<c['n']-4 and prox<200:continue   # o susto começa num trecho novo
            th=yaw-c['yaw'][0]-0;gi=yaw-c['y0'];cs,sn=np.cos(gi),np.sin(gi);x=pos[0]+c['x']*cs+c['z']*sn;z=pos[1]-c['x']*sn+c['z']*cs
            if x.min()<x0 or x.max()>x1 or z.min()<z0 or z.max()>z1:continue
            ruim=False
            for o in outros:
                m=min(len(x),o.shape[0]-n)
                if m>0 and (np.hypot(x[:m]-o[n:n+m,0],z[:m]-o[n:n+m,1])<.95).any():ruim=True;break
            if ruim:continue
            pp=c['p']+SUBIR;salto=0 if pit is None else abs(pp[0]-pit)
            if salto>.22:continue
            yw=yaw+c['yaw'];er=np.abs(wrap(yw-alvo(pos)));k=c['n']/20
            s=1.1*salto/.16+1.3*(er>1.0).mean()+2.0*(er>2.2).mean()+.5*er[-1]+.9*np.maximum(0,pp-.12).mean()/.3+1.2*abs(pp[-1]+.32)+R.uniform(0,.9)+.6*(c['cl'].sum()>2)
            if prox<=6:s+=-2.2*min(1,c['vm']/.2)-1.2*min(1,c['giro']/.5)+1.5*c['ini']
            else:s+=(-3.2*g['at'] if R.random()<.6 else .4)*min(1,c['mov']*2.2)
            if g.get('anda'):s+=.55*np.hypot(x[-1]-g['anda'][0],z[-1]-g['anda'][1])
            s+=.8*(k<1.6)-.12*min(k,6)
            if best is None or s<best[0]:best=(s,j,x,z,yw,pp)
        if best is None:   # ninguém serve: fica parado mais um pouco, como quem só olha
            if pit is None:pit=-.3
            L.append(np.array([[pos[0],0,pos[1],yaw,pit,0,0]]*4));n+=4;custo+=.9;continue
        s,j,x,z,yw,pp=best;c=CL[j];usados[j]=1;usados[c['f']]=usados.get(c['f'],0)+1
        if pit is not None:
            m=len(pp);k=min(m-1,30);r=np.zeros(m);r[:k]=.5+.5*np.cos(np.linspace(0,np.pi,k));mex=np.abs(np.diff(c['yaw'],prepend=0))+np.abs(np.diff(c['p'],prepend=c['p'][0]));q_=np.cumsum(mex);q_=q_/max(q_[-1],1e-6);pp=pp+(pit-pp[0])*(1-np.minimum(1,q_*1.6))   # a diferença some junto com o próprio movimento do mouse
        L.append(np.stack([x,c['y'],z,yw,pp,c['ag'],c['cl']],1)[1:]);n+=len(x)-1;pos=np.array([x[-1],z[-1]]);yaw=yw[-1];pit=pp[-1];custo+=s*(len(x)/20)**.5
        if R.random()<.35:
            m=int(R.integers(3,34));L.append(np.array([[pos[0],0,pos[1],yaw,pit,c['ag'][-1],0]]*m));n+=m
    A=np.concatenate(L)[:T];v=np.hypot(*np.diff(A[:,[0,2]],axis=0).T);return custo+40*abs((v>.02).mean()-.06-.16*g['at'])+(6 if A[:,6].sum()>5 else 0),A
def veste(A):   # corpo, pernas e braços pelas regras do próprio jogo, 20 vezes por segundo
    x,y,z,yaw,p,ag,cl=A.T;n=len(A);b=yaw[0];am=0;fa=0;sw=-1;agm=ag[0];O=[]
    for i in range(n):
        dx,dz=(x[i]-x[i-1],z[i]-z[i-1]) if i else (0,0);d=np.hypot(dx,dz);al=b
        if d*d>.0025:
            m=np.arctan2(dx,dz);df=abs(wrap(yaw[i]-m));al=m+np.pi if df>95*g2 else m
        if cl[i] and sw<0:sw=0
        if sw>=0:al=yaw[i]
        b+=wrap(al-b)*.3;k=wrap(yaw[i]-b)
        if abs(k)>50*g2:b+=k-np.sign(k)*50*g2
        am+=(min(d*4,1)-am)*.4;fa+=am;agm+=(ag[i]-agm)*.5;O.append([x[i],y[i],z[i],yaw[i],p[i],b,fa,am,agm,max(0,sw/6)]);sw=-1 if sw<0 or sw>=5 else sw+1
    O=np.array(O);K=np.ones(3)/3
    for j in(0,2,3,4,5):O[:,j]=np.convolve(np.pad(O[:,j],1,'edge'),K,'valid')   # outros jogadores chegam na tela suavizados em 3 tiques
    return O
CL=acervo()
if __name__=='__main__':
    print('trechos',len(CL),'de',len({c['f'] for c in CL}),'gravações');out={};feitos={}
    for nome in G:
        viz=[A[:,[0,2]] for k,A in feitos.items() if G[k]['t']==G[nome]['t']]
        with Pool(4) as p:R=p.map(tenta,[(nome,s*17+len(nome),viz) for s in range(64)])
        c,A=min(R,key=lambda r:r[0]);feitos[nome]=A;O=veste(A);out[nome]=dict(t0=G[nome]['t'][0],q=[[round(float(v),4) for v in r] for r in O])
        v=np.hypot(*np.diff(A[:,[0,2]],axis=0).T);print(nome,round(c,1),'anda',round((v>.02).mean(),2),'olha p/ cima',round((A[:,4]<-.1).mean(),2),'pulos',int((np.diff((A[:,1]>.02).astype(int))>0).sum()),'socos',int(A[:,6].sum()),'x',A[:,0].min().round(1),A[:,0].max().round(1))
    # pequenos movimentos de mouse de quem está parado, para os personagens principais
    M=[np.stack([c['yaw'],c['p']-c['p'][0]],1) for c in CL if c['n']>50 and c['mov']<.05 and .06<np.ptp(c['yaw'])<.55 and np.ptp(c['p'])<.3 and abs(c['yaw'][-1])<.2]
    R=np.random.default_rng(3);R.shuffle(M) if len(M)<2 else None;tr=[];o=np.zeros(2)
    for i in R.permutation(len(M))[:60]:m=M[i];tr.append(m+o);o=(m[-1]+o)*.35;tr.append(np.linspace(tr[-1][-1],o,8))
    tr=np.concatenate(tr);out['mouse']=[[round(float(a),4),round(float(b),4)] for a,b in tr[:4000]];print('mouse',len(M),len(tr),np.abs(tr).max(0))
    json.dump(out,open(SAI,'w'),separators=(',',':'))
