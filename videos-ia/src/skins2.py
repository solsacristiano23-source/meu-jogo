"""Skins das IAs, em cima da base de skins.py. uso: skins2.py pasta [pasta64]
Sai em 128x128, com as logos em alta; pasta64 recebe a versão 64x64, para o Minecraft Java.
Letras dos desenhos -> cor em `pal`; as de `br` brilham (alfa 254)."""
import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'skins.py')).read().split('for n,f in dict(')[0])
def limpa(s,P):
    for f in 'efdtcb':
        x0,y0,w,h=s.org(P,f)
        for y in range(h):
            for x in range(w):s.i.putpixel((x0+x,y0+y),(0,0,0,0))
D=lambda s,P,f,L,pal,br='',x=0,y=0:s.desenho(P,f,L,pal,x,y,br)
mix=lambda a,b,k:tuple(round(p+(q-p)*k) for p,q in zip(H(a),H(b)))
TODAS='efdtcb';LADO='efdt'

def chatgpt():   # o apresentador simpático que só pensa nele: fraque, gravata-borboleta, piscadinha e relógio de ouro
    s=Skin(1);M,Mc,Me='26403a','4d776b','142420';F,Fe,Ce='16211f','0d1413','2c4640';V,Vc='1c7d5a','2aa277';W,O,Oc='f1f6f3','d9a63a','ffe08a';G,g='7dffc0','2fbf80'
    s.tudo(CAB,lambda f,x,y:'06110d' if f=='f' else M,.03)
    s.tudo(CHA,lambda f,x,y:Mc if f=='f' and(y==0 or x in(0,7)) else M if f=='f' and y==7 else Mc if(f,x) in(('e',7),('d',0)) or f in'cb' and y==7 else None,.02)
    D(s,CHA,'f',['g'],{'g':O},'g',6,7);D(s,CHA,'c',['.oooooo.','.oOOOOo.'],{'o':O,'O':Oc},'',0,3)                       # fita dourada no topo
    for f in'ed':D(s,CAB,f,['kkkk','....','kkkk','....','kkkk'],{'k':Me},'',2,2)
    D(s,CAB,'t',['kkkk','kkkk','kkkk','kkkk'],{'k':Me},'',2,2)
    s.tudo(COR,lambda f,x,y:F,.05)
    D(s,COR,'f',['FFWWWWFF','FVBWWBVF','FVBggBVF','FVBWWBVF','FVVWWVVF','FVvOVVvF','FVVVVvVF','FVvOVVVF','FVVVVvVF','FVvOVVVF','FFVVVVFF','FFFFFFFF'],dict(F=F,W=W,V=V,v=Vc,B=g,g=G,O=Oc),'g')
    D(s,JAQ,'f',['LL....LL','LL....LL','LL....LL','FL....LF','FLL..LWF','FFL..LGF','FF....FF','FF....FF','FF....FF','LF....FL','F......F'],dict(L=Ce,F=F,W=W,G=G),'G')
    D(s,JAQ,'f',['OO','.O','..O'],{'O':Oc},'',2,8)                                                                    # corrente do relógio
    s.face(JAQ,'t',lambda x,y:Ce if y==0 or x in(0,7) and y>8 else F,.04)
    for f in'ed':s.face(JAQ,f,lambda x,y:F if y<11 else Fe,.04)
    s.tudo(JAQ,lambda f,x,y:F,.04,'c')
    membros(s,lambda f,x,y:F if y<8 else W if y==8 else 'e4ece8',lambda f,x,y:'10100f' if y>9 or f=='b' else '18191d')
    for P,a in((BD,'e'),(BE,'d')):
        D(s,P,a,['L.LL','.LL.'],{'L':Ce},'',0,0);D(s,P,'f',['O'],{'O':Oc},'',1,7);D(s,P,'f',['.kk.'],{'k':'c3cec9'},'',0,10);D(s,P,'t',['k.k.'],{'k':'c3cec9'},'',0,10)
    s.tudo(ME,lambda f,x,y:(Oc if f=='d' and x in(1,2) else O) if y==8 and f in LADO else None,.02);D(s,ME,'d',['OWWO','OWWO'],{'O':O,'W':'8fe8c0'},'',0,7)  # relógio
    for P,C,a in((PD,CD,'e'),(PE,CE,'d')):
        for x in(1,2):tinge(s,P,a,[(x,y) for y in range(9)],Ce)
        for f in LADO:tinge(s,P,f,[(x,9) for x in range(4)],W)
        D(s,P,'f',['.WW.','.OO.'],{'W':W,'O':O},'',0,10);s.face(C,'t',lambda x,y:F if y<6 or y==6 and x in(1,2) else None,.05);s.face(C,a,lambda x,y:F if y<5 and(x<2 if a=='e' else x>1) else None,.05)   # abas do fraque
    return s.i

