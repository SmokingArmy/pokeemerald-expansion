exec(open('act2.py').read().split("S='Slate")[0])
import glob,os
for f in glob.glob('q*.ppm'):os.remove(f)
n=[0]
def w(fr,k=[]):
    for _ in range(fr//6):k.append('wait 6');k.append('shot q%03d'%n[0]);n[0]+=1
def pr(key,hold,k):
    for _ in range(max(1,hold//6)):k.append('press %s 6 0'%key);k.append('shot q%03d'%n[0]);n[0]+=1
k=[]
w(12,k);pr('UP',18,k);w(240,k)                      # through the red door
pr('LEFT',18,k);w(18,k);pr('UP',12,k);w(18,k);pr('LEFT',48,k);w(18,k);pr('UP',30,k);w(12,k);pr('RIGHT',24,k);w(250,k)
pr('DOWN',30,k);w(18,k);pr('RIGHT',30,k);w(18,k);pr('UP',30,k);w(12,k)
pr('A',6,k);w(180,k);pr('A',6,k);w(260,k);pr('A',6,k);w(30,k);pr('UP',36,k);w(200,k);pr('UP',54,k);w(330,k)
for i in range(8):pr('A',6,k);w(170,k)
w(200,k)
for i in range(4):pr('A',6,k);w(150,k)
pr('UP',90,k);w(60,k)
go('DrescoCity',43,32,0,0,k,out=0);print(n)
