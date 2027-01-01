import sys,glob
from PIL import Image,ImageDraw
d,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 8
F=sorted(glob.glob(d+'/f_*.jpg'));w=2000//n;h=w*16//9;im=Image.new('RGB',(w*n,h*((len(F)+n-1)//n)))
for i,f in enumerate(F):
    a=Image.open(f).resize((w,h));ImageDraw.Draw(a).text((w-60,5),f[-10:-4],fill='yellow');im.paste(a,(i%n*w,i//n*h))
im.save(o,quality=88)