def deepseek():   # calculista e patriota: monitor claro, casaco tradicional chinês azul com nós dourados
    s=Skin(4);M,Mc,Ms='e6ebf6','ffffff','a9b6d2';A,Ac,Ae='2c49c9','4766ea','1c3191';Y,Yc='d9a433','ffdc7a';R='c4202c';K='14161f';C='8fd8ff'
    s.tudo(CAB,lambda f,x,y:'081c40' if f=='f' else M,.02)
    D(s,CAB,'f',['aaaaaa','bb..bb','.C..C.','.C..C.','......','.cccc.'],dict(a='0e2c5e',b='2f6fd0',C=C,c='4fa4ff'),'Ccb',1,1)       # sobrancelha reta, boca reta
    s.tudo(CHA,lambda f,x,y:(Mc if y==0 else Ms if y==7 else M) if f=='f' and(x in(0,7) or y in(0,7)) else Mc if(f,x) in(('e',7),('d',0)) or f in'cb' and y==7 else None,.02)
    tinge(s,CHA,'f',[(6,7)],'4fa4ff',True)
    for f in'ed':D(s,CAB,f,['bbbb','....','bbbb','....','bbbb'],{'b':'5f76b8'},'',2,2)
    D(s,CAB,'t',['bbbb','b..b','b..b','bbbb'],{'b':Ms},'',2,2);D(s,CAB,'c',['rrrr','ryyr','rrrr'],dict(r=R,y=Yc),'',2,2)                       # selo vermelho no topo
    s.tudo(COR,lambda f,x,y:A if y<11 else Ae,.03)
    s.tudo(JAQ,lambda f,x,y:(R if y==10 else A) if y<11 else Ae,.03,LADO)
    D(s,JAQ,'f',['RYYRRYYR','AAAyRAAA','AAyYYyAA','AAAAeAAA','AAyYYyAA','AAAAeAAA','AAyYYyAA','AAAAeAAA','cAAAeAAc','ccAAecAc','RRRRYYRR','AAAARYAA'],dict(R=R,Y=Yc,y=Y,A=A,e=Ae,c=Ac))
    for f in'edt':
        w=s.org(JAQ,f)[2];tinge(s,JAQ,f,[(x,0) for x in range(w)],R);tinge(s,JAQ,f,[(x,9) for x in range(w) if x%4!=1],Ac);tinge(s,JAQ,f,[(x,8) for x in range(w) if x%4==3],Ac)
    membros(s,lambda f,x,y:(R if y==0 and f=='c' else A) if y<8 else Y if y==8 else 'f3f1ea' if y==9 else M,lambda f,x,y:'1b2036' if y<9 else 'f3f1ea' if y==9 or y==11 else K)
    for P,a in((BD,'e'),(BE,'d')):
        for f in LADO:tinge(s,P,f,[(x,7) for x in range(4) if(x+(f in'ed'))%2],Ac)
        D(s,P,a,['.YY.','YRRY','YRRY','.YY.'],dict(Y=Y,R=R),'',0,2);D(s,P,'f',['s..s'],{'s':Ms},'',0,11)
    for P,C_ in((PD,CD),(PE,CE)):                                                                                                              # barra comprida do casaco
        s.tudo(C_,lambda f,x,y:(Y if y==3 else A) if y<4 and f in LADO and not(f=='f' and x==(3 if P is PD else 0)) else None,.03,LADO);D(s,P,'f',['.kk.'],{'k':'3a3f52'},'',0,10)
    return s.i

