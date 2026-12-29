"""Prende o tempo do vídeo na batida da música: cada fala acaba numa meia batida e a virada cai na fala pedida.
uso: grade.py ep.json pastaVozes bpm idDaVirada '{"id":[segundos antes da fala, batidas no total ou 0]}' segundosDepoisDoFim"""
import sys,json,math
f,v,bpm,vira,alvo,cauda=sys.argv[1:7];d=json.load(open(f));B=60/float(bpm);alvo=json.loads(alvo);D={};A={}
def dur(i):w=json.load(open(f'{v}/{i}.json'))[-1];return w[0]+w[1]
ids=[q['id'] for q in d['falas']];k=ids.index(vira);tot=0
for i in ids[:-1]:
    a,n=alvo.get(i,[.08,0]);x=a+dur(i);n=n or math.ceil((x+.10)/(B/2))/2
    if n*B-x<.04:raise SystemExit(f'{i}: não cabe em {n} batidas ({x:.2f} s)')
    A[i]=a;D[i]=n*B-x;tot+=n*B;print(i,n,'batidas, sobra',round(D[i],2),'fim',round(tot,2))
u=ids[-1];A[u]=alvo.get(u,[.5,0])[0]
for q in d['falas']:
    q['antes']=round(A[q['id']],4)
    if q['id'] in D:q['depois']=round(D[q['id']],4)
d['edit']={'antes':float(cauda)-.12,'batida':.0001,'n':1};d['bpm']=float(bpm);d['vira']=vira;json.dump(d,open(f,'w'),ensure_ascii=False,indent=1);print('total',round(tot+A[u]+dur(u)+float(cauda),2))
