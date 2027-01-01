"""Mixagem: vozes + música do usuário + efeitos GRAVADOS (pacote CC0). Nada é sintetizado aqui.
uso: som.py pastaVoz tempo.json saida.wav musica pastaSons [segundo da música que cai na porta abrindo]"""
import sys,json,subprocess,glob,numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
voz,tj,out,mus,G=sys.argv[1:6];T=json.load(open(tj));SR=48000;MUS=.034;N=int((T['dur']+.02)*SR);R=np.random.default_rng(5)
def abre(f,ch=2,vel=1.0):
    a=['ffmpeg','-v','error','-i',f]+(['-af',f'aresample={SR},asetrate={int(SR*vel)}'] if vel!=1 else [])+['-ac',str(ch),'-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(a,capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).copy()
C={}
def som(p,ganho=-3,vel=1.0):
    """escolhe uma das gravações (sem repetir a última), apara o silêncio e nivela pelo pico"""
    L=sorted(glob.glob(f'{G}/{p}'));assert L,p
    u=C.get(p);f=L[int(R.integers(len(L)))]
    while len(L)>1 and f==u:f=L[int(R.integers(len(L)))]
    C[p]=f;x=abre(f,2,vel*R.uniform(.95,1.05));m=np.abs(x).max(1);i=int(np.argmax(m>.02*m.max()));return x[max(0,i-60):]/m.max()*10**(ganho/20)
fx=np.zeros((N,2),np.float32);amb=np.zeros((N,2),np.float32);vo=np.zeros((N,1),np.float32)
def poe(B,x,t,v=1,pan=0):
    i=int(t*SR);
    if not 0<=i<N:return
    x=x[:N-i]*v;B[i:i+len(x)]+=x*np.array([1-max(0,pan),1+min(0,pan)],np.float32) if x.shape[1]==2 else x
def grave(x,f):return sosfiltfilt(butter(2,f,fs=SR,output='sos'),x,axis=0).astype(np.float32)
def fade(x,a,b):
    a,b=int(a*SR),int(b*SR);x=x.copy();x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];return x
