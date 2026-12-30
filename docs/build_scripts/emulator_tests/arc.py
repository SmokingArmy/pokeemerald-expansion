exec(open('new.py').read())
S2={l.split()[2]:int(l.split()[0],16) for l in open('bot.sym') if len(l.split())==3}
g=lambda:struct.unpack('<I',b.rd(S2['sFlight'],4))[0]
b.flag(0x860,1);o=[];b.warp('NeonCity_Arcade',7,4,150);b.tap('UP',4,20)
for i in range(12):
    if g():break
    b.tap('A',4,50)
b.step(80);import re
import sys;SK=int(sys.argv[1]) if len(sys.argv)>1 else 1
last=0;f=0;slow=[]
while g() and f<16000:
    P=g();raw=b.rd(P,60);x=struct.unpack_from('<i',raw,24)[0]/256
    # rocks from sprites: read oam objects 32x32
    k=['A'];rocks=[]
    sp=b.rd(S2['gSprites'],64*68)
    for i in range(64):
        q=sp[i*68:i*68+68];fl=q[62] if 0 else q[0x3E];a=struct.unpack_from('<HHH',q,0);sx,sy=struct.unpack_from('<hh',q,0x20)
        if (q[0x3E]&1) and (a[1]>>14)==2 and (a[0]>>14)==0 and -20<sy<110:rocks.append((sy,sx))
    if SK and rocks:
        sy,sx=max(rocks);
        if abs(sx-x)>6:k.append('RIGHT' if sx>x else 'LEFT')
    b.step(2,tuple(k));f+=2
    if f%300==0:cap()
    if f%4000==0:print(f,'x',round(x),'rocks',len(rocks))
    if f>9000 and f%40==0:b.tap('START',2,2)
    # game over: press A freshly
    if f%50==0:b.step(2);b.tap('A',2,1)
print('frames',f,'best',b.var(0x405C));b.step(200);cap()
n=len(o);W=Image.new('RGB',(6*240,-(-n//6)*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
W.save('/tmp/fr/arc.png')
