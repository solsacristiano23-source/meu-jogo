"""Encurta as falas: corta pausas longas e acelera sem mudar o tom, levando junto o tempo das palavras.
uso: aperta.py ep.json pastaVoz saida   (no JSON, "aperta": {"id": {"vel":1.1,"pausa":0.2,"guarda":[[palavra, segundos]]}})"""
import sys,json,subprocess,os,numpy as np
ep=json.load(open(sys.argv[1]));V,O=sys.argv[2:4];SR=24000;os.makedirs(O,exist_ok=True)
for f in ep['falas']:
    c=ep['aperta'].get(f['id'],{});vel=c.get('vel',1);P=c.get('pausa',.2);x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f"{V}/{f['id']}.mp3",'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    W=json.load(open(f"{V}/{f['id']}.json"));e=np.sqrt(np.convolve(x**2,np.ones(720)/720,'same'))[::240];on=e>.06*np.percentile(e,98)
    # trechos calados: começo e fim em segundos
    S=[];i=0
    while i<len(on):
        if on[i]:i+=1;continue
        j=i
        while j<len(on) and not on[j]:j+=1
        S.append([i/100,j/100]);i=j
    J=[]                                                  # estalo ou respiro curto entre dois silêncios conta como silêncio
    for a,b in S:
        if J and a-J[-1][1]<.07:J[-1][1]=b
        else:J.append([a,b])
    S=[[a+.03,b-.03] if a>.02 else [a,b-.04] for a,b in J if b-a>.14]
    G=[(W[k][0],s) for k,s in ((c_[0],c_[1]) for c_ in c.get('guarda',[]))]
    out=[];M=[(0,0)];t=0;pos=0
    for a,b in S:
        ini=a<=.02;fim=b>=len(on)/100-.02;q=.03 if ini else .30 if fim else next((s*vel for w,s in G if a-.15<=w<=b+.35),P*vel)
        d=b-a
        if d<=q and not any(a-.15<=w<=b+.35 for w,_ in G):continue
        h=min(d,q)/2;A=a+h if not ini else a;B=b-h if not fim else b
        if ini:B=b-min(d,q)
        if fim:A=a+min(d,q)
        y=x[int(pos*SR):int(A*SR)];out.append(y);t+=len(y)/SR;M.append((A,t));ex=max(0,q-d)
        if ex:out.append(np.zeros(int(ex*SR),np.float32));t+=ex
        M.append((B,t));pos=B
    y=x[int(pos*SR):];out.append(y);M.append((len(x)/SR,t+len(y)/SR));y=np.concatenate(out);m=lambda s:float(np.interp(s,[k[0] for k in M],[k[1] for k in M]))/vel
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={vel}','-b:a','192k',f"{O}/{f['id']}.mp3"],input=y.astype(np.float32).tobytes(),check=True)
    N=[[round(m(a),3),round(max(.05,m(a+d)-m(a)),3),w] for a,d,w in W]
    for i,(p,q) in c.get('acerta',{}).items():N[int(i)][:2]=[p,q]   # palavra que o alinhamento errou, medida no som
    json.dump(N,open(f"{O}/{f['id']}.json",'w'),ensure_ascii=False)
    print(f['id'],f'{len(x)/SR:.2f} -> {len(y)/SR/vel:.2f}',' '.join(f'{w}@{a:.2f}' for a,_,w in N))
