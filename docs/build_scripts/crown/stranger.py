"""the man on the screen, as in the dream of the prologue: a hat, a collar, two thin eyes, and static"""
import numpy as np
from PIL import Image
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
PAL=[C(c) for c in('000000','3050a0','4870c0','6090d8','88b8e8','101838','182450','0c1028','e8f8f8','90e8f8','283c80','c02858','701840')]
def face(sd,g=0):
    q=np.random.RandomState(sd);a=np.zeros((64,64),int);n=q.rand(64,64);a[:]=1;a[n>.35]=2;a[n>.62]=3;a[n>.86]=4;a[n<.12]=10
    Y,X=np.mgrid[0:64,0:64];x=X-32
    vg=np.hypot(x/36.,(Y-30)/38.);a[(vg>.92)&(a>2)]=2;a[(vg>1.02)]=np.where(n[vg>1.02]>.5,1,10)
    m=np.zeros((64,64),bool)
    top=6+1.6*np.exp(-(x/3.5)**2)+np.maximum(0,np.abs(x)-7.5)**2*.35                             # crown of the hat, with its dent
    m|=(np.abs(x)<10.6+(Y-6)*.17)&(Y>=top)&(Y<18)
    m|=(np.abs((Y-18.6)+np.cos(x/9.5)*-.9+.4)<3.1-(x/16.5)**2*.8)&(np.abs(x)<28)                 # brim, dipping in front
    m|=(np.abs(x)<10.2-np.maximum(0,Y-31)*.5)&(Y>=18)&(Y<42)                                    # head
    m|=(Y>=43)&(np.abs(x)<9+(Y-43)*3.1-np.maximum(0,Y-48)*2.2)                                   # shoulders
    m|=(np.abs(np.abs(x)-8.6-(41-Y)*.22)<2.6-np.maximum(0,38-Y)*.4)&(Y>=33)&(Y<48)|(np.abs(x)<8)&(Y>=39)      # collar, turned up
    a[m]=5;e=np.zeros_like(m);e[1:]=m[1:]&~m[:-1];a[e]=6
    a[m&(np.abs(x)<14)&(Y==15)]=7;a[m&(np.abs(x)<14)&(Y==14)]=7;a[m&(np.abs(x)<14)&(Y==13)]=6                                 # hat band
    a[m&(Y>=20)&(Y<23)&(np.abs(x)<11)]=7                                                         # shadow under the brim
    for s in(-1,1):
        ex=x*s;E=(ex>2.6)&(ex<7.8)&(np.abs(Y-27.6+ (ex-5.2)*.4)<.75);a[E]=8;a[(ex>1.8)&(ex<8.8)&(np.abs(Y-27.6+(ex-5.2)*.4)<1.5)&~E]=9
    a[m&(np.abs(np.abs(x)-1.5-(Y-46)*.35)<.6)&(Y>46)]=6                                          # coat
    for y in range(0,64,4):r=a[y];a[y]=np.where(r==4,3,np.where(r==3,2,np.where(r==2,1,r)))
    
    if g:
        for y0,h,d in((8,5,5),(24,6,-6),(41,4,8)):a[y0:y0+h]=np.roll(a[y0:y0+h],d,1)
        a[24]=11;a[45]=12;a[8,::2]=9
    
    return a
def save(R='/home/claude/repo/'):
    for n,a in(('stranger',face(3)),('stranger_glitch',face(9,1))):
        i=Image.fromarray(a.astype(np.uint8),'P');i.putpalette([v for c in (PAL+[(0,0,0)]*16)[:16] for v in c]);i.save(R+f'graphics/mugshots/{n}.png',bits=4)
    open(R+'graphics/mugshots/stranger.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in (PAL+[(0,0,0)]*16)[:16]))
if __name__=='__main__':
    P=np.array(PAL,np.uint8);Image.fromarray(np.concatenate([P[face(3)],P[face(9,1)]],1)).resize((1024,512),0).save('/tmp/fr/c.png')
def wall(sd=5):
    """the window of HQ, 160x50, when somebody else turns it into his screen"""
    H_,W_=64,160;q=np.random.RandomState(sd);n=q.rand(H_,W_);a=np.full((H_,W_),1);a[n>.28]=2;a[n>.55]=3;a[n>.82]=4;a[n<.1]=10
    S=1.12;Y,X=np.mgrid[0:H_,0:W_];x=(X-79.5)/S;y=Y/S+3.2;m=np.zeros((H_,W_),bool);ax=np.abs(x)
    top=6+1.6*np.exp(-(x/3.5)**2)+np.maximum(0,ax-7.5)**2*.35
    m|=(ax<10.6+(y-6)*.17)&(y>=top)&(y<18)
    m|=(np.abs((y-18.6)-np.cos(x/9.5)*.9+.4)<3.1-(x/16.5)**2*.8)&(ax<28)
    m|=(ax<10.2-np.maximum(0,y-31)*.5)&(y>=18)&(y<42)
    m|=(y>=39)&(ax<9+(y-39)*4.4-np.maximum(0,y-43)*3.3)
    m|=(np.abs(ax-8.6-(41-y)*.22)<2.6-np.maximum(0,38-y)*.4)&(y>=33)&(y<48)|(ax<8)&(y>=39)
    a[m]=5;e=np.zeros_like(m);e[1:]=m[1:]&~m[:-1];a[e]=6;a[m&(ax<14)&(y>=13.6)&(y<15.6)]=7;a[m&(y>=19.6)&(y<22.6)&(ax<11)]=7
    for s in(-1,1):
        ex=x*s;d=np.abs(y-27.6+(ex-5.2)*.4);E=(ex>2.6)&(ex<7.8)&(d<.75);a[(ex>1.8)&(ex<8.8)&(d<1.5)]=9;a[E]=8
    a[m&(np.abs(ax-1.5-(y-46)*.35)<.45)&(y>46)]=6
    r=a[::4];a[::4]=np.where(r==4,3,np.where(r==3,2,np.where(r==2,1,r)));a[50:]=0;return a
def save_wall(R='/home/claude/repo/'):
    a=wall();T=[]
    for x0,w in((0,8),(8,8),(16,4)):
        for r in range(8):
            for c in range(w):T.append(a[r*8:r*8+8,(x0+c)*8:(x0+c)*8+8])
    i=Image.fromarray(np.concatenate(T).astype(np.uint8),'P');P=(PAL+[(0,0,0)]*16)[:16];i.putpalette([v for c in P for v in c]);i.save(R+'graphics/field_effects/pics/ambient/wall_screen.png',bits=4)
    open(R+'graphics/field_effects/pics/ambient/wall_screen.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in P))
if __name__=='__main__':
    w=np.array(Image.open('/tmp/fr/win.png').convert('RGB'));a=wall()[:50];w[18:68,40:200]=np.array(PAL,np.uint8)[a];Image.fromarray(w[:80]).resize((960,320),0).save('/tmp/fr/c.png')
