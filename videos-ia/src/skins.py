"""Desenha as skins 64x64 (formato oficial, funcionam no jogo). Alfa 254 = pixel que brilha no nosso motor."""
import random,sys
from PIL import Image
H=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
class Skin:
    def __init__(s,sem): s.i=Image.new('RGBA',(64,64),(0,0,0,0)); s.r=random.Random(sem)
    def px(s,x,y,c,j=0,br=False):
        if c is None: return
        c=H(c) if isinstance(c,str) else c; k=1+s.r.uniform(-j,j)*.4; s.i.putpixel((x,y),tuple(min(255,int(v*k)) for v in c)+(254 if br else 255,))
    # faces de uma caixa: dir(e), frente(f), esq(d), tras(t), cima(c), baixo(b)
    def org(s,P,f):
        u,v,w,h,d=P; return {'e':(u,v+d,d,h),'f':(u+d,v+d,w,h),'d':(u+d+w,v+d,d,h),'t':(u+2*d+w,v+d,w,h),'c':(u+d,v,w,d),'b':(u+d+w,v,w,d)}[f]
    def face(s,P,f,fn,j=.05,br=False):
        x0,y0,w,h=s.org(P,f)
        for y in range(h):
            for x in range(w): s.px(x0+x,y0+y,fn(x,y),j,br)
    def tudo(s,P,fn,j=.05,faces='efdtcb'):
        for f in faces: s.face(P,f,(lambda F:lambda x,y:fn(F,x,y))(f),j)
    def desenho(s,P,f,linhas,pal,x=0,y=0,br=''):
        x0,y0,_,_=s.org(P,f)
        for j,l in enumerate(linhas):
            for i,c in enumerate(l):
                if c in pal: s.px(x0+x+i,y0+y+j,pal[c],.02,c in br)
CAB=(0,0,8,8,8);CHA=(32,0,8,8,8);COR=(16,16,8,12,4);JAQ=(16,32,8,12,4);BD=(40,16,4,12,4);MD=(40,32,4,12,4);BE=(32,48,4,12,4);ME=(48,48,4,12,4);PD=(0,16,4,12,4);CD=(0,32,4,12,4);PE=(16,48,4,12,4);CE=(0,48,4,12,4)
def membros(s,braco,perna):
    for P in(BD,BE): s.tudo(P,braco)
    for P in(PD,PE): s.tudo(P,perna)
def tela(s,mold,fundo,tras):
    s.tudo(CAB,lambda f,x,y: fundo if f=='f' else tras if f=='t' and 1<x<6 and 1<y<6 else mold,.03)
    s.tudo(CHA,lambda f,x,y: mold if f=='f' and (x in(0,7) or y in(0,7)) else None,.03,'f')
def chatgpt():
    s=Skin(1); tela(s,'2f3d3c','070b0a','1d2726')
    s.desenho(CHA,'f',['.gG.g.','g.GgGg','Gg..G.','.G..gG','gGgG.g','.g.Gg.'],{'g':'3fc27a','G':'5be898'},1,1,'gG')
    P='15161a'; s.tudo(COR,lambda f,x,y:P,.12)
    s.desenho(COR,'f',['.wwggww.','..wggw..','..wGgw..','...gg...','...Gg...','...gG...','...gg...','....g...'],{'w':'eef2f0','g':'2f9c63','G':'46c983'})
    s.tudo(JAQ,lambda f,x,y:('22242a' if (x,y) in((1,1),(2,2),(2,3),(6,1),(5,2),(5,3)) or y==11 else None) if f=='f' else ('1d1f24' if y in(0,11) else None),.06,'fedt')
    s.px(COR[0]+4+6,COR[1]+4+4,'5be898')
    membros(s,lambda f,x,y:'e6ebe9' if y==9 and f in'fedt' else '3a4746' if y>9 or f=='b' else P,lambda f,x,y:'08090b' if y>9 or f=='b' else '1a1b20'); return s.i
