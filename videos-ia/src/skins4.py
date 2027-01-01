"""Skins do ep06: o menino, filho da Gemini, e o homem do ônibus. uso: skins4.py pasta"""
import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'skins2.py')).read().split('if __name__')[0])
def filho():   # cabelo castanho bagunçado, moletom branco com a estrela da mãe, bermuda e tênis azul
    s=Skin(31);P,Ps='e8b48c','d49c74';C,Cc,Ce='6b3f22','84522e','4f2c16';B,Bs='f1eff6','d3cfdf'
    s.tudo(CAB,lambda f,x,y:C if f in'ct' and not(f=='t' and y==7) or f in'ed' and(y<4 or (x<3 if f=='e' else x>4) and y<6) or f=='f' and y<2 else P,.06)
    D(s,CAB,'f',['CCCCCCCC','CcCCCcCC','C.C..C.C','........','.wk..kw.','........','..mmmm..','........'],dict(C=C,c=Cc,w='ffffff',k='3b2413',m='b9685a'))
    s.tudo(CHA,lambda f,x,y:(Cc if (x*3+y)%5==0 else C) if f=='c' or f in'edt' and y<3 or f=='f' and y<1 or f=='t' and y<5 or f=='f' and y==1 and x in(0,1,2,3,7) else None,.06)
    s.tudo(COR,lambda f,x,y:B if y<11 else Bs,.03)
    import colorsys
    E=['..b...','..bv..','bbvvrr','aavvrr','..ay..','..y...'];D(s,COR,'f',E,dict(b='4285f4',v='9b72cb',r='d96570',a='6f7ff0',y='f9ab00'),'',1,3)
    s.tudo(JAQ,lambda f,x,y:Bs if y<2 and f in LADO and not(f=='f' and x in(3,4)) else None,.03,LADO)
    membros(s,lambda f,x,y:B if y<8 else Bs if y==8 else P,lambda f,x,y:'4a5f8f' if y<6 else P if y<9 else 'f4f4f4' if y==11 else '3f7df5');return s.i
def vilao():   # careca de barba, camisa polo listrada, corrente e calça jeans
    s=Skin(32);P,Ps='d9a07a','c08560';K='2b1d16';V,Vc,Ve='7a2430','93303d','5b1822'
    s.tudo(CAB,lambda f,x,y:P,.05)
    D(s,CAB,'f',['........','........','........','kkk..kkk','.wo..ow.','...ss...','.bbbbbb.','.bbmmbb.'],dict(k=K,w='ffffff',o='2a3a2a',s=Ps,b='3a2820',m='a0564a'))
    for f in'ed':D(s,CAB,f,['bb','bb'],{'b':'3a2820'},'',6 if f=='e' else 0,6)
    s.tudo(CHA,lambda f,x,y:('4b2a30' if f=='f' and y==2 else 'c9ccd2') if f=='c' or f in LADO and y<2 or f=='f' and y==2 else None,.04)
    D(s,CHA,'f',['..RR..'],{'R':'b3202c'},'',1,0)
    s.tudo(COR,lambda f,x,y:V if y%4<3 else 'e7dfd2',.04);D(s,COR,'f',['RRPPPPRR','.RRPPRR.','...yy...','...RR...'],dict(R=Ve,P=P,y='ffd34a'))
    s.tudo(JAQ,lambda f,x,y:'2a2320' if y==10 else None,.03,LADO);D(s,JAQ,'f',['gg'],{'g':'d9b24a'},'',3,10)
    membros(s,lambda f,x,y:V if y<4 and y%4<3 else 'e7dfd2' if y==3 else Ve if y==4 else P,lambda f,x,y:'35496f' if y<9 else '2a3a5a' if y==9 else '3a2a20')
    for M_ in(MD,ME):s.tudo(M_,lambda f,x,y:(V if y<3 else 'e7dfd2') if y<4 and f in LADO or f=='c' else None,.03)
    return s.i
if __name__=='__main__':
    for n,f in dict(filho=filho,vilao=vilao).items():
        s=Skin(9);s.i=f();acaba(s);assenta(s);s.i.save(f'{sys.argv[1]}/{n}.png')