LATE='opengameart/dog-2.mp3'
PE={'madeira':'impact-sounds/footstep_wood_*.mp3','tapete':'impact-sounds/footstep_carpet_*.mp3','grama':'impact-sounds/footstep_grass_*.mp3','areia':'impact-sounds/footstep_snow_*.mp3','pedra':'impact-sounds/footstep_concrete_*.mp3'}
for e in T['ev']:
    k,t,v,p=e['tipo'],e['t'],e.get('v',1),R.uniform(-.25,.25);ate=e.get('ate',t+1)
    if k=='passo':poe(fx,som(PE[e.get('chao','madeira')],-15),t,.35+.65*min(1.2,v),p)
    elif k in('batida','batidaFerro'):
        poe(fx,som('impact-sounds/impactWood_heavy_*.mp3',-6,.82),t,v,p);poe(fx,som('impact-sounds/impactPlank_medium_*.mp3',-12,.9),t+.012,v,p)
        if k=='batidaFerro':poe(fx,som('impact-sounds/impactMetal_light_*.mp3',-20),t+.02,v,p)
    elif k=='portaAbre':poe(fx,som('rpg-audio/doorOpen_*.mp3',-8),t);poe(fx,som('rpg-audio/creak2.mp3',-20,.85),t+.12)
    elif k=='portaBate':poe(fx,som('rpg-audio/doorClose_*.mp3',-5),t-.04,v)
    elif k=='portaCai':poe(fx,som('impact-sounds/impactPlank_medium_*.mp3',-4,.7),t);poe(fx,som('impact-sounds/impactWood_heavy_*.mp3',-4,.65),t);poe(fx,som('impact-sounds/impactWood_medium_*.mp3',-13,.8),t+.17)
    elif k=='tranca':poe(fx,som('rpg-audio/metalLatch.mp3',-8),t);poe(fx,som('opengameart/unlock-1.mp3',-13),t+.10)
    elif k=='papel':poe(fx,som('opengameart/paper-*.mp3',-14),t,v)
    elif k=='tecido':poe(fx,som('rpg-audio/cloth[1-4].mp3',-14),t,v)
    elif k=='pega':poe(fx,som('rpg-audio/handleSmallLeather*.mp3',-13),t,v);poe(fx,som('impact-sounds/impactWood_light_*.mp3',-17),t+.05,v)
    elif k=='arranca':poe(fx,som('opengameart/lever-*.mp3',-10),t);poe(fx,som('impact-sounds/impactWood_medium_*.mp3',-11),t+.03);poe(fx,som('rpg-audio/clothBelt.mp3',-14),t+.05)
    elif k=='bonk':poe(fx,som('impact-sounds/impactPlank_medium_*.mp3',-6,.85),t)
    elif k=='batidaMovel':poe(fx,som('impact-sounds/impactWood_heavy_*.mp3',-7,.75),t)
    elif k=='arrasta':
        d=ate-t;q=t
        while q<ate-.08:poe(fx,fade(som('rpg-audio/creak[12].mp3',-15,.62),.03,.12),q);poe(fx,som('impact-sounds/impactWood_light_*.mp3',-20,.7),q+.04);q+=.17
    elif k=='quebra':poe(fx,som('rpg-audio/metalClick.mp3',-7),t);poe(fx,som('impact-sounds/impactMetal_light_*.mp3',-14),t+.02)
    elif k=='cai':poe(fx,som('impact-sounds/impactMetal_medium_*.mp3',-10),t);poe(fx,som('impact-sounds/impactMetal_light_*.mp3',-17),t+.19)
    elif k=='papelao':poe(fx,som('casino-audio/cards-pack-open-*.mp3',-10,.7),t);poe(fx,som('impact-sounds/impactSoft_medium_*.mp3',-10,.9),t+.02)
    elif k=='plastico':poe(fx,som('opengameart/plastic-*.mp3',-10),t,v)
    elif k=='contas':
        q=t
        while q<ate:poe(fx,som('casino-audio/chip-lay-*.mp3',-19,1.1),q,R.uniform(.5,1),R.uniform(-.3,.3));q+=R.choice([.09,.12,.12,.2,.3])
    elif k in('interruptor','apaga'):poe(fx,som('ui-audio/switch1[0-9].mp3',-13),t)
    elif k=='celular':poe(fx,som('ui-audio/click[1-5].mp3',-14),t)
    elif k=='disca':[poe(fx,som('ui-audio/click[1-5].mp3',-19),t+i) for i in(0,.19,.36)]
    elif k=='golpe':poe(fx,som('rpg-audio/knifeSlice*.mp3',-5,.8),t,v)
    elif k=='espada':poe(fx,som('rpg-audio/drawKnife*.mp3',-10),t)
    elif k=='foto':poe(fx,som('opengameart/camera-[23].mp3',0),t,1.5)
    # incursão
    elif k=='clique':poe(fx,som('ui-audio/switch1[0-9].mp3',-3,.8),t);poe(fx,som('impact-sounds/impactMetal_light_*.mp3',-12,.8),t+.01)
    elif k=='explosao':poe(fx,som('sci-fi-sounds/lowFrequency_explosion_000.mp3',-1,.8),t,v);poe(fx,som('sci-fi-sounds/explosionCrunch_00[0-2].mp3',-7,.7),t+.03,v)
    elif k=='estrondo':poe(fx,som('sci-fi-sounds/lowFrequency_explosion_001.mp3',-3,.7),t,v)
    elif k=='impacto':poe(fx,som('sci-fi-sounds/lowFrequency_explosion_000.mp3',-3,.9),t,v);poe(fx,som('impact-sounds/impactMetal_heavy_*.mp3',-9,.6),t,v)
    elif k=='voo':poe(fx,som('*/whoosh-*.mp3',-3,.7),t,v);poe(fx,fade(som('sci-fi-sounds/thrusterFire_00[0-4].mp3',-9,.8),.02,.3),t,v)
    elif k=='metal':poe(fx,som('impact-sounds/impactMetal_heavy_*.mp3',-5,.55),t,v);poe(fx,som('impact-sounds/impactPlate_heavy_*.mp3',-9,.6),t+.015,v)
    elif k=='trava':poe(fx,som('rpg-audio/metalLatch.mp3',-7,.8),t);poe(fx,som('impact-sounds/impactMetal_medium_*.mp3',-14,.8),t+.02)
    elif k=='motor':poe(fx,fade(som('sci-fi-sounds/spaceEngineLow_00[0-4].mp3',-7,.9),.12,.3),t,v)
    elif k=='servo':poe(fx,fade(som('impact-sounds/impactMetal_heavy_*.mp3',-10,.35),.02,.3),t,v);poe(fx,som('rpg-audio/creak[12].mp3',-13,.5),t+.3,v)
    elif k=='pedras':
        for i in range(9):poe(fx,som('impact-sounds/impactMining_*.mp3',-10-i,R.uniform(.6,.95)),t+i*R.uniform(.03,.09),v,R.uniform(-.5,.5))
    elif k=='foco':poe(fx,som('ui-audio/click[1-5].mp3',-12,.9),t);poe(fx,som('ui-audio/click[1-5].mp3',-16,1.2),t+.09)
    elif k=='vento':
        x=som('*/wind-[1-4].mp3',0);d=ate-t;x=np.tile(x,(int(d*SR//len(x))+1,1))[:int(d*SR)];x/=np.sqrt((x**2).mean())*8;poe(amb,fade(x,.15,min(.12,d/4)),t,.16*v)
    # ônibus, rua, mar (ep06)
    elif k=='ruido':
        x=np.concatenate([fade(som('sci-fi-sounds/spaceEngineLow_00[0-4].mp3',0,.8),.4,.4) for _ in range(3)]);x=grave(x,420);n=int((ate-t)*SR);h=int(.4*SR);L=len(x)//3;y=np.zeros((n+L,2),np.float32)
        for i in range(0,n,L-h):y[i:i+L]+=x[:L][:len(y)-i]
        y=y[:n]/np.sqrt((y[:n]**2).mean());poe(amb,fade(y,.05,.05),t,.012*v)
    elif k=='bip':poe(fx,som('digital-audio/highUp.mp3',-19,1.25)[:int(.09*SR)],t,v)
    elif k=='sino':poe(fx,som('opengameart/ding-1.mp3',-9),t,v)
    elif k=='clique2':poe(fx,som('ui-audio/switch1[0-9].mp3',-7),t,v)
    elif k=='passaro':poe(fx,som('opengameart/bird-[1-3].mp3',-5)[:int(.9*SR)],t,v)
    elif k=='gaivota':poe(fx,fade(som('opengameart/seagull-*.mp3',-14)[:int(1.4*SR)],.05,.4),t,v,p)
    elif k=='impacto2':poe(fx,som('opengameart/ground_slam-*.mp3',-5),t,v)
    elif k=='seringa':poe(fx,som('opengameart/plastic-*.mp3',-8),t-.05);poe(fx,som('opengameart/squish-*.mp3',-13),t+.03)
    elif k=='arrastaA':
        q=t
        while q<ate-.2:poe(fx,fade(som('impact-sounds/footstep_snow_*.mp3',-13,.7),.03,.1),q,1,p);q+=.31
    elif k=='ondas':
        q=t
        while q<ate-.3:
            x=som('opengameart/ocean_wave-*.mp3',-20)[:int((ate-q)*SR)];poe(amb,fade(x,min(.5,len(x)/SR/3),min(.6,len(x)/SR/3)),q,v);q+=max(1.2,len(x)/SR-.6)
    elif k=='remo':poe(fx,som('opengameart/water_flow-*.mp3',-15)[:int(.7*SR)]*np.linspace(1,0,int(.7*SR))[:,None][:1<<30],t,v,p)
    elif k=='mergulho':poe(fx,som('opengameart/splash-*.mp3',-3),t,v)
    elif k=='voo2':poe(fx,som('opengameart/whoosh-*.mp3',-7),t,v)
    elif k=='areiaSom':poe(fx,som('impact-sounds/footstep_snow_*.mp3',-10,.8),t,v)
    elif k=='grilos':
        x=abre(f'{G}/opengameart/crickets-1.mp3');x/=np.abs(x).max();d=ate-t;x=np.tile(x,(int(d*SR//len(x))+1,1))[:int(d*SR)];poe(amb,fade(x,.25,min(.6,d/3)),t,.075*v)
    # aniversário e parquinho (ep07)
    elif k=='sopro':poe(fx,som('opengameart/breath-[1-3].mp3',-6,1.1)[:int(.9*SR)],t,v)
    elif k in('viva','riso'):
        x=abre(f'{voz}/{k}.mp3');x=x[:int((ate-t)*SR)] if k=='riso' else x;x/=np.sqrt((x[np.abs(x)>.02]**2).mean());poe(amb,fade(x,.04,min(.6,len(x)/SR/3)),t,(.085 if k=='viva' else .055)*v)
    elif k=='palmas':
        q=t
        while q<ate:
            for pp in(-.5,-.15,.2,.5):poe(fx,som('opengameart/clap-[1-3].mp3',-19,R.uniform(.85,1.2)),q+R.uniform(0,.16),R.uniform(.5,1)*min(1,(ate+.2-q)*1.5),pp)
            q+=.27
    elif k=='palma1':poe(fx,som('opengameart/clap-[1-3].mp3',-8,.92),t,v)
    elif k=='riso1':x=abre(f'{voz}/riso1.mp3');x/=np.sqrt((x[np.abs(x)>.02]**2).mean());poe(amb,fade(x,.03,.2),t,.055*v)
    # chuva e cachorro (ep09)
    elif k=='chuva':
        x=abre(f'{G}/opengameart/rain-1.mp3');x/=np.sqrt((x**2).mean());d=ate-t;h=int(.5*SR);y=x
        while len(y)<d*SR:z=x.copy();z[:h]*=np.linspace(0,1,h)[:,None];y=y.copy();y[-h:]*=np.linspace(1,0,h)[:,None];y[-h:]+=z[:h];y=np.concatenate([y,z[h:]])
        poe(amb,fade(y[:int(d*SR)],.35,.5),t,.020*v)
    elif k=='trovao':poe(amb,fade(som('opengameart/thunder-1.mp3',-13)[:int(4*SR)],.05,1.5),t,v)
    elif k=='latido':poe(fx,som(LATE,-11),t,v)
    elif k=='choro':[poe(fx,som('opengameart/dog-3.mp3',-17,.95),t+q,v) for q in(0,.42)]
    elif k=='fogos':poe(fx,fade(som('sci-fi-sounds/lowFrequency_explosion_00[01].mp3',-5,1.25),.002,.5),t+.05,v);[poe(fx,som('impact-sounds/impactPlank_medium_*.mp3',-23,1.7),t+.45+.05*i+.03*(i%3),v) for i in range(9)]
    elif k=='racao':[poe(fx,som('casino-audio/chip-lay-*.mp3',-20,.8),t+q,v) for q in(0,.07,.12,.2)]
    elif k=='riso2':x=abre(f'{voz}/riso1.mp3',2,.86);x/=np.sqrt((x[np.abs(x)>.02]**2).mean());poe(amb,fade(x[:int(1.5*SR)],.03,.4),t,.040*v)
    elif k=='grama1':[poe(fx,som(PE['grama'],-12),t+q,v) for q in(0,.17,.62)]
    elif k=='pulo':poe(fx,som(PE['madeira'],-11,.85),t,v,p);poe(fx,som(PE['tapete'],-13,.9),t+.03,v,-p)
    elif k=='mordida':poe(fx,som('opengameart/eat-[1-5].mp3',-7)[:int(1.3*SR)],t,v)
    elif k=='bate':poe(fx,som('impact-sounds/impactWood_heavy_*.mp3',-1,1.12),t,v);poe(fx,som('impact-sounds/impactPlank_medium_*.mp3',-5,.9),t,v)   # nó dos dedos na porta
    elif k=='toque':poe(fx,som('impact-sounds/impactWood_medium_*.mp3',-7,1.15),t,v)
    elif k=='passaros':
        q=t+.1
        while q<ate-.8:poe(amb,fade(som('opengameart/bird-[1-3].mp3',-24)[:int(1.6*SR)],.05,.3),q,v,R.uniform(-.6,.6));q+=R.uniform(1.6,2.8)
    elif k=='escorrega':poe(fx,fade(som('rpg-audio/cloth[1-4].mp3',-12,.6),.03,.1)[:int((ate-t)*SR)],t,v);poe(fx,fade(som('impact-sounds/footstep_carpet_*.mp3',-16,.5),.02,.1),t+.25,v)
    # máquina do tempo (ep11)
    elif k=='alavS':poe(fx,som('opengameart/lever-*.mp3',-4,.85),t,v);poe(fx,som('impact-sounds/impactMetal_medium_*.mp3',-16,.8),t+.10,v)
    elif k=='portal':poe(fx,som('opengameart/portal-[1-4].mp3',-6,.8),t,v);poe(fx,fade(som('sci-fi-sounds/forceField_00[0-4].mp3',-13,.7),.03,.4),t,v)
    elif k=='zumbe':   # a máquina ligada: campo de força grave, emendado
        h=int(.35*SR);n=int((ate-t)*SR);y=np.zeros((n+3*SR,2),np.float32);q=0
        while q<n:x=fade(grave(som('sci-fi-sounds/forceField_00[0-4].mp3',0,.55),900),.35,.35);y[q:q+len(x)]+=x[:len(y)-q];q+=len(x)-h
        y=y[:n]/np.sqrt((y[:n]**2).mean());poe(amb,fade(y,.15,.04 if v>=1 else .25),t,.021*v)
    elif k=='tique':
        q=t
        while q<ate:poe(fx,som('opengameart/clock_tick-*.mp3',-5,1.1),q,v);q+=.2143
    elif k=='escreve':poe(fx,som('interface-sounds/scratch_00[1-5].mp3',-10),t,v)
    elif k=='moedas':poe(fx,som('rpg-audio/handleCoins*.mp3',-6),t,v)
    elif k=='tecla':poe(fx,som('interface-sounds/select_00[1-2].mp3',-10),t,v)
    elif k=='erro':poe(fx,som('interface-sounds/error_00[4-6].mp3',-5),t,v)
    elif k=='prato':poe(fx,som('opengameart/dishes-[1-4].mp3',-16)[:int(.9*SR)],t,v)
    elif k=='machadoPega':poe(fx,som('rpg-audio/drawKnife[1-3].mp3',-9,.85),t,v);poe(fx,som('impact-sounds/impactWood_light_*.mp3',-11),t,v)
    elif k=='quebraMaq':
        poe(fx,som('impact-sounds/impactMining_*.mp3',0,.75),t,1.1);poe(fx,som('sci-fi-sounds/explosionCrunch_00[0-2].mp3',-3,.8),t+.02,v);poe(fx,som('sci-fi-sounds/lowFrequency_explosion_000.mp3',-1,.8),t,v)
        for i in range(4):poe(fx,som('impact-sounds/impactGlass_heavy_*.mp3',-7-2*i,.8),t+.05+.10*i,v,R.uniform(-.5,.5))
    elif k=='caem':
        for i in range(15):poe(fx,som('impact-sounds/impactMining_*.mp3',-9-R.uniform(0,7),R.uniform(.55,.85)),t+.05+i*.062+R.uniform(0,.04),v,R.uniform(-.6,.6))
        poe(fx,som('impact-sounds/impactBell_heavy_*.mp3',-10,.7),t+.42,v)
    elif k=='entala':poe(fx,som('impact-sounds/impactSoft_medium_*.mp3',-5),t,v);poe(fx,som('impact-sounds/impactWood_medium_*.mp3',-15,.8),t+.02,v)
def lufs(x):
    p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-af','ebur128','-f','null','-'],input=x.astype('<f4').tobytes(),capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',p)[-1])
def nivela(x):
    """todas as vozes com o mesmo volume percebido, e as frases de cada uma também parecidas entre si"""
    x=sosfiltfilt(butter(2,85,'high',fs=SR,output='sos'),x,axis=0).astype(np.float32);x=x+.35*sosfiltfilt(butter(1,[2200,6000],'band',fs=SR,output='sos'),x,axis=0).astype(np.float32)
    x=x.astype(np.float64);med=lambda v,n:np.maximum(uniform_filter1d(v,int(n*SR)),0)
    for jan,forca in((1.2,.85),(.28,.5)):   # primeiro frase por frase, depois sílaba por sílaba
        x=x/np.sqrt((x[np.abs(x)>.02*np.abs(x).max()]**2).mean());p=x[:,0]**2;fala=(med(p,.05)>.01).astype(np.float64);e=np.sqrt(med(p*fala,jan)/np.maximum(med(fala,jan),.08))
        g=uniform_filter1d(np.clip((1/np.maximum(e,.12))**forca,.5,2.8),int(.12*SR));x=x*g[:,None]
    x=np.tanh(x/3.2)*3.2;return (x*10**((-20-lufs(x*.1))/20)*.1).astype(np.float32)
import re
for o in T['ord']:poe(vo,nivela(abre(f"{voz}/{o['id']}.mp3",1)),o['fala'])
# música: volume FIXO, não reage à voz. As partes fortes e fracas dela são igualadas até a edit, que cai na segunda explosão
m=abre(mus);vira=next(e['t'] for e in T['ev'] if e['tipo']=='edit');ref=float(sys.argv[6]) if len(sys.argv)>6 and sys.argv[6][0]!='-' else 103.07;i0=int((ref-vira)*SR);m=m[i0:i0+N];m=np.pad(m,((0,N-len(m)),(0,0)))
pronta='--pronta' in sys.argv   # música já arranjada e nivelada (arranjo_nave.py)
if pronta:m=abre(mus);m=np.pad(m[:N],((0,max(0,N-len(m))),(0,0)))
iv=int(vira*SR);a,b=m[:iv],m[iv:];e=np.sqrt(uniform_filter1d((a.astype(np.float64)**2).mean(1),int(5*SR),mode='nearest'));nv_=float(sys.argv[sys.argv.index('--nivel')+1]) if '--nivel' in sys.argv else 1;a=a/np.maximum(e,.05)[:,None]**nv_;a=a/np.sqrt((a**2).mean())   # nivel<1 deixa a música respirar (subida antes da edit)
s_=lambda x,f:sosfiltfilt(butter(1,f,'band',fs=SR,output='sos'),x,axis=0);a=a-.45*s_(a,[350,3500])   # espaço fixo pra voz, igual do começo ao fim
M=np.concatenate([a*MUS,b/np.sqrt((b**2).mean())*MUS*(float(sys.argv[sys.argv.index('--edit')+1]) if '--edit' in sys.argv else 4.4)]);M=fade(M,.6,.10)
if pronta:M=m
# --musica-em ID: sem música até esse personagem; ela entra direto na batida mais próxima do começo da fala
if '--musica-em' in sys.argv:
    q=sys.argv[sys.argv.index('--musica-em')+1];f0=next(o['fala'] for o in T['ord'] if o['id']==q);BT=.5368;ent=vira-round((vira-f0)/BT)*BT;ie=int(ent*SR)
    j=int(ent*1000);k=j-90+int(np.argmax(np.diff(np.sqrt(uniform_filter1d((M.astype(np.float64)**2).mean(1),240))[::48])[j-90:j+90]));ie=k*48-240
    M[:ie]=0;M[ie:ie+144]*=np.linspace(0,1,144)[:,None];print('fala',f0,'batida',round(ent,3),'música entra',ie/SR)
if '--sem-musica' in sys.argv:M=M*0
for e in T['ev']:   # a música sai na parte de um personagem e volta de uma vez na batida
    if e['tipo']=='musicaFora':i,j,k=int(e['t']*SR),int(e['ate']*SR),int(.35*SR);M=M.copy();M[i:i+k]*=np.linspace(1,0,k)[:,None];M[i+k:j]=0;M[j:j+240]*=np.linspace(0,1,240)[:,None]
for e in T['ev']:   # silêncio de verdade: nada além da voz
    if e['tipo']=='mudo':
        i=int(e['t']*SR);k=int(.05*SR);q=np.zeros((N,1),np.float32);q[:i]=1;q[i-k:i,0]=np.linspace(1,0,k);M=M*q;fx=fx*q;amb=amb*q
for e in T['ev']:   # grito: perto no começo, vai sumindo com a subida da câmera e fica atrás da fala
    if e['tipo']=='nao':poe(globals().setdefault('vo2',np.zeros_like(vo)),nivela(abre(f'{voz}/nao.mp3',1))*.42,e['t'],1)
    if e['tipo']=='grito':
        x=nivela(abre(f'{voz}/grito.mp3',1))*1.05;i=int(e['t']*SR);x=x[:N-i];tt=np.arange(len(x))/SR+e['t'];u=np.clip((tt-e['sobe'])/(e['ate']-e['sobe']),0,1)
        d=np.clip(u/.8,0,1);lg=grave(x,900);x=x*(1-d[:,None]**.5)+lg*d[:,None]**.5;g=10**(-(21*np.clip(u/.10,0,1)+30*d)/20)
        for a,v in((0,1),(.19,.16),(.41,.08)):poe(vo2:=globals().setdefault('vo2',np.zeros_like(vo)),(x*(g*v)[:,None]).astype(np.float32),e['t']+a)
        k=int(.45*SR);M=M.copy();M[-k:]*=np.linspace(1,0,k)[:,None];vo2[-k:]*=np.linspace(1,0,k)[:,None]
X=vo+M+fx*.5+amb+globals().get('vo2',0);X=np.tanh(X*1.02)
import wave;w=wave.open(out+'.t.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(X,-1,1)*32767).astype('<i2').tobytes());w.close()
import re;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',out+'.t.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.t.wav','-af',f'volume={-14-I:.2f}dB,alimiter=limit=.86:attack=3:release=60:level=0','-ar',str(SR),out],check=True);subprocess.run(['rm',out+'.t.wav'])
V=vo;db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voz',db(V[np.abs(V)>.005]),'música',db(M),'efeitos',db(fx))
