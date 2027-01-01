"""Transcreve áudio para conferir as falas. uso: GEMINI_CHAVES=arquivo ouve.py "pedido" arquivo.mp3 ...   (pedaços de ~15 s)"""
import sys,os,json,base64,urllib.request
K=[l.strip() for l in open(os.environ['GEMINI_CHAVES']) if l.strip() and l[0]!='#']
def ouve(f,q,m='gemini-3.5-flash-lite'):
    b=base64.b64encode(open(f,'rb').read()).decode();er=''
    c={'contents':[{'parts':[{'inlineData':{'mimeType':'audio/mp3','data':b}},{'text':q}]}],'generationConfig':{'temperature':0,'maxOutputTokens':1500}}
    for k in range(4):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',json.dumps(c).encode(),{'Content-Type':'application/json','x-goog-api-key':K[k%len(K)]}),timeout=80));return r['candidates'][0]['content']['parts'][0]['text']
        except Exception as e:er=getattr(e,'read',lambda:repr(e).encode())()[:300]
    return 'ERRO '+str(er)
for f in sys.argv[2:]:print(f,ouve(f,sys.argv[1]))
