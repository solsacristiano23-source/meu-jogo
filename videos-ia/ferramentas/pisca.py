import subprocess,sys,numpy as np
p=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=108:192,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,192,108).astype(float)
for i in range(1,len(a)-1):
    s=abs(a[i]-a[i-1]).mean();e=abs(a[i+1]-a[i]).mean();c=abs(a[i+1]-a[i-1]).mean()
    if min(s,e)>5 and c<.6*min(s,e):print('pisca',round(i/30,2),s,e,c)
    if a[i].mean()<4:print('preto',round(i/30,2))
print(len(a))
