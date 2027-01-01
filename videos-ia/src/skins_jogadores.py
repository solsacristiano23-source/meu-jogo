"""Skins feitas por jogadores (minecraft.how), só com a logo de cada IA colocada na tela. uso: skins_jogadores.py pasta
As skins são dos seus autores: ficam em skins/jogadores/, fora do repositório."""
import sys,os,subprocess
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'skins2.py')).read().split('if __name__')[0])
IDS=dict(chatgpt='tvheaded',deepseek='headtv01',gemini='240429',filho='236230',vilao='182571',
 alex='154438',noor='247761',kai='213261',zuri='174217',efe='153950',ari='214426',sunny='201845',
 grok='152283',claude='240427',vovo='243458',vovo2='227311',menina='213663',filha='196045',mae='183123')
ALARGA=False   # o motor já monta o braço fino do jogo
pasta=sys.argv[1];os.makedirs(pasta+'/original',exist_ok=True)
def baixa(i):
    f=f'{pasta}/original/{i}.png'
    if not os.path.exists(f):
        import re
        k=i if i.isdigit() else re.search(r'/skin/(\d+)/hd/2\.png',subprocess.run(['curl','-sL',f'https://minecraft.how/skin/{i}'],capture_output=True,text=True,check=True).stdout)[1]
        subprocess.run(['curl','-sfL','-o',f,f'https://minecraft.how/skin/{k}/hd/2.png'],check=True)
    a=Image.open(f).convert('RGBA');return a.resize((64,64*a.height//a.width),0)
def nova(a):
    """formato antigo (64x32) vira o atual, e braço fino vira braço normal"""
    o=Image.new('RGBA',(64,64));o.paste(a,(0,0))
    if a.height==32:
        for x,X in((0,16),(40,32)):   # membro esquerdo = direito espelhado
            q=a.crop((x,16,x+16,32))
            for bx,by,w,h,nx in((4,0,4,4,4),(8,0,4,4,8),(0,4,4,12,8),(4,4,4,12,4),(8,4,4,12,0),(12,4,4,12,12)):o.paste(q.crop((bx,by,bx+w,by+h)).transpose(Image.FLIP_LEFT_RIGHT),(X+nx,48+by))
    elif ALARGA and o.getpixel((55,20))[3]==0 and o.getpixel((54,24))[3]==0:
        for x,y in((40,16),(40,32),(32,48),(48,48)):
            q=o.crop((x,y,x+16,y+16));n=Image.new('RGBA',(16,16));tres=lambda b,X,Y,h:[n.paste(q.crop((b+c,Y,b+c+1,Y+h)),(X+i,Y)) for i,c in enumerate((0,1,1,2))]
            tres(4,4,0,4);tres(7,8,0,4);n.paste(q.crop((0,4,4,16)),(0,4));tres(4,4,4,12);n.paste(q.crop((7,4,11,16)),(8,4));tres(11,12,4,12);o.paste(n,(x,y))
    for y in range(64):
        for x in range(64):
            p=o.getpixel((x,y));base=y<16 and x<32 or 16<=y<32 and x<56 or y>=48 and 16<=x<48
            if p[3]:o.putpixel((x,y),p[:3]+(255,))
    return o
E_=['..##..','.+##+.','######','######','.+##+.','..##..']
SOL_=['#..#.#','.####.','.#####','#####.','.####.','#.#..#']
import math,colorsys
def cor(x,y):
    a=math.degrees(math.atan2(3.5-y,x-3.5))%360;R=[(0,215,.80,1),(90,355,.76,.96),(180,404,.88,1),(270,505,.80,.74),(360,575,.80,1)]
    for p,q in zip(R,R[1:]):
        if a<=q[0]:k=(a-p[0])/90;h,t,v=(p[n]+(q[n]-p[n])*k for n in(1,2,3));return tuple(round(c*255) for c in colorsys.hsv_to_rgb(h%360/360,t,v))
BALEIA=['...w.w','....w.','.www.w','wkwwww','wwwww.','.www..']
XIS=['....##','.##.#.','#..#..','#.##..','.##...','#.....']
TELA=dict(grok=(XIS,{'#':'f2f4f8'}),claude=(SOL_,{'#':'e07a4f'}),chatgpt=(NO,VERDE),deepseek=(BALEIA,dict(w='4468ff',k='e8eeff')),gemini=(E_,None))
for n,i in IDS.items():
    s=Skin(3);s.i=nova(baixa(i))
    if n in TELA:   # tela limpa de 6x6 e a logo desenhada nela
        L,pal=TELA[n];x0,y0,_,_=s.org(CAB,'f');X0,Y0,_,_=s.org(CHA,'f')
        for y in range(6):
            for x in range(6):
                c=L[y][x];p=(12,14,20)
                if n=='gemini':k={'#':1,'+':.34,'.':.07}[c];p=tuple(round(v*k) for v in cor(x+1,y+1))
                elif c in pal:p=H(pal[c])[:3]
                s.i.putpixel((x0+1+x,y0+1+y),tuple(p)+(255,));s.i.putpixel((X0+1+x,Y0+1+y),(0,0,0,0))
    if n=='vilao':s.i.putdata([(int(r*.84),int(g*.82),int(b*.80),a) for r,g,b,a in s.i.getdata()])   # no sol da praia a pele clara estourava
    s.i.save(f'{pasta}/{n}.png')
