exec(open('act2.py').read().split("S='Slate")[0])
import glob,os
for f in glob.glob('q*.ppm'):os.remove(f)
k=[];n=0
def w(fr):
    global n
    for _ in range(fr//3):k.append('wait 3');k.append('shot q%03d'%n);n+=1
w(45)
for _ in range(2):k.append('press UP 16 0');k.append('shot q%03d'%n);n+=1
k.append('press UP 10 0');w(24);k.append('press UP 10 0');w(260);k.append('press DOWN 20 0');w(24);k.append('press DOWN 20 0');w(230)
go('DrescoCity',44,33,0,0,k,out=0)
