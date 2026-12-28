"""Skins das IAs, em cima da base de skins.py. uso: skins2.py pasta
64x64, formato oficial; as logos são desenhadas à mão, em relevo (camada de fora).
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
    s=Skin(1);M,Mc,Me='28332f','37443f','161d1b';F,Fe,Ce='16211f','0d1413','2c4640';V,Vc='1c7d5a','2aa277';W,O,Oc='f1f6f3','d9a63a','ffe08a';G,g='7dffc0','2fbf80'
    s.tudo(CAB,lambda f,x,y:'06110d' if f=='f' else M,.03)
    s.tudo(CHA,lambda f,x,y:Mc if f=='f' and(y==0 or x in(0,7)) else M if f=='f' and y==7 else Mc if(f,x) in(('e',7),('d',0)) or f in'cb' and y==7 else None,.02)
    D(s,CHA,'c',['.oooooo.','.oOOOOo.'],{'o':O,'O':Oc},'',0,3)                       # fita dourada no topo
    for f in'ed':D(s,CAB,f,['kkkk','....','kkkk','....','kkkk'],{'k':Me},'',2,2)
    D(s,CAB,'t',['kkkk','kkkk','kkkk','kkkk'],{'k':Me},'',2,2)
    s.tudo(COR,lambda f,x,y:F,.05)
    D(s,COR,'f',['FFWWWWFF','FVBWWBVF','FVBggBVF','FVBWWBVF','FVVWWVVF','FVvOVVvF','FVVVVvVF','FVvOVVVF','FVVVVvVF','FVvOVVVF','FFVVVVFF','FFFFFFFF'],dict(F=F,W=W,V=V,v=Vc,B=g,g=G,O=Oc),'g')
    D(s,JAQ,'f',['LL....LL','LL....LL','LL....LL','FL....LF','FLL..LWF','FFL..LGF','FF....FF','FF....FF','FF....FF','LF....FL','F......F'],dict(L=Ce,F=F,W=W,G=G),'G')
    D(s,JAQ,'f',['OO','.O','..O'],{'O':Oc},'',2,8)                                                                    # corrente do relógio
    s.face(COR,'t',lambda x,y:Ce if y==0 or x in(0,7) and y>8 else F,.04)
    for f in'ed':s.face(JAQ,f,lambda x,y:F if y<11 else Fe,.04)
    s.tudo(JAQ,lambda f,x,y:F,.04,'c')
    membros(s,lambda f,x,y:F if y<8 else W if y==8 else 'e4ece8',lambda f,x,y:'10100f' if y>9 or f=='b' else '18191d')
    for P,a in((BD,'e'),(BE,'d')):
        D(s,P,'f',['O'],{'O':Oc},'',1,7);D(s,P,'f',['.kk.'],{'k':'c3cec9'},'',0,10);D(s,P,'t',['k.k.'],{'k':'c3cec9'},'',0,10)
    s.tudo(ME,lambda f,x,y:(Oc if f=='d' and x in(1,2) else O) if y==8 and f in LADO else None,.02);D(s,ME,'d',['OWWO','OWWO'],{'O':O,'W':'8fe8c0'},'',0,7)  # relógio
    for P,C,a in((PD,CD,'e'),(PE,CE,'d')):
        for x in(1,2):tinge(s,P,a,[(x,y) for y in range(9)],Ce)
        for f in LADO:tinge(s,P,f,[(x,9) for x in range(4)],W)
        D(s,P,'f',['.WW.','.OO.'],{'W':W,'O':O},'',0,10);s.face(C,'t',lambda x,y:F if y<6 or y==6 and x in(1,2) else None,.05);s.face(C,a,lambda x,y:F if y<5 and(x<2 if a=='e' else x>1) else None,.05)   # abas do fraque
    return s.i

def deepseek():   # calculista e patriota: monitor claro, casaco tradicional chinês azul com nós dourados
    s=Skin(4);M,Mc,Ms='e6ebf6','ffffff','a9b6d2';A,Ac,Ae='2c49c9','4766ea','1c3191';Y,Yc='d9a433','ffdc7a';R='c4202c';K='14161f';C='8fd8ff'
    s.tudo(CAB,lambda f,x,y:'081c40' if f=='f' else M,.02)
    D(s,CAB,'f',['.a..b.','aWabWb','.a..b.','......','.w..w.','..ww..'],dict(a='3f9bff',b='ff5fc0',W='ffffff',w='ffe6f6'),'abWw',1,1)       # olhos de brilho e sorriso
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
def rosto_gemini(s):   # monitor branco com a estrela das quatro cores no lugar do rosto
    M,Mc,Ms='eceaf2','ffffff','b9b5c6'
    s.tudo(CAB,lambda f,x,y:'100e18' if f=='f' else M,.02)
    s.tudo(CHA,lambda f,x,y:(Mc if y==0 else Ms if y==7 else M) if f=='f' and(x in(0,7) or y in(0,7)) else Mc if(f,x) in(('e',7),('d',0)) or f in'cb' and y==7 else None,.02)
    import math,colorsys
    def cor(x,y):                                                                                                                             # gira pelas cores da logo: azul, vermelho, amarelo, verde
        a=math.degrees(math.atan2(3.5-y,x-3.5))%360;R=[(0,215,.80,1),(90,355,.76,.96),(180,404,.88,1),(270,505,.80,.74),(360,575,.80,1)]
        for p,q in zip(R,R[1:]):
            if a<=q[0]:k=(a-p[0])/90;h,t,v=(p[n]+(q[n]-p[n])*k for n in(1,2,3));return tuple(round(c*255) for c in colorsys.hsv_to_rgb(h%360/360,t,v))
    E=['..##..','.+##+.','######','######','.+##+.','..##..']                                                                       # estrela de quatro pontas, lisa na tela
    s.face(CAB,'f',lambda x,y:tuple(round(c*{'#':1,'+':.34,'.':.07}[E[y-1][x-1]]) for c in cor(x,y)) if 0<x<7 and 0<y<7 else '100e18',0)
    for f in'ed':D(s,CAB,f,['kkkk','....','kkkk','....','kkkk'],{'k':'8f8a9f'},'',2,2)
    D(s,CAB,'t',['kkkk','k..k','k..k','kkkk'],{'k':Ms},'',2,2)

def gemini():   # influenciadora: blazer branco, gola alta preta, gravata nas cores da logo, saia de pregas e bota
    s=Skin(5);rosto_gemini(s);W,Wc,Ws='efedf4','ffffff','c9c5d6';K,Kc,Kk='1b1a22','2c2a36','100f15'
    s.tudo(COR,lambda f,x,y:W if f=='t' and y<11 else K,.03)
    for y in range(1,8):s.i.putpixel((20+3,20+y),grad((y-1)/6)+(255,));s.i.putpixel((20+4,20+y),grad((y-.4)/6)+(255,))
    D(s,COR,'f',['KkkkkkkK','bbbYYbbb'],dict(K=K,k=Kc,b='3a3746',Y='e6b84a'),'',0,9)
    D(s,JAQ,'f',['WWs..sWW','WWs..sWW','WWWssWWW'.replace('ss','..'),'WWs..sWW','WWs..sWW','WWs..sWW','WWWs.sWW'.replace('s.s','..s'),'WWWs.WWW'.replace('s.','..')],dict(W=W,s=Ws))
    for f in'ed':s.face(JAQ,f,lambda x,y:W if y<8 else Ws if y==8 else None,.02)
    membros(s,lambda f,x,y:W if y<7 else Ws if y==7 else K if y==8 else 'eceaf2',lambda f,x,y:K if y<7 else Wc if y==7 else W if y<11 else Ws)
    for P,a in((BD,'e'),(BE,'d')):
        for x in range(4):s.i.putpixel((s.org(P,a)[0]+x,s.org(P,a)[1]+5),grad((x+.5)/4)+(255,))                                       # faixa colorida no braço
        D(s,P,'f',['s.s.'],{'s':'aaa6ba'},'',0,11)
    for P,C in((PD,CD),(PE,CE)):
        s.tudo(C,lambda f,x,y:(Kk if x%2 else Kc) if y<4 and f in LADO else None,.0,LADO);D(s,P,'f',['ssss'],{'s':Ws},'',0,9)          # saia e bota
    return s.i
def gemini_pijama():   # a mesma, de pijama de cetim azul com frisos brancos e pantufa de coelho
    s=Skin(5);rosto_gemini(s);W,Ws,K='9dbdf7','ffffff','ffffff'
    s.tudo(COR,lambda f,x,y:W if y<11 else Ws,.02)
    D(s,COR,'f',['KWMMMMWK','WKWMMWKW','WWKWWKWW','WWWKKWWW','WWWWKWWW','WWWWyKKK','WWWWKWWW','WWWWyWWW','WWWWKWWW','WWWWyWWW','WWWWKWWW'],dict(W=W,K=K,M='eceaf2',y='e6b84a'))
    membros(s,lambda f,x,y:W if y<7 else K if y==7 else 'eceaf2',lambda f,x,y:W if y<8 else K if y==8 else 'f7c3d8')
    for P,C in((PD,CD),(PE,CE)):D(s,P,'f',['K..K','.pp.'],{'K':'1c2340','p':'ff8fb8'},'',0,10);s.tudo(C,lambda f,x,y:'ffe6f0' if y==9 and x in(0,3) else None,.02,'f')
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

def grok():   # chefão: capuz e terno da skin base (skins/base/grok_terno.png), clareados para o corte aparecer, com os olhos inclinados
    s=Skin(2);b=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../skins/base/grok_terno.png')).convert('RGBA')
    T,Tc,Te,K='24262d','3a3d47','17181d','0c0d10';W,Wc,Wd='eef0f5','ffffff','b9bdc9';Z='9aa1b0'
    for P,k,z in((CAB,1.2,14),(CHA,1.75,16)):                                      # capuz: o mesmo desenho, em cinza que se enxerga
        for f in TODAS:
            x0,y0,w,h=s.org(P,f)
            for y in range(h):
                for x in range(w):
                    p=b.getpixel((x0+x,y0+y))
                    if p[3]:v=min(255,p[0]*k+z*(p[0]>3));s.i.putpixel((x0+x,y0+y),(round(v*.93),round(v*.96),round(min(255,v*1.08)),255))
    x0,y0,_,_=s.org(CHA,'f');[s.i.putpixel((x0+x,y0+3),(0,0,0,0)) for x in(1,2,5,6)]
    D(s,CAB,'f',['kLLkkLLk','kkLkkLkk','aakkkkaa'],dict(k='07080a',L='dff0ff',a='4d515c'),'L',0,3)
    risca=lambda x:T if x%3 else '2b2e37'                                         # risca de giz bem leve
    s.tudo(COR,lambda f,x,y:risca(x) if f in LADO else T,.02)
    D(s,COR,'f',['TWWgGWWT','TWWGgWWT','TWWgGWWT','TTWgGWTT','TTWgGWTT','TTvgGvTT','TTTvvTTT','TTTTkTTT','TTTTkTTT','TTTTkTTT','TTTkkTTT','bbbZZbbb'],dict(T=T,W=W,k=K,g='3c404c',G='565c6b',v=Tc,b=K,Z=Z))
    D(s,JAQ,'f',['L......L','L......L','L......L','LL....LL','.L....L.','.LL..LL.','..LLLL..'],dict(L='454955'))   # lapela
    tinge(s,COR,'f',[(3,8)],Z);tinge(s,JAQ,'f',[(0,9),(1,9),(6,9),(7,9)],Tc)                                                        # botão e bolsos
    s.face(JAQ,'t',lambda x,y:Tc if y==0 else risca(x),.02)
    membros(s,lambda f,x,y:risca(x) if y<9 and f in LADO else T if y<9 else W if y==9 else '15161a',lambda f,x,y:(Tc if f=='f' and x==(2 if y%5 else 1) else risca(x+1)) if y<10 else K)
    for P,a in((BD,'e'),(BE,'d')):
        D(s,P,a,['..Z.'],{'Z':Z},'',0,9);D(s,P,'f',['g.g.'],{'g':'3d414c'},'',0,10);D(s,P,'t',['gg'],{'g':'5b6170'},'',1,10)                       # abotoadura e luvas
    for P in(MD,ME):s.tudo(P,lambda f,x,y:(Tc if y==0 else T) if y<1 and f in LADO or f=='c' else None,.02,'efdtc')                              # ombro estruturado
    for P,C in((PD,CD),(PE,CE)):
        s.tudo(C,lambda f,x,y:(Te if y==2 else T) if y<3 and f in LADO and not(f=='f' and x==(3 if P is PD else 0)) else None,.02,LADO)         # barra do paletó
        D(s,P,'f',['.WW.','cccc'],{'W':'6d7484','c':'2a2c33'},'',0,10)                                                                            # sapato engraxado
    return s.i

# logos: (caixa, face, desenho, cores, brilham, x, y); vão na camada de fora, em relevo
NO=['.ggG..','.ggggg','gG..gg','gg..Gg','ggggg.','..Ggg.']      # nó do ChatGPT em dois verdes, liso na tela
VERDE=dict(G='6fdf98',g='4fb877')
LOGO=dict(
 chatgpt=[(CAB,'f',NO,VERDE,'',1,1),(COR,'t',NO,VERDE,'',1,3)],
 deepseek=[(JAQ,'t',['.....w.w','.....www','.www..w.','wwwwwww.','wkwwwww.','wwwwwww.','.sswww..'],dict(w='ffffff',s='b9cdf5',k='1c3191'),'',0,2)],
 claude=[(JAQ,'t',['c..cc..c','.c.cc.c.','..cccc..','cccccccc','cccccccc','..cccc..','.c.cc.c.','c..cc..c'],dict(c='fff0dc'),'',0,3)],
 grok=[(JAQ,'f',['W.W','.W.','W.W'],dict(W='f4f8ff'),'',5,6),(JAQ,'t',['.......W','..WWW.W.','.W...W..','.W..W.W.','.W.W..W.','..W...W.','.W.WWW..','W.......'],dict(W='eef2ff'),'',0,3)])
PAR={CAB:CHA,COR:JAQ,BD:MD,BE:ME,PD:CD,PE:CE};DENTRO={b:a for a,b in PAR.items()}
def poe_logos(s,n):   # a logo é estampa: cada pixel vai na camada que já está por cima, sem criar degrau
    for P,f,L,pal,br,x,y in LOGO.get(n,[]):
        a=DENTRO.get(P,P);b=PAR[a]
        for j,l in enumerate(L):
            for i,c in enumerate(l):
                if c in pal:
                    x0,y0,_,_=s.org(b,f);Q=b if s.i.getpixel((x0+x+i,y0+y+j))[3] else a;D(s,Q,f,[c],pal,br,x+i,y+j)
def assenta(s,minimo=8):
    """como nas skins do jogo: só peça inteira fica levantada (capuz, paletó, moldura). Pedacinho solto da camada de fora desce para a de dentro."""
    for a,b in PAR.items():
        _,_,w,h,d=b;V={}
        for f in TODAS:
            x0,y0,W,A=s.org(b,f)
            for y in range(A):
                for x in range(W):
                    if s.i.getpixel((x0+x,y0+y))[3]:V[(f,x,y)]=(x0+x,y0+y)
        roda=[('e',x) for x in range(d)]+[('f',x) for x in range(w)]+[('d',x) for x in range(d)]+[('t',x) for x in range(w)];pos={k:i for i,k in enumerate(roda)}
        def viz(k):
            f,x,y=k
            if f in LADO:
                i=pos[(f,x)];yield from((*roda[(i+o)%len(roda)],y) for o in(-1,1));yield(f,x,y-1);yield(f,x,y+1)
                if y==0:yield('c',*{'f':(x,d-1),'t':(w-1-x,0),'e':(0,x),'d':(w-1,d-1-x)}[f])
            else:
                yield from((f,x+i,y+j) for i,j in((1,0),(-1,0),(0,1),(0,-1)))
                if f=='c':yield from([('f',x,0)]*(y==d-1)+[('t',w-1-x,0)]*(y==0)+[('e',y,0)]*(x==0)+[('d',d-1-y,0)]*(x==w-1))
        falta=set(V)
        while falta:
            g=[falta.pop()]
            for k in g:
                for q in viz(k):
                    if q in falta:falta.discard(q);g.append(q)
            if len(g)<minimo:
                for f,x,y in g:
                    p=V[(f,x,y)];x0,y0,_,_=s.org(a,f);s.i.putpixel((x0+x,y0+y),s.i.getpixel(p));s.i.putpixel(p,(0,0,0,0))
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True)
    for n,f in dict(chatgpt=chatgpt,deepseek=deepseek,gemini=gemini,gemini_pijama=gemini_pijama,claude=claude,grok=grok).items():
        s=Skin(9);s.i=f();acaba(s,liso=('tronco','braco','perna') if n=='grok' else ());poe_logos(s,n);assenta(s);s.i.save(f'{sys.argv[1]}/{n}.png')
