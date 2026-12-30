exec(open('sea1.py').read().split("if __name__")[0])
A=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sLightingPreview'][0]
for k,(x,y) in dict(pc=(27,16),mart=(33,16),A=(14,17),B=(55,17),C=(15,30),D=(56,29),harbor=(44,31),light=(59,42)).items():
    b.warp('Tidehaven',x,y+1,260);b.tap('UP',16,8);b.step(200);m=b.map,b.pos;b.tap('DOWN',16,8);b.tap('DOWN',16,8);b.step(220);print(k,m,'->',b.map,b.pos,(x,y+1))
b.wr(A,bytes([12]))
for h in(12,23):
    b.wr(A,bytes([h]))
    for m,x,y in(('Tidehaven',15,18),('Tidehaven',30,17),('Tidehaven',55,20),('Tidehaven',17,31),('Tidehaven',55,30),('OldaleTown',37,28)):b.warp(m,x,y,300);b.step(330);cap()
sheet('/tmp/fr/s10.png',3,2)
