"""The rift: a hole in the air, 8 frames of 64x64"""
import numpy as np;from PIL import Image
R='/home/claude/repo/'
PAL=['ff00ff','0a0418','1a0a38','30105c','501a88','7828b4','a838d0','d858e0','f090f0','ffd8ff','ffffff','2858c8','48a0f0','a0e8ff','200848','680c50']
rgb=[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in PAL]
rng=np.random.RandomState(4);jag=rng.rand(48)
def frame(f):
    a=np.zeros((64,64),np.uint8);ph=f/8*2*np.pi
    for y in range(64):
        for x in range(64):
            dx,dy=(x-31.5)/.86,(y-31.5);r=np.hypot(dx,dy);t=np.arctan2(dy,dx)
            # ragged edge that crawls around
            u=(t/(2*np.pi)*24)%24;j=1.9*np.sin(t*5+ph)+1.5*np.sin(t*9-ph*2)+1.0*np.sin(t*14+ph*3)
            e=24+j
            if r>e+3.2:continue
            if r>e+1.6:a[y,x]=5 if (x+y)%2 else 0;continue
            if r>e:a[y,x]=7;continue
            if r>e-1.5:a[y,x]=9;continue
            if r>e-2.8:a[y,x]=8;continue
            if r>e-4.4:a[y,x]=6;continue
            s=np.sin(3*t+r*.42-ph)   # three arms, one third of a turn in 8 frames
            q=r/e
            if s>.86:c=13 if q<.5 else 12 if q<.72 else 7
            elif s>.6:c=12 if q<.35 else 11 if q<.6 else 6
            elif s>.2:c=5 if q>.45 else 11
            elif s>-.3:c=4
            elif s>-.7:c=3
            else:c=2 if q>.3 else 14
            if r<7.5:c=13 if r>5.5 else 10
            a[y,x]=c
    # sparks that leave the edge
    for k in range(6):
        t=k*2.399+.4;g=(f+k*3)%8;r=27+g*.6
        if g<5:
            x,y=int(31.5+np.cos(t+g*.09)*r*.9),int(31.5+np.sin(t+g*.09)*r)
            if 0<=x<63 and 0<=y<63:a[y,x]=10 if g<2 else 8;a[y,x+1]=8 if g<3 else a[y,x+1]
    return a
o=np.vstack([frame(f) for f in range(8)]);i=Image.fromarray(o,'P');i.putpalette(sum(rgb,()));i.save(R+'graphics/field_effects/pics/ambient/rift.png',bits=4)
open(R+'graphics/field_effects/pics/ambient/rift.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in rgb))
s=Image.new('RGB',(8*64*2,128),(90,130,120))
for f in range(8):
    m=Image.fromarray((o[f*64:f*64+64]>0).astype('u1')*255);s.paste(i.convert('RGB').crop((0,f*64,64,f*64+64)).resize((128,128),0),(f*128,0),m.resize((128,128),0))
s.save('/tmp/fr/rift.png')
