exec(open('sea1.py').read().split("if __name__")[0])
A=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sLightingPreview'][0]
for x,y in((23,12),(27,18),(45,18),(32,28),(44,33),(25,44),(53,37),(16,36),(59,43)):b.warp('Tidehaven',x,y,260);b.step(60);snap('t')
b.wr(A,bytes([23]))
for x,y in((21,14),(45,18),(44,33),(56,32)):b.warp('Tidehaven',x,y,260);b.step(320);snap('n')
sheet('/tmp/fr/s2.png')
