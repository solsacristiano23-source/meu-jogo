"""Segunda geração das skins das IAs, em cima da base de skins.py. uso: skins2.py pasta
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
    D(s,CAB,'f',['.0..0.','.G....','.G.GG.','......','G....G','.GGGG.'],dict(G=G,**{'0':'0f2a20'}),'G',1,1)
    s.tudo(CHA,lambda f,x,y:Mc if f=='f' and(y==0 or x in(0,7)) else M if f=='f' and y==7 else Mc if(f,x) in(('e',7),('d',0)) or f in'cb' and y==7 else None,.02)
    D(s,CHA,'f',['g'],{'g':O},'g',6,7);D(s,CHA,'c',['.oooooo.','.oOOOOo.'],{'o':O,'O':Oc},'',0,3)                       # fita dourada no topo
    for f in'ed':D(s,CAB,f,['kkkk','....','kkkk','....','kkkk'],{'k':Me},'',2,2)
    D(s,CAB,'t',['..gggg..','.gWWWWg.','.gkWkWg.','.gWWWWg.','..ggg...','..g.....'],{'g':g,'W':'0b1d16','k':G},'k',0,1)          # balão de conversa na nuca
    s.tudo(COR,lambda f,x,y:F,.05)
    D(s,COR,'f',['FFWWWWFF','FVBWWBVF','FVBggBVF','FVBWWBVF','FVVWWVVF','FVvOVVvF','FVVVVvVF','FVvOVVVF','FVVVVvVF','FVvOVVVF','FFVVVVFF','FFFFFFFF'],dict(F=F,W=W,V=V,v=Vc,B=g,g=G,O=Oc),'g')
    D(s,JAQ,'f',['LL....LL','LL....LL','LL....LL','FL....LF','FLL..LWF','FFL..LGF','FF....FF','FF....FF','FF....FF','LF....FL','F......F'],dict(L=Ce,F=F,W=W,G=G),'G')
    D(s,JAQ,'f',['OO','.O','..O'],{'O':Oc},'',2,8)                                                                    # corrente do relógio
    s.face(JAQ,'t',lambda x,y:Ce if y==0 or x in(0,7) and y>8 else F,.04)
    D(s,JAQ,'t',['..gg..','.g..g.','g.gg.g','g.gg.g','.g..g.','..gg..'],{'g':g},'g',1,2)                                   # nó de seis lados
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

def deepseek():   # a cabeça de monitor virou uma baleia; jaqueta de seleção com onda, estrela e calculadora no braço
    s=Skin(4);A,Ac,Ae='2f63ea','5f8dff','1b3fae';B,Bc='eef3fb','c7d5ea';R,Re,Y='d8202a','9c1019','ffd23a';C='8fe3ff'
    s.tudo(CAB,lambda f,x,y:'08264f' if f=='f' else A if f=='c' or(f in'edt' and y<5) else B,.03)
    D(s,CAB,'f',['aaaaaa','.C..C.','.C..C.','......','..cc..','wWwWWw'],dict(a='0c3a78',C=C,c='4fb4ff',w='12498f',W='1d64b8'),'Cc',1,1)
    s.tudo(CHA,lambda f,x,y:(Ac if y==0 else A if y<5 else B if y<7 else Bc) if f=='f' and(x in(0,7) or y in(0,7)) else(Ac if y<5 else B) if(f,x) in(('e',7),('d',0)) else Ac if f=='c' and y==7 else None,.02)
    for f,m in(('e',0),('d',1)):   # perfil da baleia: olho, bochecha e sulcos da barriga
        L=['.a..a...','........','.....Kw.','.....KK.','bbbbbb..','l.l.l...','.l.l.l..','l.l.l...'];L=[l[::-1] for l in L] if m else L
        D(s,CAB,f,L,dict(a=Ac,K='0a1226',w='ffffff',b=Ae,l=Bc))
    D(s,CAB,'c',['........','.a....a.','...kk...','..kCCk..','...kk...','.a....a.'],dict(a=Ac,k=Ae,C=C),'C')               # espiráculo
    D(s,CHA,'c',['.C..C.','..CC..'],{'C':C},'C',1,3)
    D(s,CAB,'t',['...aa...','...aa...','..aaaa..','.aa..aa.','aa....aa'],{'a':Ae},'',0,0)                                   # cauda subindo
    s.tudo(COR,lambda f,x,y:Re if y==11 else '1a2f66',.05)
    D(s,COR,'f',['BBbbbbBB','BBbbbbBB','BBbbbbBB','BBbbbbBB'],dict(B=B,b='1a2f66',Y=Y))
    J=lambda f,x,y:(B if y<4 else R if y==4 else Y if y==5 else R if y<8 else Re if y==11 else B)
    s.face(JAQ,'f',lambda x,y:J('f',x,y) if x in(0,1,6,7) else None,.03)
    for f in'ed':s.face(JAQ,f,lambda x,y:J(f,x,y),.03)
    s.face(JAQ,'t',lambda x,y:J('t',x,y) if y!=5 and not 4<=y<8 else B,.03)
    D(s,JAQ,'t',['A......A','AA.YY.AA','.AAYYAA.','..AAAA..','...AA...','a..AA..a','WaaAAaaW','AAAAAAAA'],dict(A=A,a=Ac,W=C,Y=Y),'',0,3)   # cauda mergulhando na onda
    D(s,JAQ,'f',['RRRRRRRR','.RRRRRR.','..eRRe..','..RR.R..','..R..RR.','..R...R.'],dict(R=R,e=Re));D(s,JAQ,'t',['RRRRRRRR'],{'R':R})                          # lenço vermelho
    for f in'ed':D(s,JAQ,f,['RRRR'],{'R':R})
    membros(s,lambda f,x,y:J(f,x,y) if y<9 else A if y<11 else Ac,lambda f,x,y:'16275a' if y<8 else(A if(x+(y==8))%2 or y>8 else C) if y<10 else B)
    for P in(BD,BE):D(s,P,'f',['a..a'],{'a':Ae},'',0,11);tinge(s,P,'c',[(x,y) for x in range(4) for y in range(4)],B)
    s.tudo(ME,lambda f,x,y:'20242e' if 5<y<10 and(f=='f' or f=='d') else None,.03,'fd');D(s,ME,'d',['CCCC','k.kR','k.kY','kkkY'],dict(C=C,k='8a93a8',R='ff6a5a',Y=Y,**{'.':'5a6276'}),'C',0,6);D(s,ME,'f',['CCCC','k.k.','.k.k','k.k.'],dict(C=C,k='8a93a8'),'C',0,6)
    for P,a in((PD,'e'),(PE,'d')):tinge(s,P,a,[(1,y) for y in range(8)],Y);tinge(s,P,a,[(2,y) for y in range(8)],R);D(s,P,'f',['.RR.','.bb.'],{'R':R,'b':Bc},'',0,10)
    return s.i

def rosto_gemini(s):
    M,Mc,Ms='e9e2f5','ffffff','b7a9d2';Az,Ro='4b8dff','ff5fb0'
    s.tudo(CAB,lambda f,x,y:'140b2e' if f=='f' else M,.03)
    D(s,CAB,'f',['.b..p.','bwbpwp','.b..p.','......','.v..v.','..vv..'],dict(b=Az,p=Ro,w='ffffff',v='d9a6ff'),'bpwv',1,1)       # olhos de brilho, um de cada cor
    s.face(CHA,'f',lambda x,y:mix(Az,Ro,x/7) if x in(0,7) or y in(0,7) else None,.0)
    s.tudo(CHA,lambda f,x,y:Az if(f,x)==('e',7) else Ro if(f,x)==('d',0) else mix(Az,Ro,x/7) if f in'cb' and y==7 else None,.0,'edcb')
    for f,c,e in(('e',Az,'2458c4'),('d',Ro,'c22d7e')):   # fone de gamer, uma concha de cada cor
        s.face(CHA,f,lambda x,y:(c if x in(7,) and f=='e' or x==0 and f=='d' else None) if not(1<x<6 and 1<y<7) else(e if x in(2,5) and y in(2,6) else 'ffffff' if 2<x<5 and 3<=y<=5 and(x+y)%2 else c),.0)
        D(s,CHA,f,['..kk..','..kk..'],{'k':'3a2f55'},'',1,0)
    D(s,CHA,'c',['.b....p.','bbb..ppp','kkkkkkkk','kkkkkkkk'],dict(b=Az,p=Ro,k='3a2f55'),'',0,1)                                      # arco e orelhinhas
    D(s,CAB,'t',['...bp...','..bbpp..','.bbwwpp.','..bbpp..','...bp...'],dict(b=Az,p=Ro,w='ffffff'),'bpw',0,2)

def gemini():   # gêmeas numa só: metade azul, metade rosa, e uma estrela onde as duas se encontram
    s=Skin(5);rosto_gemini(s);Az,Azc,Aze='3f7df5','8fb8ff','2553b8';Ro,Roc,Roe='f2559f','ffa6cf','b52f73';L,W='cdbdf0','fbf8ff'
    lado=lambda f,x,w:(x<w//2) if f in'fcb' else(x>=w//2) if f=='t' else f=='e'
    s.tudo(COR,lambda f,x,y:(Az if lado(f,x,8) else Ro) if y<9 else L,.03)
    D(s,COR,'f',['WWl..lWW','..Wl.W..'.replace('l','W')],{'W':W,'l':L})
    D(s,JAQ,'f',['c.WWWW.d','...ww...','...ww...','..wwww..','wwwwwwww','..wwww..','...ww...','...ww...','aaaarrrr'],dict(c=Azc,d=Roc,W=W,w='ffffff',a=Aze,r=Roe))
    s.face(JAQ,'t',lambda x,y:(Roe if x<4 else Aze) if y==8 else(Roc if x<4 else Azc) if y<3 and 0<x<7 else None,.03);D(s,JAQ,'t',['...ww...','..wwww..','wwwwwwww','..wwww..','...ww...'],{'w':'ffffff'},'',0,3)
    for f,c,e in(('e',Azc,Aze),('d',Roc,Roe)):s.face(JAQ,f,lambda x,y:e if y==8 else c if x==1 and y<8 else None,.02)
    for P,c,k,e in((BD,Az,Azc,Aze),(BE,Ro,Roc,Roe)):
        s.tudo(P,lambda f,x,y:mix(c,'cdbdf0',max(0,y-2)/8) if y<9 else e if y==9 else W,.02)
        a='e' if P is BD else 'd';D(s,P,a,['.w..','www.','.w..','...w'],{'w':'ffffff'},'w',0,2);D(s,P,'f',['c.c.'],{'c':e},'',0,11)
    s.tudo(MD,lambda f,x,y:Azc if f in LADO and y in(7,8) and(x+y)%2 else None,.0,LADO);s.tudo(ME,lambda f,x,y:Roc if f in LADO and y in(7,8) and(x+y)%2 else None,.0,LADO)
    for P,C,m,t in((PD,CD,Az,Ro),(PE,CE,Ro,Az)):          # meia da própria cor, tênis da cor da outra
        s.tudo(P,lambda f,x,y:'5a4a86' if y<3 else M_ if y<9 and(M_:=(W if y%2 else m)) else W if y==11 else t,.02)
        s.tudo(C,lambda f,x,y:(mix('ffffff',L,y/4) if y<4 else(m if x%2 else L)) if y<5 and f in LADO else None,.02,LADO)      # saia plissada
        D(s,P,'f',['.WW.'],{'W':W},'',0,10)
    return s.i
def gemini_pijama():
    s=Skin(5);rosto_gemini(s);W='fbf8ff'
    def pj(azul,x,y):return 'fff0a0' if(x*3+y*5)%13==0 else 'ffffff' if(x*5+y*2)%17==0 else('5c86ee' if azul else 'ee7fb8')
    s.tudo(COR,lambda f,x,y:pj((x<4) if f in'fcb' else(x>=4) if f=='t' else f=='e',x,y) if y<11 else W,.02)
    D(s,COR,'f',['WW.pp.WW','.WWppWW.','...WW...','...Yb...','...WW...','...Yb...','...WW...','...Yb...','...WW...'],dict(W=W,p='f3dff0',Y='ffd86a',b=W))
    D(s,JAQ,'f',['yy','y.','yy'],{'y':'ffe27a'},'y',5,3);D(s,JAQ,'t',['.yyy..','yy....','yy..w.','yy....','.yyy..'],{'y':'ffe27a','w':'ffffff'},'yw',1,3)            # lua
    for P,a in((BD,1),(BE,0)):s.tudo(P,lambda f,x,y:pj(a,x,y) if y<8 else W if y==8 else 'f1ebfb',.02)
    for P,C,a in((PD,CD,1),(PE,CE,0)):
        s.tudo(P,lambda f,x,y:pj(a,x+1,y) if y<8 else W if y==8 else('ffc2de' if a else 'bcd2ff'),.02);D(s,P,'f',['K..K','.pp.'],{'K':'2a1c38','p':'ff6fae'},'',0,10)
        s.tudo(C,lambda f,x,y:(W if y==9 and x in(0,3) else None) if f=='f' else None,.02,'f')                                    # pantufa de coelho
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
    D(s,COR,'t',['...cc...','.c.cc.c.','..cccc..','cccccccc','..cccc..','.c.cc.c.','...cc...'],{'c':Cr},'',0,4)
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
    D(s,COR,'f',['kkaaaakk','kaaaaaLk','aaccccLa','acZaaLZa','acaaLLca','acaLLaca','aZLLaaca','aLLcccaa','LLaaaaak','Laccccak','bbbZZbbb','kkkkkkkk'],dict(a=A,c=Ac,Z=Z,L=L,k=Ae,b='3a2a1c'),'L')   # o corte do símbolo
    D(s,COR,'f',['kkkkkkkk'],{'k':K},'',0,11)
    P_=lambda f,x,y:(Fc if(x*3+y*2)%4==0 else F) if y<2 or y==2 and(x*5)%3==0 else None
    s.tudo(JAQ,lambda f,x,y:P_(f,x,y),.08,LADO)                                                                                                  # gola de pelo
    s.face(JAQ,'t',lambda x,y:P_('t',x,y) or(Nc if x in(1,4,6) else Ne if x in(0,7) else N),.06);D(s,JAQ,'t',['..LLL.L','.L...L.','.L..L.L','.L.L..L','..L...L','.L.LLL.'],{'L':Zc},'',0,4)
    for f,x_ in(('e',0),('d',3)):s.face(JAQ,f,lambda x,y:P_(f,x,y) or(N if x==x_ else None),.06)
    membros(s,lambda f,x,y:A if y<4 or f=='c' else Ae if y<6 else A if y<10 else K,lambda f,x,y:Ae if y<4 else A if y<11 else K)
    for P,a in((BD,'e'),(BE,'d')):
        for f in LADO:tinge(s,P,f,[(x,6) for x in range(4)]+[(x,9) for x in range(4)],Z)
        D(s,P,'f',['.cc.','.cc.'],{'c':Ac},'',0,7);D(s,P,'f',['Z.Z.'],{'Z':Ac},'',0,10)
    s.tudo(MD,lambda f,x,y:(Zc if y==3 else Ac if y<3 else None) if f in LADO else Ac,.05,'efdtc');D(s,MD,'e',['.Z.Z','Z.Z.','.Z.Z'],{'Z':Zc},'',0,0);D(s,MD,'c',['Z..Z','.ZZ.','.ZZ.','Z..Z'],{'Z':Zc},'')       # ombreira de espinhos
    s.tudo(ME,lambda f,x,y:(Fc if(x+y*3)%4==0 else F) if f=='c' or f in LADO and(y<2 or y==2 and x%2) else None,.08,'efdtc')                                       # o outro ombro é pelo
    s.tudo(MD,lambda f,x,y:A if f in LADO and y in(7,8) else None,.05,LADO);s.tudo(ME,lambda f,x,y:L_ if(L_:=None) else(A if f in LADO and y in(7,8) else None),.05,LADO);D(s,ME,'d',['..L.','.L..'],{'L':L},'L',0,7);D(s,ME,'f',['...L','..L.'],{'L':L},'L',0,7)
    for P,C in((PD,CD),(PE,CE)):
        D(s,P,'f',['kZZk','ZccZ','.ZZ.'],dict(k=A,Z=Z,c=Zc),'',0,4);D(s,P,'f',['.c..','.c..'],{'c':Ac},'',0,8);[tinge(s,P,f,[(x,10) for x in range(4)],Ac) for f in LADO]
        s.face(C,'t',lambda x,y:(Nc if x==1 else N) if y<(9,6,8,5)[x if C is CD else 3-x] else None,.06)                                              # barra rasgada
    return s.i
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True)
    for n,f in dict(chatgpt=chatgpt,deepseek=deepseek,gemini=gemini,gemini_pijama=gemini_pijama,claude=claude,grok=grok).items():
        s=Skin(9);s.i=f();acaba(s,liso=('tronco','braco','perna') if n=='grok' else ('perna',) if n=='gemini' else ());s.i.save(f'{sys.argv[1]}/{n}.png')
