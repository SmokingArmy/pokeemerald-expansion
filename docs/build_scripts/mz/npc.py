import sys;sys.path.insert(0,'/home/claude/w/mz')
from look import get
import numpy as np
from PIL import Image,ImageDraw
G='/home/claude/repo/graphics/mugshots/';PAN=(8,24,40)
q=lambda c:tuple(int(min(248,round(v/8)*8)) for v in c)
def wp(p,P):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P))
def make(n,src,M,edit=None):
    a=get(src).astype(int);bg=tuple(a[0,0]);o=np.zeros((64,64,3),int)
    for y in range(64):
        for x in range(64):
            c=tuple(int(v) for v in a[y,x]);o[y,x]=PAN if c==tuple(int(v) for v in bg) else M.get(c,q(c))
    if edit:edit(o,a)
    C=sorted({tuple(int(v) for v in c) for c in o.reshape(-1,3)},key=sum);print(n,len(C))
    while len(C)>15:   # join the two closest tones
        cnt={c:int((o==np.array(c)).all(2).sum()) for c in C};A=min(((sum((u-v)**2 for u,v in zip(p,r)),p,r) for i,p in enumerate(C) for r in C[i+1:] if PAN not in(p,r)))
        _,p,r=A;hi,lo=(p,r) if cnt[p]>=cnt[r] else (r,p);print('  join',lo,'->',hi);o[(o==np.array(lo)).all(2)]=hi;C.remove(lo)
    P=[(0,255,0)]+C+[(0,0,0)]*(15-len(C));ix={c:i+1 for i,c in enumerate(C)}
    b=np.array([[ix[tuple(int(v) for v in o[y,x])] for x in range(64)] for y in range(64)],np.uint8)
    im=Image.fromarray(b,'P');im.putpalette([v for c in P for v in c]);im.save(G+n+'.png',bits=4);wp(G+n+'.pal',P);return P,o
K,HD,HM,HL,HW=(24,24,32),(24,40,56),(40,64,88),(96,128,152),(192,208,224)
C1,C2,C3,G1,G2,GL=(32,32,40),(48,56,72),(80,88,112),(152,104,48),(240,184,96),(240,248,248)
def prof(o,a):
    v=a[...,0]*65536+a[...,1]*256+a[...,2];hair=v==88*65536+104*256+136
    y,x=np.mgrid[:64,:64];o[hair]=HM
    o[hair&((x>=41)|(y>=15+(x%3==0)))]=HD
    # hair swept back: light follows the sweep, with the silver lock on top
    for cx,cy,dx,dy,n,c in((15,11,1,-.42,20,HL),(17,13,1,-.36,15,HD),(24,3,1,.12,18,HL),(33,8,.95,.5,11,HD),(30,5,.95,.42,14,HL),(18,7,1,-.30,17,HW),(19,8,1,-.30,16,HW),(21,9,1,-.24,11,HL)):
        for t in range(n):
            X,Y=int(cx+dx*t),int(round(cy+dy*t))
            if 0<=X<64 and 0<=Y<64 and hair[Y,X]:o[Y,X]=c
    # white uniform -> black coat
    low=y>=46
    for s,t in(((240,240,248),C2),((200,200,216),C1),((144,144,160),C3),((80,80,88),C1)):
        o[low&(v==s[0]*65536+s[1]*256+s[2])]=t
    # gold piping along the open collar and on the shoulder seam
    dark=(v==24*65536+24*256+32)
    for Y in range(49,64):
        X=int(27-(Y-49)*.45);
        if 0<=X<64:o[Y,X]=G2 if Y%4 else G1
        X=int(38-(Y-55)*1.0) if Y>=55 else None
        if X:o[Y,X]=G2 if Y%4 else G1
    for X,Y in((44,53),(45,53),(46,53)):o[Y,X]=G2
    # angular clear glasses
    F=(56,72,96)
    def box(x0,x1,y0,y1):
        for X in range(x0,x1+1):o[y0,X]=K;
        for X in range(x0+1,x1):o[y1,X]=F
        for Y in range(y0,y1):o[Y,x0]=K if Y<y0+2 else F;o[Y,x1]=K if Y<y0+2 else F
    box(14,21,26,32);box(25,35,25,32)
    for X in(22,23,24):o[27,X]=K
    for X in(36,37,38,39):o[26,X]=K
    SK,SL=(216,168,136),(248,216,192)
    for X,Y in((16,24),(17,25),(28,24),(30,23),(29,24),(19,25)):
        if tuple(o[Y,X]) in(K,HD,HM,HL,C1,C2):o[Y,X]=SK
    for Y,row in((27,'skks'),(28,'wkhk'),(29,'wkkw'),(30,'swws')):
        for i,ch in enumerate(row):o[Y,16+i]={'s':SK,'k':K,'w':GL,'h':HL}[ch]
    for X in(15,20):
        for Y in range(27,32):o[Y,X]=SK
    for X in range(15,21):o[31,X]=SK
P,o=make('professor','ACSE10/28.png',{(120,136,176):HD,(56,64,96):HD,(112,72,72):q((168,120,80)),(144,144,160):C3,(80,80,88):C1,(200,200,216):(200,208,216),(240,240,248):GL},prof)
# hologram: the same picture in light blue
H=[(0,255,0)]
for c in P[1:]:
    l=(c[0]*.3+c[1]*.55+c[2]*.15)/255
    H.append(PAN if c==PAN else q((20+l*l*170,60+l*185,110+l*140)))
wp(G+'professor_hologram.pal',H)
make('old_man','Hoenn Mugs/Erico.png',{(255,255,255):(240,240,248),(240,240,255):(240,240,248),(108,96,92):(56,72,128),(128,96,92):(72,96,160),(88,64,60):(40,40,80)})
make('mom','Hoenn Mugs/Nivea.png',{(240,225,184):(144,96,72),(210,181,142):(112,72,64),(158,137,109):(72,48,48),(163,116,166):(216,88,72),(152,96,149):(176,64,64),(106,61,103):(136,48,56),(63,67,66):(80,48,40),(131,127,138):(136,128,152)})
W=Image.new('RGB',(4*330,330));
for i,(n,p) in enumerate((('professor','professor'),('professor','professor_hologram'),('old_man','old_man'),('mom','mom'))):
    im=Image.open(G+n+'.png');pl=[int(v) for l in open(G+p+'.pal').read().split('\n')[3:19] for v in l.split()];im.putpalette(pl);W.paste(im.convert('RGB').resize((320,320),0),(i*330,0))
W.save('/tmp/fr/npc.png')