def grok():
    s=Skin(2); A,B,C='34363b','4a4d54','24262a'
    s.tudo(CAB,lambda f,x,y:('000000' if (y in(3,4) and x not in(3,4)and 0<x<7) or (x in(3,4) and y>3) else B if y<3 else A) if f=='f' else A if (x+y)%5 else C,.05)
    s.desenho(CAB,'f',['w....w'],{'w':'dfe9ff'},1,3,'w')
    s.tudo(CHA,lambda f,x,y:{'f':(B if x in(3,4) and y<3 or y==2 and 0<x<7 or x in(0,7) and y>1 or (y>4 and x in(1,2,5,6)and y<7 and (x in(1,6))) else None),'c':B if x in(3,4) else None,'t':B if x in(3,4) or y==7 else None}.get(f, B if y in(2,7) or (x==3 and y<5) else None),.06,'fcted')
    s.tudo(COR,lambda f,x,y:'1b1c20' if y<10 else '101114',.1)
    s.desenho(COR,'f',['..kwwk..','AAkwwkAA','AAAkkAAA','ABAAAABA','AABAABAA','kAABBAAk','kAABBAAk','kABAABAk','kAkkkkAk','kkkkkkkk','bbbYYbbb'],{'k':'17181b','w':'d9dce2','A':A,'B':'8b909a','b':'0c0d0f','Y':'b9bec9'})
    s.tudo(JAQ,lambda f,x,y:(A if 0<y<8 and x in(0,1,6,7) and f=='f' or f in'ed' and y<8 or f=='t' and y<11 else None),.08,'fedt')
    membros(s,lambda f,x,y:A if y<3 or f=='c' else B if 6<y<10 else '1b1c20' if y<7 else '0e0f11',lambda f,x,y:'17181c' if y<6 else A if y<10 else '0c0d0f')
    for P in(MD,ME): s.tudo(P,lambda f,x,y:B if y<3 or f=='c' else A if y in(7,8) else None,.06,'efdtc')
    return s.i
def claude():
    s=Skin(3); W='d9d6dc'
    s.tudo(CAB,lambda f,x,y:('120d1c' if 2<y<6 and 0<x<7 else W) if f=='f' else W,.03)
    s.desenho(CAB,'f',['.a..a.','.A..A.','......'],{'a':'ffc04a','A':'ff9d2e'},1,3,'aA')
    K='2b2c30'; s.tudo(CHA,lambda f,x,y:K if f=='c' or (f in'fedt' and y<3) else None,.06,'fcedt')
    s.desenho(CHA,'f',['..oooo..','..o..o..','gggggggg'],{'o':'d97757','g':'44464c'})
    O='d4672c'; s.tudo(COR,lambda f,x,y:O if y<11 else 'a34a1c',.07)
    s.desenho(COR,'f',['.dkkkkd.','..dkkd..','..w..w..','..w..w..','..w.....'],{'d':'a34a1c','k':'2a1c14','w':'f4ead8'}); s.desenho(COR,'f',['dddddd','d....d','d....d'],{'d':'b95522'},1,7)
    s.tudo(JAQ,lambda f,x,y:'e27a3c' if (f=='t' and 0<x<7 and y<4) or (f in'ed' and y==0) or y==11 else None,.05,'fedt')
    membros(s,lambda f,x,y:O if y<8 else 'a34a1c' if y==8 else '4a4c53' if y<11 else '35373c',lambda f,x,y:'33405a' if y<9 else 'e9e6e0' if y>9 else 'c9c4bb'); return s.i
