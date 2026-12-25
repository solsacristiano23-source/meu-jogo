"""Desenha as skins 64x64 (formato oficial, funcionam no jogo). Alfa 254 = pixel que brilha no nosso motor."""
import random,sys
from PIL import Image
H=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
class Skin:
    def __init__(s,sem): s.i=Image.new('RGBA',(64,64),(0,0,0,0)); s.r=random.Random(sem)
    def px(s,x,y,c,j=0,br=False):
        if c is None: return
        c=H(c) if isinstance(c,str) else c; k=1+s.r.uniform(-j,j); s.i.putpixel((x,y),tuple(min(255,int(v*k)) for v in c)+(254 if br else 255,))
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
for n,f in dict(chatgpt=chatgpt,grok=grok,claude=claude,deepseek=deepseek,gemini=gemini,ladrao=ladrao,vovo=vovo,gemini_pijama=gemini_pijama).items(): f().save(f'{sys.argv[1]}/{n}.png')