CEL=[(66,133,244),(110,120,240),(155,114,203),(217,101,112),(249,171,0)]
def grad(k):
    k=max(0,min(.999,k))*(len(CEL)-1);i=int(k);return tuple(round(a+(b-a)*(k-i)) for a,b in zip(CEL[i],CEL[i+1]))
def rosto_gemini(s,mascara=False):
    P_='efe9f8';H1,H2,H3='6b4bd8','8d6cf0','4a30a6'          # cabelo chanel roxo em volta da tela
    s.tudo(CAB,lambda f,x,y:'150f2b' if f=='f' else(H1 if f in'cedt' else P_),.05)
    D(s,CAB,'f',['......','......','.c..c.','.w..w.','p....p','..mm..'],dict(c='8fc4ff',w='f4fbff',p='e0609a',m='ff9ccb'),'cwm',1,1)
    s.face(CHA,'f',lambda x,y:H2 if y==0 else(H1 if(x+y)%3 else H2) if y==1 or y==2 and x in(1,6) else(H1 if y<6 else H3) if x in(0,7) else P_ if y==7 else None,.04)
    s.face(CHA,'c',lambda x,y:H2 if x in(4,) else(H1 if(x*2+y)%5 else H2),.04)
    for f in'edt':
        w=8;s.face(CHA,f,lambda x,y:(H2 if y<2 and x%3 else H3 if x%4==1 and y>2 else H1) if y<7 or x%3!=1 else None,.05)
    for f in'edt':s.face(CHA,f,lambda x,y:grad(x/7*.7) if y==7 and x%3!=1 else None,0)                                                          # pontas coloridas
    if mascara:D(s,CHA,'f',['llllllll','lkkllkkl'],dict(l='ffd1e6',k='7a4a78'));[tinge(s,CHA,f,[(x,0) for x in range(8)],'ffd1e6') for f in'edt']
    else:D(s,CHA,'f',['.y.','yWy','.y.'],dict(y='ffd86a',W='ffffff'),'',5,0);tinge(s,CHA,'f',[(5,2),(7,2)],H1)                                     # presilha de brilho

