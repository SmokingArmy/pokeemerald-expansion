exec(open('new.py').read())
import sys;m,x,y,n,st,sp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
cmd(0xBEE3);cmd(0xBEE1,sp,100) if sp else None
b.warp(m,x,y,150);b.settle()
walk=sys.argv[7].split(',') if len(sys.argv)>7 else []
for i in range(n):
    if walk:b.step(st,(walk[i%len(walk)],) if walk[i%len(walk)]!='-' else ())
    else:b.step(st)
    cap()
W=Image.new('RGB',(6*240,(len(o)+5)//6*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%6*240,i//6*160))
W.save(f'/tmp/fr/am_{m}.png')
