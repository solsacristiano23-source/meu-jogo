"""Gera as vozes (em paralelo) e o tempo de cada palavra. uso: voz.py ep.json pasta"""
import asyncio, json, os, sys, certifi
# atrás de proxy: use o certificado apontado por SSL_CERT_FILE
if os.environ.get("SSL_CERT_FILE"): certifi.where=lambda: os.environ["SSL_CERT_FILE"]
import edge_tts
ep=json.load(open(sys.argv[1])); out=sys.argv[2]
async def um(f):
    v=ep['vozes'][f['quem']]
    for tent in range(4):
        try:
            pal=[]
            c=edge_tts.Communicate(f['texto'],v['voz'],rate=v['rate'],pitch=v['pitch'],boundary='WordBoundary')
            with open(f"{out}/{f['id']}.mp3",'wb') as h:
                async for x in c.stream():
                    if x['type']=='audio': h.write(x['data'])
                    elif x['type']=='WordBoundary': pal.append([x['offset']/1e7,x['duration']/1e7,x['text']])
            json.dump(pal,open(f"{out}/{f['id']}.json",'w'),ensure_ascii=False)
            return f['id'],round(pal[-1][0]+pal[-1][1],2),len(pal)
        except Exception as e: err=e; await asyncio.sleep(2)
    raise err
async def main():
    for r in await asyncio.gather(*map(um,ep['falas'])): print(*r)
asyncio.run(main())
