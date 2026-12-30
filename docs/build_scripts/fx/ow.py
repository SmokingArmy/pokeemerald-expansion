import sys;sys.path.insert(0,'/home/claude/w/fx')
from fx import *
import numpy as np
from PIL import Image
R='/home/claude/repo/graphics/';NM='cindrite cinderoid obsidinova dewlune tidalune abyslune astrobud florastra verdastra'.split()
pal=lambda n:[tuple(map(int,l.split())) for l in open(R+f'pokemon/{n}/normal.pal').read().replace('\r','').split('\n')[3:19]]
def g16(cx=8,cy=9):
    y,x=np.mgrid[0:16*S,0:16*S];return (x+.5)/S-cx,((y+.5)/S-cy)*1.75
# marks on the ground, one per step (16x16, 6 frames)
def fire_g(f):
    x,y=g16(8,11);o=np.zeros(x.shape,np.uint8);k=1-f/6
    e=np.hypot(x,y);o=over(o,ramp(1-e/(5.6*(.55+.45*k)),[.02,.35,.62],[[7,9,11],[7,8,10],[7,8,9],[3,7,8],[3,7,7],[3,3,7]][f]))
    if f<4:
        for q,(px,h) in enumerate(((-3,6),(0,9),(3,6.5))):
            hh=h*(1-f*.2)*(1+.18*np.sin(f*2+q*2));yy=y/1.75;t=np.clip((1.2-yy)/hh,0,1);w=2.1*(1-t)**.8;m=(np.abs(x-px-1.1*np.sin(t*3+f*1.7+q)*t)<w)&(yy<1.4)&(yy>1.2-hh);o[m]=8;m2=(np.abs(x-px-1.1*np.sin(t*3+f*1.7+q)*t)<w*.55)&(yy<1.2)&(yy>1.2-hh*.62);o[m2]=11 if f<2 else 10
    return o
def water_g(f):
    x,y=g16(8,9);e=np.hypot(x,y);r=1.6+f*1.05;o=ramp(1-np.abs(e-r)/1.15,[.08,.5],[[7,10],[7,10],[6,9],[6,9],[5,8],[5,7]][f])
    if f<3:o=over(o,ramp(1-e/(1.9-f*.4),[.1,.5],[8,14]))
    if f>2:o=over(o,ramp(1-np.abs(e-r*.5)/1.0,[.1],[[9],[8],[6]][f-3]))
    return o
def grass_g(f):
    x,y=g16(8,9);yy=y/1.75;o=np.zeros(x.shape,np.uint8);n=(2.6,4.6,6.4,6.4,6.0,4.6)[f]
    s=star5(x,yy*1.15,n,-np.pi/2+f*.16,.5);o=over(o,ramp(1-s,[0,.16,.55],[[4,6,9],[4,8,11],[5,9,13],[5,9,13],[4,7,10],[3,5,7]][f]))
    for k in range(5):
        if f in(2,3,4):q=k*1.257-np.pi/2+.63+f*.16;d=6.4+(f-2)*.7;o[np.hypot(x-d*np.cos(q),yy-d*np.sin(q))<.75]=14 if f<4 else 9
    return o
def g8():
    y,x=np.mgrid[0:8*S,0:8*S];return (x+.5)/S-4,(y+.5)/S-4
def fire_p(f):
    x,y=g8();r=(2.7,2.4,1.7,1.0)[f];yy=y-.8;t=np.clip((2-yy)/6,0,1);w=r*(1-t)**.7;m=1-np.abs(x-.8*np.sin(t*4+f))/np.maximum(w,.05);m[(yy>2.2)|(yy<2-5.2*(1-f*.17))]=0;return ramp(m,[.02,.45],[[8,12],[8,11],[7,10],[7,8]][f])
def water_p(f):
    x,y=g8();r=(1.6,2.3,2.7,2.2)[f];e=np.hypot(x,y);o=ramp(1-e/r,[.01,.38],[4,7]);o[np.hypot(x+r*.33,y+r*.33)<r*.36]=14
    if f==3:o[(e<r*.55)]=0
    return o
def grass_p(f):
    x,y=g8();o=np.zeros(x.shape,np.uint8);return leaf(o,x,y,0,0,3.7,(.3,1.1,2.0,2.7)[f],(3,8,12))
L=[(fire_g,fire_p),(water_g,water_p),(grass_g,grass_p)]
if __name__=='__main__':
    import os;D=R+'field_effects/pics/multiverse/';os.makedirs(D,exist_ok=True);W=Image.new('RGB',(12*70,3*70),(110,170,110))
    for e,(G,P) in enumerate(L):
        p=pal(NM[e*3]);fl=[v for c in p for v in c]
        for n,F,k in(('ground',G,6),('air',P,4)):
            fr=[down(F(i)) for i in range(k)];im=Image.fromarray(np.concatenate(fr),'P');im.putpalette(fl);im.save(D+f'{("fire","water","grass")[e]}_{n}.png',bits=4)
            for i,q in enumerate(fr):t=Image.fromarray(q,'P');t.putpalette(fl);W.paste(t.convert('RGB').resize((64,64),0),((i+(6 if n=='air' else 0))*70,e*70),Image.fromarray(((q>0)*255).astype(np.uint8)).resize((64,64),0))
    # second battle frame
    from scipy.ndimage import label
    X=Image.new('RGB',(9*200,200),(150,170,190))
    for i,n in enumerate(NM):
        f=R+f'pokemon/{n}/anim_front.png';im=Image.open(f);a=np.array(im)[:64];l,c=label(a>0,np.ones((3,3)));mc=np.argmax([(l==j).sum() for j in range(1,c+1)])+1;o=np.zeros_like(a);b=np.where(l==mc,a,0);ys=np.where(b>0)[0];t,h=ys.min(),ys.max()-ys.min()+1
        for y in range(64):
            fr=(y-t)/h;s=0
            if i//3==2:s=2 if fr<.22 else 1 if fr<.5 else 0
            elif i//3==0:s=-1 if fr<.42 else 0
            else:s=1 if fr<.34 else -1 if fr>.72 else 0
            o[y]=np.roll(b[y],s)
        for j in range(1,c+1):
            if j!=mc:
                m=l==j;dy,dx=(-2,(j%2)*2-1) if i//3==0 else (-2 if j%2 else 2,1 if j%2 else -1);q=np.roll(np.where(m,a,0),(dy,dx),(0,1));o=np.where((q>0),q,o)
        im2=Image.fromarray(np.concatenate([a,o]),'P');im2.putpalette(im.getpalette());im2.save(f,bits=4);pp=im2.convert('RGB').crop((0,64,64,128)).resize((192,192),0);X.paste(pp,(i*200,0),Image.fromarray(((o>0)*255).astype(np.uint8)).resize((192,192),0))
    Y=Image.new('RGB',(1800,420),(255,255,255));Y.paste(W,(0,0));Y.paste(X,(0,215));Y.save('/tmp/fr/ow.png')
