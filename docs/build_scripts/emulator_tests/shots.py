exec(open('sea1.py').read().split("if __name__")[0])
A=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sLightingPreview'][0]
b.wr(A,bytes([12]));P=[]
for m,x,y in(('Route103Coast',33,25),('Tidehaven',36,19),('Tidehaven',44,34),('Tidehaven',54,33)):b.warp(m,x,y,300);b.step(40);cap()
b.wr(A,bytes([23]));b.var(0x4091,3)
for m,x,y in(('Tidehaven',53,34),('Tidehaven',44,34)):b.warp(m,x,y,300);b.step(330);cap()
sheet('/tmp/fr/sh.png',3,3)
