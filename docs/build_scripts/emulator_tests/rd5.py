exec(open('act2.py').read().split("S='Slate")[0])
import glob,os
for f in glob.glob('q*.ppm'):os.remove(f)
n=[0]
def w(fr,k):
    for _ in range(fr//6):k.append('wait 6');k.append('shot q%03d'%n[0]);n[0]+=1
def pr(key,c,k):
    for _ in range(c):k.append('press %s 16 0'%key);k.append('shot q%03d'%n[0]);n[0]+=1
k=[];w(12,k);pr('UP',2,k);w(130,k);go('DrescoCity',43,32,0,0,k,out=0)
k=[];w(12,k);pr('UP',1,k);w(12,k);k.append('press A 6 0');w(150,k);k.append('press A 6 0');w(200,k);k.append('press A 6 0');w(24,k);pr('UP',2,k);w(170,k);pr('UP',4,k);w(330,k)
for i in range(7):k.append('press A 6 0');w(168,k)
w(150,k)
for i in range(3):k.append('press A 6 0');w(160,k)
w(60,k);pr('UP',7,k);w(120,k)
go('DrescoCity_RedDoor_2F',5,4,0,0,k,out=0);print(n)
go('DrescoCity_RedDoor_1F',5,5,0,0,["press UP 16 20","press LEFT 64 10","press UP 32 10","shot e0","press RIGHT 30 0","wait 260","shot e1","press LEFT 30 0","wait 260","shot e2"],out=0)
