"""The man with the hat: small one from the hat man of the people sheet, battle picture drawn after the shadow of the dream"""
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
R='/home/claude/repo/graphics/'
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
NV=[C(c) for c in('0c1020','141c38','202c54','30447c','4868a8','78a0d8')];CY=[C(c) for c in('48d8f0','e8ffff')];BAN=C('704ab8')
def small():
    i=Image.open(R+'object_events/pics/people/scott.png');a=np.array(i);p=np.array(i.getpalette()[:48]).reshape(-1,3);bg=a[0,0];o=np.zeros_like(a)
    pal=[(120,168,120)]+[C(c) for c in('0c1020','28345c','40508c','5c70b0','88a0d8','b0c8f0')]+CY+[C('9068d8'),C('58406c'),C('8068a0')]
    for k in range(16):
        c=p[k];l=c@(.3,.59,.11);warm=int(c[0])-int(c[2])>30
        if k==bg:continue
        if warm:o[a==k]=10 if l<150 else 11
        else:o[a==k]=1 if l<22 else 2 if l<50 else 3 if l<80 else 4 if l<120 else 5
    print([(k,tuple(p[k])) for k in np.unique(a)])
    for f in range(9):
        x0=f*32;dy=-1 if f in(3,4,5,6,7,8) else 0;q=o[:,x0:x0+32];F=q[15:23];F[(F==10)|(F==11)]=1
        F=q[15:23,8:24];F[(F==5)]=1
        for x in((12,13,17,18) if f in(0,3,4) else (12,13) if f in(2,7,8) else ()):q[17+dy+(1 if f in(2,7,8) else 0),x]=8 if x in(13,17) else 7
        b=q[11+dy];b[(b>=2)&(b<=5)]=9
    return o,pal
def big():
    S=4;im=Image.new('L',(64*S,64*S),0);d=ImageDraw.Draw(im);P=lambda L,v:d.polygon([(x*S,y*S) for x,y in L],fill=v)
    P([(24,59),(31,59),(31,63),(21,63)],10);P([(33,59),(40,59),(43,63),(33,63)],10)          # shoes
    P([(25,40),(39,40),(40,60),(33,60),(32,48),(31,60),(24,60)],20)                              # legs
    P([(20,20),(27,16),(37,16),(44,20),(47,34),(50,55),(44,58),(40,52),(37,34),(35,28),(29,28),(27,36),(24,52),(20,58),(13,55),(17,34)],30)  # the coat, open below
    P([(27,17),(37,17),(36,40),(28,40)],40)                                                       # shirt
    P([(20,20),(24,19),(24,38),(21,44),(17,44),(15,40),(17,30)],50);P([(44,20),(40,19),(40,38),(43,44),(47,44),(49,40),(47,30)],50)          # sleeves
    P([(17,42),(22,42),(22,47),(18,47)],60);P([(42,42),(47,42),(46,47),(42,47)],60)            # gloves
    P([(23,17),(27,11),(37,11),(41,17),(38,24),(34,20),(30,20),(26,24)],70)                    # collar, turned up
    P([(27,7),(37,7),(37,15),(34,18),(30,18),(27,15)],80)                                         # a face in the dark
    d.ellipse((18*S,6*S,46*S,11.5*S),fill=90);P([(25,8),(26,1),(31,2),(37,1),(39,8)],100);P([(25,6),(39,6),(39,8.6),(25,8.6)],110)
    z=np.array(im)[S//2::S,S//2::S];o=np.zeros((64,64),int);Y,X=np.mgrid[0:64,0:64]
    base={10:2,20:2,30:3,40:2,50:3,60:2,70:4,80:1,90:3,100:3,110:9}
    for k,c in base.items():o[z==k]=c
    g=nd.gaussian_filter((z==30).astype(float)+(z==50),1.2)
    q=(z==30);o[q&((X-32+(Y-20)*np.where(X<32,.28,-.28)).astype(int)%7==0)]=2                     # folds
    o[q&((X-31+(Y-20)*np.where(X<32,.28,-.28)).astype(int)%7==0)&(Y>30)]=4
    o[(z==50)&(X%64<np.where(X<32,18+np.abs(Y-30)*.08,42.5))]=4;o[(z==50)&(np.abs(X-23)<1)]=2;o[(z==50)&(np.abs(X-46)<1)]=2
    o[(z==40)&(np.abs(X-32)<1.2)]=9;o[(z==40)&(np.abs(X-32)<1.2)&(Y%5==0)]=10
    o[(z==70)&(np.abs(X-32)<3)]=3;o[(z==100)&(X<29)]=4;o[(z==100)&(X>36)]=2;o[(z==90)&(Y<8)]=4;o[(z==90)&(Y>9)]=2;o[z==60]=5;o[(z==60)&(Y>45)]=3
    m=z>0;out=nd.binary_dilation(m)&~m;o[out]=1
    for a,b in((10,20),(20,30),(30,50),(50,60),(30,40),(70,30),(80,70),(90,80),(90,70),(100,90)):     # lines between the parts
        e=(z==a)&nd.binary_dilation(z==b);o[e&(o!=9)]=1
    rim=m&~np.roll(m,1,1)&(X<34);o[rim]=6;o[rim&(Y%9==0)]=5                                      # the light of the screen
    for x,y,c in((28,12,7),(29,12,8),(30,13,7),(33,13,7),(34,12,8),(35,12,7),(29,13,7),(34,13,7)):o[y,x]=c
    o[out&(np.roll(m,-1,1)|np.roll(m,-1,0))]=5;o[out&~(np.roll(m,-1,1)|np.roll(m,-1,0))]=4   # blue light all round him: he stands in front of the dark
    pal=[(115,197,164)]+NV+CY+[BAN,C('58406c'),C('8068a0')];return o,pal
def save(a,pal,f):
    P=(list(pal)+[(0,0,0)]*16)[:16];i=Image.fromarray(a.astype(np.uint8),'P');i.putpalette([int(v) for c in P for v in c]);i.save(f,bits=4)
    return P
if __name__=='__main__':
    a,p=small()
    # eyes: two lights where the face looks at us
    save(a,p,'/tmp/fr/s1.png');b,q=big();save(b,q,'/tmp/fr/s2.png')
    o=Image.new('RGB',(1500,700),(120,168,120));o.paste(Image.open('/tmp/fr/s1.png').convert('RGB').resize((1440,160),0),(0,0));o.paste(Image.open('/tmp/fr/s2.png').convert('RGB').resize((512,512),0),(0,170));o.paste(Image.open('/tmp/fr/s2.png').convert('RGB').resize((128,128),0),(600,170));o.save('/tmp/fr/a.png')