def gemini():   # influenciadora: jaqueta puffer branca, top preto, calça cargo e a barra nas cores da logo
    s=Skin(5);rosto_gemini(s);W,Wc,Ws='f1eff7','ffffff','cfcadf';K,Kc='1f1c2e','35304b';P_='efe9f8'
    s.tudo(COR,lambda f,x,y:K if y<8 else P_ if y==8 else Kc,.03)
    D(s,COR,'f',['PPPPPPPP','kPPPPPPk'],dict(P=P_,k=K));s.face(COR,'f',lambda x,y:grad(x/7) if y==7 else None,0);D(s,COR,'f',['ww'],{'w':'d9d4ea'},'',3,9)
    puf=lambda x,y:Ws if y%3==2 else Wc if y%3==0 else W
    s.tudo(JAQ,lambda f,x,y:(puf(x,y) if y<8 else grad(x/7) if y==8 else None) if f!='f' or x in(0,1,6,7) else None,.0,LADO)
    s.face(JAQ,'t',lambda x,y:W if 1<=y<=9 else grad(x/7) if y==10 else Wc if y==0 else None,.0);tinge(s,JAQ,'f',[(1,y) for y in range(8)]+[(6,y) for y in range(8)],Ws)
    D(s,JAQ,'f',['ww....ww'],{'w':Wc})
    membros(s,lambda f,x,y:puf(x,y) if y<8 else grad((x+(4 if f in'td' else 0))/7) if y==8 else P_,lambda f,x,y:Kc if y<8 else K if y==8 else Wc if y<11 else grad(x/3))
    for P in(MD,ME):s.tudo(P,lambda f,x,y:(Wc if y%3==0 else W) if f=='c' or f in LADO and y%3!=2 and y<6 else None,.0,'efdtc')
    for P in(BD,BE):D(s,P,'f',['p.p.'],{'p':'b18cff'},'',0,11)
    for P,C,a in((PD,CD,'e'),(PE,CE,'d')):
        for x in(1,2):tinge(s,P,a,[(x,y) for y in range(8)],K)
        for y in range(8):tinge(s,P,a,[(1 if a=='e' else 2,y)],grad(y/7))
        D(s,C,a,['kkkk','kooK'.lower(),'kkkk'],dict(k='463f63',o='6d6494'),'',0,3);D(s,P,'f',['l..l','.ll.'],{'l':Ws},'',0,9);D(s,P,'f',['.kk.'],{'k':'463f63'},'',0,4)
    return s.i
def gemini_pijama():   # a mesma, de pijama de cetim lilás e máscara de dormir na testa
    s=Skin(5);rosto_gemini(s,True);L,Lc,Ls,W='b9a4f4','d3c4ff','9880dc','fbf8ff';P_='efe9f8'
    pj=lambda x,y:'fff0b0' if(x*3+y*5)%19==0 else Lc if(x+y*2)%7==0 else L
    s.tudo(COR,lambda f,x,y:pj(x,y) if y<11 else W,.02)
    D(s,COR,'f',['WWPPPPWW','LWWPPWWL','LLWWWWLL','LLLWsLLL','LLLbsLLL','LLLWsLLL','LLLWsLLL','LLLbsLLL','LLLWsLLL','LLLWsLLL','LLLbsLLL'],dict(W=W,P=P_,L=L,s=Ls,b='ffd86a'));D(s,COR,'f',['WWW','lll'],dict(W=W,l=Lc),'',5,4)
    s.face(JAQ,'t',lambda x,y:L if 1<=y<=9 else None,.0)
    membros(s,lambda f,x,y:pj(x,y) if y<8 else W if y==8 else P_,lambda f,x,y:pj(x+2,y) if y<8 else W if y==8 else 'ffc2de')
    for P,C in((PD,CD),(PE,CE)):D(s,P,'f',['K..K','.pp.'],{'K':'2a1c38','p':'ff6fae'},'',0,10);s.tudo(C,lambda f,x,y:'ffe0ee' if y==9 and x in(0,3) else None,.02,'f')
    return s.i