def deepseek():
    s=Skin(4); tela(s,'dfe4ee','0c3f78','9fb0cc')
    s.desenho(CAB,'f',['.c..c.','.C..C.'],{'c':'7fd4ff','C':'48b4ff'},1,3,'cC')
    s.tudo(COR,lambda f,x,y:'2350d8' if y<11 else '14264f',.06)
    s.desenho(COR,'f',['.wwbbww.','..wbbw..','rrrrrbbb','ryrryrbb'[:8],'rrryrbbb','rrrrrbbb'],{'w':'f2f5fb','r':'d8202a','y':'ffd83a','b':'2350d8'})
    s.tudo(JAQ,lambda f,x,y:'eef1f8' if (f=='f' and x in(0,7)) or (f in'ed') and y<10 or (f=='t' and y<10) else None,.03,'fedt')
    s.desenho(JAQ,'t',['rrrrrr','ryryrr','rrryrr','rrrrrr'],{'r':'d8202a','y':'ffd83a'},1,2)
    membros(s,lambda f,x,y:'d8202a' if y in(3,4) else 'eef1f8' if y<8 else '3a3f4c' if y<11 else '48b4ff',lambda f,x,y:'1c2c5c' if y<9 else 'eef1f8'); return s.i
def gemini():
    s=Skin(5); tela(s,'d9d3e2','160f2a','a9a0bd')
    cel=['4285f4','9b72cb','d96570','f9ab00','34a853','24c1e0','e94c89']
    s.face(CHA,'f',lambda x,y:cel[(x*3+y*5+(x*y)%3)%7] if 0<x<7 and 0<y<7 else None,.03,True)
    s.tudo(CHA,lambda f,x,y:'d9d3e2' if x in(0,7) or y in(0,7) else None,.03,'f')
    L='b9b4c6'; s.tudo(COR,lambda f,x,y:L,.05); s.desenho(COR,'f',['.lwwwwl.','..lwwl..','...ww...','...bp...','...bp...'],{'l':'8f89a3','w':'ffffff','b':'4285f4','p':'d96570'})
    s.tudo(JAQ,lambda f,x,y:'a39db4' if (f=='f' and x in(0,1,6,7)) or f in'edt' and y>6 or y==11 and f!='f' else None,.05,'fedt')
    membros(s,lambda f,x,y:L if y<9 else ['4285f4','9b72cb','d96570','f9ab00'][x%4] if y==9 and f in'fedt' else 'f4f2f8',lambda f,x,y:'8f89a3' if y<9 else 'f4f2f8')
    for P in(CD,CE): s.tudo(P,lambda f,x,y:'a39db4' if y<5 else None,.05,'fedt')
    return s.i
def ladrao():
    s=Skin(6); K='1c1d22'; s.tudo(CAB,lambda f,x,y:('c99a78' if y in(3,4) and 0<x<7 else K) if f=='f' else K,.08)
    s.desenho(CAB,'f',['.wk..kw.'],{'w':'ffffff','k':'20140e'},0,4); s.tudo(CHA,lambda f,x,y:'2b2d34' if f=='c' or f!='b' and y<2 else None,.08,'fcedt')
    lis=lambda f,x,y:'d8d8d2' if y%4<2 else '24252b'; s.tudo(COR,lambda f,x,y:lis(f,x,y) if y<11 else '101114',.05); membros(s,lambda f,x,y:lis(f,x,y) if y<9 else '0f1013',lambda f,x,y:'2a2c36' if y<10 else '0d0e10'); return s.i
def vovo():
    s=Skin(7); P='e9bfa0'; C='d9d9de'
    s.tudo(CAB,lambda f,x,y:C if f in'ct' or (f in'ed' and (y<6)) or (f=='f' and (y<2 or x in(0,7) and y<5)) else P,.05)
    s.desenho(CAB,'f',['gwkggkwg','.ggppgg.','...pp...','..rrrr..'],{'g':'7a5a2a','w':'ffffff','k':'3a5a7a','p':'dca98a','r':'c06a6a'},0,3); s.tudo(CHA,lambda f,x,y:C if (f=='c' and 1<x<6 and 1<y<6) or (f=='t' and y<4 and 0<x<7) or (f=='f' and y==0) else None,.05,'cft')
    s.tudo(COR,lambda f,x,y:'8a5a9a' if x in(0,1,6,7) or f!='f' else 'f0e4d8',.06); membros(s,lambda f,x,y:'8a5a9a' if y<9 else P,lambda f,x,y:'6a4a78' if y<8 else 'caaaaa' if y<10 else 'd98aa8'); return s.i
