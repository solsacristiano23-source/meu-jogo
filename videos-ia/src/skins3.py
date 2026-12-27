"""Skins do ep05: vilões, Grok rasgado, Claude com a máscara do Grok na testa e os hologramas azuis. uso: skins3.py pasta (que já tem as skins das IAs)"""
import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'skins2.py')).read().split('# logos:')[0])
SAI=sys.argv[1]
def destino():
    s=Skin(21);V,Vc,Ve='2c6238','3c7d49','1d4427';M,Mc,Me='9aa2a9','c3cad0','666e76'
    s.tudo(CAB,lambda f,x,y:M if f=='f' else V,.04)
    D(s,CAB,'f',['MMMMMMMM','MccccccM','MkkccKkM','MkykKykM','cMMmmMMc','cMkkkkMc','cMkMMkMc','mcMMMMcm'],dict(M=M,c=Mc,k='15181a',K='15181a',y='ffb53a',m=Me),'y')
    s.tudo(CHA,lambda f,x,y:(Vc if y==0 else V) if f in'edtcb' or y==0 or x in(0,7) else None,.05)
    s.tudo(COR,lambda f,x,y:V if y<9 else Ve,.05);D(s,COR,'f',['YVVVVVVY','.YVVVVY.','..VVVV..'],dict(Y='d9a63a',V=Vc))
    s.tudo(JAQ,lambda f,x,y:'5b3b1e' if y==8 else Vc if f=='f' and x in(1,6) else None,.05,LADO);D(s,JAQ,'f',['YY'],{'Y':'ffd15c'},'',3,8)
    membros(s,lambda f,x,y:V if y<4 else M if y%3 else Me,lambda f,x,y:V if y<5 else M if y%4 else Me);return s.i
def thanos():
    s=Skin(22);R,Rc,Re='8b62b5','a57dcb','6a4593';Y,Yc='d9a520','ffd35c';A='27407c'
    s.tudo(CAB,lambda f,x,y:R,.05);D(s,CAB,'f',['........','........','.ee..ee.','.wk..kw.','...ee...','.eRRRRe.','.ekkkke.','.eRReRe.'],dict(e=Re,w='f4f0ff',k='1a1030',R=Rc))
    s.tudo(CHA,lambda f,x,y:(Yc if y==0 else Y) if (f in'edtc' and y<6) or (f=='f' and (y<2 or x in(0,7) and y<6)) else None,.05)
    s.tudo(COR,lambda f,x,y:A,.05);s.tudo(JAQ,lambda f,x,y:Y if y<3 or y==10 or (f=='f' and x in(3,4) and y<6) else None,.05,LADO)
    membros(s,lambda f,x,y:Y if y<3 else R if y<7 else Y if y<9 else R,lambda f,x,y:A if y<6 else Y);D(s,ME,'f',['rgbp'],dict(r='ff4040',g='40ff70',b='50a0ff',p='d060ff'),'rgbp',0,9);return s.i
def ultron():
    s=Skin(23);M,Mc,Me='a9b1ba','d5dbe1','59616b'
    s.tudo(CAB,lambda f,x,y:M if (x+y)%4 else Me,.03);D(s,CAB,'f',['cMMccMMc','MMcMMcMM','MmmMMmmM','mrrmmrrm','MmrMMrmM','cMMMMMMc','mrrrrrrm','.mmmmmm.'],dict(c=Mc,M=M,m=Me,r='ff3a2a'),'r')
    s.tudo(CHA,lambda f,x,y:Mc if f in'ed' and x in(3,4) and y<6 or f=='c' and x in(0,7) else None,.03)
    s.tudo(COR,lambda f,x,y:M if y%4 else Me,.04);D(s,COR,'f',['.rr.','rRRr','rRRr','.rr.'],dict(r='c8201a',R='ff6a50'),'rR',2,2)
    membros(s,lambda f,x,y:M if y%4 else Me,lambda f,x,y:M if y%4 else Me);return s.i
def vader():
    s=Skin(24);K,Kc,G='17181c','2c2e35','7a808a'
    s.tudo(CAB,lambda f,x,y:K,.05);D(s,CAB,'f',['cccccccc','ckkcckkc','kkkkkkkk','GrrkkrrG','krrGGrrk','kkGggGkk','kGgGgGGk','kGGGGGGk'],dict(c=Kc,k=K,G=G,g='0a0a0c',r='5e1418'))
    s.tudo(CHA,lambda f,x,y:(Kc if (x+y)%5==0 else K) if f in'edtc' or y<2 else None,.05)
    s.tudo(COR,lambda f,x,y:K,.05);D(s,COR,'f',['GGGG','GrbG','GgwG'],dict(G=G,r='ff4040',b='50a0ff',g='40ff70',w='ffffff'),'rbg',2,3);s.tudo(JAQ,lambda f,x,y:Kc if y==9 else None,.03,LADO)
    membros(s,lambda f,x,y:Kc if y<8 else K,lambda f,x,y:K);return s.i
def abre(n):return Image.open(f'{SAI}/{n}.png').convert('RGBA')
def rasgado():   # Grok depois da queda: terno aberto em rasgos, camisa à mostra, capuz sem um pedaço
    s=Skin(25);s.i=abre('grok');r=random.Random(5)
    for P in(JAQ,MD,ME,CD,CE):
        for f in LADO:
            x0,y0,w,h=s.org(P,f)
            for y in range(h):
                for x in range(w):
                    if s.i.getpixel((x0+x,y0+y))[3] and r.random()<.30:s.i.putpixel((x0+x,y0+y),(0,0,0,0))
    C,Cc,B='b9bfcb','dfe4ee','07080a'
    for P,f,x,y,L in((COR,'f',0,3,['.cc','cCc.','bcCc','.bc.']),(COR,'f',5,6,['.cb','cCc','bcC','.bb']),(COR,'t',1,1,['cc....','bCc...','.bCcc.','..bbCc','....bb']),(BD,'f',0,3,['cC..','bcCc','.bbc']),(BD,'e',0,5,['.cCc','ccbb']),(BE,'f',1,1,['cc.','bCc','.bb']),(BE,'d',0,4,['cC..','bcCc','..bb']),(PD,'f',0,4,['.cCb','ccb.','b...']),(PE,'f',1,6,['cC.','bcC','.bb']),(PE,'d',0,2,['cCc.','.bb.'])):D(s,P,f,L,dict(c=C,C=Cc,b=B),'',x,y)
    return s.i
def holo(n):
    i=abre(n)
    for y in range(64):
        for x in range(64):
            r,g,b,a=i.getpixel((x,y))
            if a>99:l=min(1,(.3*r+.59*g+.11*b)/255*1.15);i.putpixel((x,y),(round(8+95*l**1.5),round(52+165*l),round(120+135*l),254))
    return i
for n,f in dict(destino=destino,thanos=thanos,ultron=ultron,vader=vader).items():
    s=Skin(9);s.i=f();acaba(s);s.i.save(f'{SAI}/{n}.png')
rasgado().save(f'{SAI}/grok_rasgado.png')
for n in('chatgpt','deepseek','gemini','claude'):holo(n).save(f'{SAI}/holo_{n}.png')