def claude():   # gente boa que pensa antes: gorro de tricô, cachecol, mochilinha de carteiro e joelho remendado
    s=Skin(3);W,Ws='f3e8da','d8c6b2';T,Tc,Te='d97757','f09a78','a8502f';O,Oc,Oe='cf6a34','e58a50','964419';Cr,Cs='f5ead8','d9c5a6';M,Mc='6d4527','94643a';G='ffcf5a'
    s.tudo(CAB,lambda f,x,y:W,.03);s.face(CAB,'f',lambda x,y:'1c1220' if 2<y<7 and 0<x<7 else W,.02)
    D(s,CAB,'f',['......','.G..G.','.G..G.','......'],{'G':G},'G',1,3);D(s,CAB,'f',['Tssss.T'.replace('.','s')+'T'],{'T':Tc,'s':Ws},'',0,7)
    for f in'ed':D(s,CAB,f,['.TT.','TttT','TttT','.TT.'],{'T':T,'t':Te},'',2,3)                                                       # orelha redonda
    s.tudo(CHA,lambda f,x,y:(('33353c' if(x+y)%2 else '3d4048') if f=='c' else('4b4e58' if x%2 else '3d4048') if y==2 else('2c2e35' if x%2 else '363941') if y<2 else None),.03,'cfedt');D(s,CHA,'f',['..TttT..','...TT...'],{'T':T,'t':Tc},'',0,1)   # gorro com barra
    D(s,CHA,'c',['.CC.','CWWC','CWWC','.CC.'],{'C':Cs,'W':Cr},'',2,2)                                                                                 # pompom
    s.tudo(COR,lambda f,x,y:O if y<10 else Oe if x%2 else O,.05)
    D(s,COR,'f',['........','.w....w.','.w....w.','......w.','........','.dddddd.','.d....d.','d......d','d......d'],{'w':Cr,'d':Oe},'',0,2)              # sol de raios no peito
    s.tudo(JAQ,lambda f,x,y:(Cr if(x//2)%2==0 else T) if y<2 and f in LADO else None,.03,LADO)                                                             # cachecol listrado
    D(s,JAQ,'f',['rr','TT','rr','TT','r.'],{'r':Cr,'T':T},'',5,2);[tinge(s,JAQ,'f',[(x,y)],Mc if x%2 else M) for x,y in((0,2),(1,3),(2,4),(3,5),(4,6),(5,7),(6,8),(7,9))]
    [tinge(s,JAQ,'t',[(x,y)],Mc if x%2 else M) for x,y in((7,2),(7,3),(0,9),(0,8))]
    D(s,JAQ,'d',['MMMM','mMMm','MGGM'],{'M':M,'m':Mc,'G':G},'',0,9)
    membros(s,lambda f,x,y:O if y<7 else Cr if y==7 else W if y<10 else Ws,lambda f,x,y:'3b4d74' if y<8 else '7f92ba' if y==8 else 'e9e2d6' if y==11 else T)
    for P in(BD,BE):D(s,P,'t',['.cc.','.cc.'],{'c':Mc},'',0,4);D(s,P,'f',['s.s.'],{'s':Ws},'',0,11)                                       # cotoveleira
    for P in(MD,ME):s.tudo(P,lambda f,x,y:(Oc if x%2 else O) if y in(6,7) and f in LADO else None,.03,LADO)                               # manga dobrada
    s.tudo(CE,lambda f,x,y:(Mc if y==0 else M) if y<5 and f=='d' or y<4 and f in'ft' and x==(3 if f=='f' else 0) else None,.04,'fdt');D(s,CE,'d',['GG'],{'G':G},'',1,2)
    D(s,PD,'f',['TcT.','cTc.','TcT.'],{'T':T,'c':Cr},'',0,4)                                                                               # remendo
    for P in(PD,PE):D(s,P,'f',['.WW.','.WW.'],{'W':Cr},'',0,9)
    return s.i

def grok():   # cavaleiro da rua: armadura rachada por um corte de luz, gola de pelo, ombreira de espinho e capa rasgada
    s=Skin(2);A,Ac,Ae,K='2f3239','565b66','1b1d22','0b0c0f';Z,Zc='8f97a6','c9d1de';L='dff0ff';F,Fc='70757f','a9afba';N,Nc,Ne='1a2340','2b3a66','10162a'
    s.tudo(CAB,lambda f,x,y:A if f!='b' else K,.05)
    D(s,CAB,'f',['aaaccaaa','aaaccaaa','kkkcckkk','kLLcakLL'[:8],'kkLccLkk','aakkkkaa','cakKKkac','.akkkka.'],dict(a=A,c=Ac,k=K,K=Ae,L=L),'L')            # viseira em V, olhos inclinados
    D(s,CAB,'f',['kLLcccLL','kkLccLLk'],dict(k=K,L=L,c=Ac),'L',0,3);tinge(s,CAB,'f',[(7,3)],K);tinge(s,CAB,'f',[(5,3),(6,3)],L,True);tinge(s,CAB,'f',[(6,4)],K);tinge(s,CAB,'f',[(5,4)],L,True)
    for f,m in(('e',0),('d',1)):
        Q=['..aa.aaa','.aa.aaaa','ZZZZZZZZ','kkkkk...','.k.k....','kkkkk...','..aa....','ZZZZZZZZ'];Q=[l[::-1] for l in Q] if m else Q
        D(s,CAB,f,Q,dict(a=Ac,Z=Z,k=K))
    s.tudo(CHA,lambda f,x,y:{'c':Z if x in(3,4) else None,'t':Z if x in(3,4) and y<6 else None}.get(f),.05,'ct');D(s,CHA,'f',['cccZZccc','.ccZZcc.','...ZZ...','c......c','Z......Z','Zc....cZ','ZZc..cZZ','.ZZ..ZZ.'],dict(Z=Z,c=Ac))
    for f,m in(('e',0),('d',1)):
        Q=['Z...Z..Z','.Z.Z..Z.','........','........','......cc','.....ccZ','....cccZ','...cccZ.'];Q=[l[::-1] for l in Q] if m else Q;D(s,CHA,f,Q,dict(Z=Zc,c=Ac))
    D(s,CHA,'f',['L..','.L.'],{'L':Zc},'',6,0);D(s,CAB,'f',['kkkaakkk','kLLkkLLk','kkLkkLkk','kkkkkkkk','kkakkakk'],dict(k=K,L=L,a=Ac),'L',0,2)      # olhos inclinados e um lasco de luz no elmo
    s.tudo(COR,lambda f,x,y:Ae if y<10 else K,.06)
    D(s,COR,'f',['kkaaaakk','kaaaaaak','aaaaaaaa','aaaaaaaa','aaaaaaaa','aaaaaaaa','aaaaaaaa','aaaaaaaa','kaaaaaak','kaccccak','bbbZZbbb','kkkkkkkk'],dict(a=A,c=Ac,Z=Z,L=L,k=Ae,b='3a2a1c'),'L')   # o corte do símbolo
    D(s,COR,'f',['kkkkkkkk'],{'k':K},'',0,11)
    P_=lambda f,x,y:(Fc if(x*3+y*2)%4==0 else F) if y<2 or y==2 and(x*5)%3==0 else None
    s.tudo(JAQ,lambda f,x,y:P_(f,x,y),.08,LADO)                                                                                                  # gola de pelo
    s.face(JAQ,'t',lambda x,y:P_('t',x,y) or(Ne if x in(0,7) else N),.06);
    for f,x_ in(('e',0),('d',3)):s.face(JAQ,f,lambda x,y:P_(f,x,y) or(N if x==x_ else None),.06)
    membros(s,lambda f,x,y:A if y<4 or f=='c' else Ae if y<6 else A if y<10 else K,lambda f,x,y:Ae if y<4 else A if y<11 else K)
    for P,a in((BD,'e'),(BE,'d')):
        for f in LADO:tinge(s,P,f,[(x,6) for x in range(4)]+[(x,9) for x in range(4)],Z)
        D(s,P,'f',['.cc.','.cc.'],{'c':Ac},'',0,7);D(s,P,'f',['Z.Z.'],{'Z':Ac},'',0,10)
    s.tudo(MD,lambda f,x,y:(Zc if y==3 else Ac if y<3 else None) if f in LADO else Ac,.05,'efdtc');D(s,MD,'e',['.Z.Z','Z.Z.','.Z.Z'],{'Z':Zc},'',0,0);D(s,MD,'c',['Z..Z','.ZZ.','.ZZ.','Z..Z'],{'Z':Zc},'')       # ombreira de espinhos
    s.tudo(ME,lambda f,x,y:(Fc if(x+y*3)%4==0 else F) if f=='c' or f in LADO and(y<2 or y==2 and x%2) else None,.08,'efdtc')                                       # o outro ombro é pelo
    s.tudo(MD,lambda f,x,y:A if f in LADO and y in(7,8) else None,.05,LADO);s.tudo(ME,lambda f,x,y:L_ if(L_:=None) else(A if f in LADO and y in(7,8) else None),.05,LADO);
    for P,C in((PD,CD),(PE,CE)):
        D(s,P,'f',['kZZk','ZccZ','.ZZ.'],dict(k=A,Z=Z,c=Zc),'',0,4);D(s,P,'f',['.c..','.c..'],{'c':Ac},'',0,8);[tinge(s,P,f,[(x,10) for x in range(4)],Ac) for f in LADO]
        s.face(C,'t',lambda x,y:(Nc if x==1 else N) if y<(9,6,8,5)[x if C is CD else 3-x] else None,.06)                                              # barra rasgada
    return s.i
# logos: (skin, arquivo, caixa, face, x, y, lado) em pixels da skin; cor None = cores da própria logo; brilho = parte cheia acende
MIDIA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../midia/logos/')
LOGO=dict(
 chatgpt=[('chatgpt',CAB,'f',1,1,6,(125,255,195),1),('chatgpt',JAQ,'t',0,2,8,(232,250,242),0)],
 deepseek=[('deepseek',JAQ,'t',0,1,8,(255,255,255),0)],
 gemini=[('gemini',JAQ,'t',0,1,8,None,0)],gemini_pijama=[('gemini',JAQ,'t',0,1,8,None,0)],
 claude=[('claude',COR,'t',0,2,8,(255,240,220),0)],
 grok=[('x',COR,'f',1,2,6,(223,240,255),1),('grok',JAQ,'t',0,3,8,(236,242,255),0)])
def poe_logos(im,n,e):
    if n=='chatgpt' and e==2:      # em HD a tela toma o rosto todo, com moldura fina
        x0,y0,_,_=Skin.org(None,CHA,'f')
        for j in range(16):
            for i in range(16):im.putpixel((x0*2+i,y0*2+j),(H('5c8a7c') if j==0 else H('4d776b') if i in(0,15) else H('2c4a42') if j==15 else H('06110d'))+(255,))
    for arq,P,f,x,y,t,cor,br in LOGO[n]:
        if n=='chatgpt' and e==2 and P is CAB:P,x,y,t=CHA,.5,.5,7
        x0,y0,_,_=Skin.org(None,P,f);k=t*e;a=Image.open(MIDIA+arq+'.png').convert('RGBa').resize((k,k),Image.BOX).convert('RGBA')
        for j in range(k):
            for i in range(k):
                *c,al=a.getpixel((i,j));al=min(1,al/255*(1.25 if e==2 else 1.5))
                if al<.10:continue
                c=cor or c;p=(int((x0+x)*e)+i,int((y0+y)*e)+j);b=im.getpixel(p);im.putpixel(p,tuple(round(u+(v-u)*al) for u,v in zip(b,c))+(254 if br and al>.55 else 255,))
if __name__=='__main__':
    for d in sys.argv[1:3]:os.makedirs(d,exist_ok=True)
    for n,f in dict(chatgpt=chatgpt,deepseek=deepseek,gemini=gemini,gemini_pijama=gemini_pijama,claude=claude,grok=grok).items():
        s=Skin(9);s.i=f();acaba(s,liso=('tronco','braco','perna') if n=='grok' else ('tronco','braco') if n=='gemini' else ())
        hd=s.i.resize((128,128),Image.NEAREST);poe_logos(hd,n,2);hd.save(f'{sys.argv[1]}/{n}.png')
        if len(sys.argv)>2:
            b=s.i.copy();poe_logos(b,n,1);b.putalpha(b.getchannel('A').point(lambda a:255 if a else 0));b.save(f'{sys.argv[2]}/{n}.png')