def gemini_pijama():
    s=Skin(5); s.i=gemini(); Z='6f7ff0'
    def pj(f,x,y): return 'ffe27a' if (x*3+y*5)%13==0 else 'ffffff' if (x*5+y*2)%17==0 else Z
    s.tudo(COR,pj,.03); s.desenho(COR,'f',['wwppppww','.wwppww.','...ww...','...b....','...w....','...w....','...b....'],{'w':'ffffff','p':'f0c6d8','b':'ff8fc0'})
    for P in(JAQ,MD,ME,CD,CE): s.tudo(P,lambda f,x,y:None)
    for P in(JAQ,MD,ME,CD,CE):
        for f in 'efdtcb':
            x0,y0,w,h=s.org(P,f)
            for y in range(h):
                for x in range(w): s.i.putpixel((x0+x,y0+y),(0,0,0,0))
    membros(s,lambda f,x,y:pj(f,x,y) if y<9 else 'ffffff' if y==9 else 'f4f2f8',lambda f,x,y:pj(f,x+1,y) if y<9 else 'ff8fc0' if y>9 else 'ffffff'); return s.i

# ---------- acabamento: volume, dobras de tecido e detalhes ----------
def mult(s,x,y,k):
    r,g,b,a=s.i.getpixel((x,y))
    if a in(0,254):return
    q=(k,k,k) if k>1 else (k**1.12,k**1.04,k**.86)     # sombra puxa pro azul, luz fica neutra
    s.i.putpixel((x,y),tuple(min(255,max(0,round(v*m+(6*(k-1)*8 if k>1 else 0)))) for v,m in zip((r,g,b),q))+(a,))
DOBRA={ # (x,y,força) em cada face de 4 de largura, e do tronco (8 de largura)
 'braco':[(0,4,.86),(1,5,.84),(2,5,.90),(1,4,1.10),(2,4,1.07),(3,6,.90),(2,7,.92),(0,1,1.08),(1,1,1.06)],
 'perna':[(1,5,.86),(2,5,.84),(0,6,.90),(1,4,1.09),(2,4,1.09),(3,7,.90),(2,8,.92),(1,1,1.05),(2,2,1.05)],
 'tronco':[(0,3,.90),(1,4,.90),(7,3,.90),(6,4,.90),(1,8,.90),(2,9,.92),(6,8,.90),(5,9,.92),(1,7,1.06),(6,7,1.06),(0,9,.90),(7,9,.90)]}
def acaba(s,pele=(),liso=()):
    for nome,Ps in dict(cab=(CAB,CHA),tronco=(COR,JAQ),braco=(BD,BE,MD,ME),perna=(PD,PE,CD,CE)).items():
        for P in Ps:
            for f in 'efdtcb':
                x0,y0,w,h=s.org(P,f)
                for y in range(h):
                    for x in range(w):
                        k=1.0
                        if f in 'efdt':
                            k*=1.07-.17*y/(h-1); k*={'f':1,'t':.95,'e':.96,'d':.96}[f]
                            if x in(0,w-1):k*=.93
                            if y==0:k*=1.05
                            if y==h-1:k*=.90
                        elif f=='b':k*=.72
                        elif x in(0,w-1) or y in(0,h-1):k*=.95
                        mult(s,x0+x,y0+y,k)
                if nome in liso or f not in 'efdt' or nome=='cab':continue
                for x,y,k in DOBRA[nome]:
                    x=x if w==8 or nome!='tronco' else x//2
                    if f in 'td':x=w-1-x
                    mult(s,x0+x,y0+y,k)
def tinge(s,P,f,pts,cor,br=False):
    x0,y0,_,_=s.org(P,f)
    for x,y in pts:s.px(x0+x,y0+y,cor,.02,br)
