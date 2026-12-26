"""Vozes do Google AI Studio. uso: GEMINI_CHAVES=arquivo_com_uma_chave_por_linha voz_gemini.py ep.json pastaReferencia saida [ids]
A pasta de referência (feita por voz.py) dá o tempo de cada palavra; o alinhamento (DTW) leva esses tempos para a voz nova."""
import sys,json,os,base64,subprocess,time,urllib.request,urllib.error,numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.fftpack import dct
ep=json.load(open(sys.argv[1]));ref,out=sys.argv[2:4];so=sys.argv[4].split(',') if len(sys.argv)>4 else None
CH=[l.strip() for l in open(os.environ['GEMINI_CHAVES']) if l.strip() and l[0]!='#'];MOD=ep.get('modeloVoz','gemini-3.1-flash-tts-preview');SR=24000;os.makedirs(out,exist_ok=True)
def fala(f,i):
    v=ep['vozesGemini'][f['quem']]
    en=ep.get('idioma')=='en';perfil=(f"American character. {v['jeito']}","real conversation, natural General American accent, not an announcer",'fast') if en else (f"Personagem brasileiro. {v['jeito']}","conversa de verdade, sotaque brasileiro natural, nada de tom de locutor",'rápido')
    corpo={'contents':[{'parts':[{'text':f"# AUDIO PROFILE\n{perfil[0]}\n\n### DIRECTOR'S NOTES\nStyle: {perfil[1]}.\nPace: {v.get('passo',perfil[2])}.\n\n#### TRANSCRIPT\n{f['texto']}"}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':v['voz']}}}}}
    err=''
    for n in range(6):
        rq=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MOD}:generateContent',json.dumps(corpo).encode(),{'Content-Type':'application/json','x-goog-api-key':CH[(i+n)%len(CH)]})
        try:
            r=json.load(urllib.request.urlopen(rq,timeout=90));p=r['candidates'][0]['content']['parts'][0]['inlineData'];b=base64.b64decode(p['data'])
            if b[:4]==b'RIFF':b=subprocess.run(['ffmpeg','-v','error','-i','-','-f','s16le','-ac','1','-ar',str(SR),'-'],input=b,capture_output=True,check=True).stdout
            return np.frombuffer(b,np.int16).astype(np.float32)/32768
        except urllib.error.HTTPError as e:err=f'{e.code} {e.read()[:300]}'
        except (KeyError,OSError) as e:err=repr(e)
        time.sleep(2+3*n)
    raise SystemExit(f"{f['id']}: {err}")
def apara(x):
    m=np.abs(x)>.012*max(1e-6,np.abs(x).max())/.5;i=np.flatnonzero(m);return x[max(0,i[0]-int(.04*SR)):i[-1]+int(.18*SR)]
def abre(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
H=240;Nf=600
def tracos(x):
    n=1+(len(x)-Nf)//H;q=np.stack([x[i*H:i*H+Nf] for i in range(n)])*np.hanning(Nf);P=np.abs(np.fft.rfft(q,1024))**2;fr=np.fft.rfftfreq(1024,1/SR)
    mel=lambda f:2595*np.log10(1+f/700);c=np.linspace(mel(80),mel(7600),30);B=np.maximum(0,1-np.abs(mel(fr)[None]-c[1:-1,None])/(c[1]-c[0]));E=np.log(P@B.T+1e-7);C=dct(E,axis=1,norm='ortho')[:,1:14]
    e=np.log(P.sum(1)+1e-7);voz=(e>np.percentile(e,97)-7).astype(float)
    C=(C-C[voz>0].mean(0))/C[voz>0].std(0);C*=voz[:,None];d=np.gradient(C,axis=0)*1.5;return np.hstack([C,d,voz[:,None]*4])
def alinha(a,b):
    A,B=tracos(a),tracos(b);D=np.sqrt(np.maximum(0,(A**2).sum(1)[:,None]+(B**2).sum(1)[None]-2*A@B.T));n,m=D.shape;K=np.full((n+1,m+1),1e18);K[0,0]=0;T=np.zeros((n+1,m+1),np.int8)
    for i in range(1,n+1):
        for j in range(1,m+1):
            z=(K[i-1,j-1],K[i-1,j]+.6,K[i,j-1]+.6);k=0 if z[0]<=z[1] and z[0]<=z[2] else 1 if z[1]<=z[2] else 2;K[i,j]=D[i-1,j-1]+z[k];T[i,j]=k
    i,j=n,m;L={}
    while i>0 and j>0:
        L.setdefault(i-1,[]).append(j-1);k=T[i,j];i-=k!=2;j-=k!=1
    xs=sorted(L);return lambda t:float(np.interp(t*SR/H,xs,[np.mean(L[q]) for q in xs])*H/SR)
def um(a):
    i,f=a;bruto=f"{out}/{f['id']}.bruto.npy"  # o limite grátis é de 10 falas por dia: guarda o original
    if not os.path.exists(bruto):np.save(bruto,fala(f,i))
    x=apara(np.load(bruto));r=ep['vozesGemini'][f['quem']].get('ritmo',1);gr=ep['vozesGemini'][f['quem']].get('grave',1);w=f"{out}/{f['id']}"
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'asetrate={int(SR*gr)},aresample={SR},atempo={r/gr:.4f}'+(',bass=g=1.5:f=140:w=.7' if gr<1 else ''),'-b:a','192k',w+'.mp3'],input=x.tobytes(),check=True)
    x=abre(w+'.mp3');g=alinha(abre(f"{ref}/{f['id']}.mp3"),x);P=[];ant=0
    # começo de frase: gruda no instante exato em que o som volta depois da pausa
    en=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same'))[::240];lig=en>.035*np.percentile(en,97);ini=[k/100 for k in range(8,len(lig)) if lig[k] and not lig[k-8:k].any()];tk=f['texto'].split()
    for n,(t,d,p) in enumerate(json.load(open(f"{ref}/{f['id']}.json"))):
        q=g(t)
        if n and len(tk)>n and tk[n-1][-1] in '.,!?:' and ini:
            z=min(ini,key=lambda v:abs(v-q))
            if abs(z-q)<.24:q=z
        s=max(ant,q);e=max(s+.05,g(t+d));P.append([round(s,3),round(e-s,3),p]);ant=s+.03
    json.dump(P,open(w+'.json','w'),ensure_ascii=False);return f['id'],f'{len(x)/SR:.2f}s',f'(antes {json.load(open(ref+"/"+f["id"]+".json"))[-1][0]:.2f})'
if __name__=='__main__':
    with ThreadPoolExecutor(3) as p:
        for r in p.map(um,[(i,f) for i,f in enumerate(ep['falas']) if not so or f['id'] in so]):print(*r,flush=True)