def monitor(s,claro,escuro,led):
    """cabeça de monitor: moldura com chanfro, saída de ar, encaixe e luz de ligado"""
    for f in 'ed':
        for y in(2,4,6):tinge(s,CAB,f,[(x,y) for x in range(2,6)],escuro)
        tinge(s,CAB,f,[(0 if f=='d' else 7,y) for y in range(8)],claro)
    tinge(s,CAB,'t',[(x,y) for x in(2,5) for y in(2,5)],claro);tinge(s,CAB,'t',[(3,3),(4,3),(3,4),(4,4)],escuro)
    tinge(s,CAB,'c',[(x,3) for x in range(2,6)]+[(x,5) for x in range(2,6)],escuro)
    borda=lambda f,p:tinge(s,CHA,f,p,claro)   # a moldura dá a volta na quina
    borda('e',[(7,y) for y in range(8)]);borda('d',[(0,y) for y in range(8)]);borda('c',[(x,7) for x in range(8)]);borda('b',[(x,7) for x in range(8)])
    tinge(s,CHA,'f',[(x,0) for x in range(8)],claro);tinge(s,CHA,'f',[(6,7)],led,True)
def fino(n,s):
    g=lambda P,f,pts,c,br=False:tinge(s,P,f,pts,c,br)
    if n=='chatgpt':
        monitor(s,'4b5d5b','1a2322','5be898')
        g(COR,'f',[(1,0),(1,1),(2,2),(2,3),(6,0),(6,1),(5,2),(5,3)],'2c2f38');g(COR,'f',[(0,1),(0,2),(7,1),(7,2)],'1f2128')
        g(COR,'f',[(5,7),(5,9)],'8f979c');g(COR,'f',[(1,8),(2,8),(6,8)],'090a0c');g(COR,'t',[(3,y) for y in range(7,12)],'090a0c');g(COR,'t',[(x,1) for x in range(1,7)],'23252c')
        for P in(BD,BE):g(P,'f',[(3,8)],'8f979c');g(P,'d',[(0,8)],'8f979c')
        for P in(PD,PE):g(P,'f',[(1,y) for y in range(1,9)],'262932');g(P,'f',[(1,10),(2,10)],'3a3d46')
    if n=='claude':
        g(CAB,'e',[(3,4),(4,4),(3,5)],'bdb8c4');g(CAB,'d',[(3,4),(4,4),(4,5)],'bdb8c4');g(CAB,'t',[(x,6) for x in range(1,7)],'c4c0cb');g(CAB,'f',[(2,7),(3,7),(4,7),(5,7)],'c4c0cb')
        g(CHA,'t',[(3,2),(4,2)],'d97757');g(CHA,'c',[(3,3),(4,3),(3,4),(4,4)],'33353b')
        g(COR,'f',[(1,0),(6,0),(1,1),(6,1)],'ef8746');g(COR,'f',[(2,6),(5,4)],'c9b8a0');g(COR,'t',[(x,4) for x in range(1,7)],'a34a1c');g(COR,'t',[(2,1),(5,1),(3,2),(4,2)],'b95522')
        for f in 'efdt':
            _,_,w,_=s.org(COR,f);g(COR,f,[(x,11) for x in range(0,w,2)],'8a3d15')
            for P in(BD,BE):g(P,f,[(0,8),(2,8)],'8a3d15')
            for P in(PD,PE):g(P,f,[(x,8) for x in range(4)],'26314a')
        for P in(PD,PE):g(P,'f',[(1,9),(2,9)],'d97757');g(P,'f',[(1,10),(2,10)],'ffffff');g(P,'f',[(0,2),(3,2)],'46567a')
    if n=='deepseek':
        monitor(s,'ffffff','8fa3c4','48b4ff');g(CAB,'f',[(x,0) for x in range(1,7)],'14508f');g(CAB,'f',[(2,6),(3,6),(4,6),(5,6)],'2f86c9')
        g(COR,'f',[(4,y) for y in range(6,11)],'12308f');g(COR,'f',[(5,6)],'d5dbe8');g(COR,'f',[(6,3)],'ffd83a')
        for f in 'fedt':
            _,_,w,_=s.org(COR,f);g(COR,f,[(x,10) for x in range(w)],'1a3fae')
        g(JAQ,'f',[(0,9),(7,9),(0,8),(7,8)],'d8202a')
        for P in(BD,BE):g(P,'e' if P is BD else 'd',[(1,1),(2,1)],'ffd83a');g(P,'f',[(1,9),(2,9)],'555c6c')
        for P in(PD,PE):
            g(P,'e' if P is PD else 'd',[(1,y) for y in range(9)],'eef1f8');g(P,'f',[(1,10),(2,10)],'d8202a');g(P,'f',[(1,11),(2,11)],'c3cad9')
    if n in('gemini','gemini_pijama'):
        monitor(s,'f4f0fa','a79db8','9b72cb')
    if n=='gemini_pijama':
        g(COR,'f',[(4,2),(4,5),(4,8)],'fff6d8');g(COR,'f',[(5,4),(6,4),(5,5),(6,5)],'8b99ff');g(COR,'f',[(5,4),(6,4)],'ffffff')
        for f in 'fedt':
            _,_,w,_=s.org(COR,f);g(COR,f,[(x,11) for x in range(w)],'ffffff')
        for P in(PD,PE):g(P,'f',[(1,10),(2,10)],'fff0f7');g(P,'f',[(1,11),(2,11)],'2a1c28')
    if n=='grok':
        for f in 'ed':g(CAB,f,[(2,3),(2,5),(4,3),(4,5)],'121317');g(CAB,f,[(5,2),(6,2)],'6a6f79')
        g(CAB,'f',[(1,2),(2,2),(5,2),(6,2)],'777d88');g(COR,'f',[(1,1),(6,1)],'7d838f');g(COR,'t',[(3,y) for y in range(1,10)]+[(4,y) for y in range(1,10)],'3f4249');g(COR,'t',[(1,3),(6,3),(1,7),(6,7)],'8b909a')
        for P in(MD,ME):
            for f in 'efdt':g(P,f,[(0,2),(3,2)],'9aa0ab')
        for P in(PD,PE):g(P,'f',[(1,6),(2,6)],'5d616b');g(P,'f',[(1,7),(2,7)],'777d88');g(P,'f',[(0,9),(3,9)],'22242a')
    if n=='ladrao':
        g(CAB,'f',[(1,3),(6,3)],'a87a5a');g(CAB,'f',[(3,4),(4,4)],'b98a69');g(CAB,'f',[(2,6),(3,6),(4,6),(5,6)],'2c2e36')
        for f in 'efdt':
            _,_,w,_=s.org(COR,f);g(COR,f,[(x,10) for x in range(w)],'4a3018')
        g(COR,'f',[(3,10),(4,10)],'c9a24a')
        for P in(PD,PE):g(P,'e' if P is PD else 'd',[(1,4),(2,4),(1,5),(2,5)],'363948');g(P,'f',[(1,10),(2,10)],'2a2c34')
        for P in(BD,BE):g(P,'f',[(x,9) for x in range(4)],'2a2c34')
    if n=='vovo':
        g(CAB,'f',[(1,5),(6,5)],'e8a08c');g(CAB,'c',[(x,y) for x in range(1,7) for y in(2,5)],'bcbcc6')
        for f in 'ed':g(CAB,f,[(x,y) for x in range(1,7) for y in(1,3)],'c2c2cc')
        g(COR,'f',[(x,0) for x in range(2,6)],'ffffff');g(COR,'f',[(3,1),(4,1)],'e8e4f4');g(COR,'f',[(4,3),(4,6),(4,9)],'c9a24a')
        for y in(3,7):g(COR,'f',[(0,y),(7,y+1)],'c98ad0');g(COR,'t',[(2,y),(5,y+2)],'c98ad0')
for n,f in dict(chatgpt=chatgpt,grok=grok,claude=claude,deepseek=deepseek,gemini=gemini,ladrao=ladrao,vovo=vovo,gemini_pijama=gemini_pijama).items():
    s=Skin(9);s.i=f();fino(n,s);acaba(s,liso=('tronco','braco','perna') if n=='grok' else ());s.i.save(f'{sys.argv[1]}/{n}.png')
