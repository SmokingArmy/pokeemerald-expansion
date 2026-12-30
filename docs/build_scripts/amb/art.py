from PIL import Image,ImageDraw
import numpy as np,os
R='/home/claude/repo/';OUT=R+'graphics/field_effects/pics/ambient/';os.makedirs(OUT,exist_ok=True)
def palf(p):v=open(p).read().split()[3:51];return [int(x) for x in v]
def save(a,name,pal):
    im=Image.fromarray(a.astype(np.uint8));im.putpalette((pal+[0]*48)[:48]);im.save(OUT+name+'.png',bits=4)
def wpal(p,name):_w(p,name)
def _w(p,name):open(OUT+name+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(p[i*3:i*3+3]) for i in range(16)))
ow=lambda s:np.array(Image.open(R+f'graphics/pokemon/{s}/overworld.png'))
# ---- Pidgey: two ground poses, two wing beats (16x16 each)
b=ow('pidgey');side=b[:,4*32:5*32][15:31,8:24].copy();peck=np.zeros((16,16),np.uint8);src=side
peck[1:,:]=side[:-1,:];h=side[2:9,:].copy()                     # head dips
peck=side.copy();peck[2:8,:9]=0;peck[4:10,1:9]=np.where(side[2:8,2:10]>0,side[2:8,2:10],peck[4:10,1:9])
body=side.copy();body[14:,:]=0
def wing(up):
    a=np.zeros((16,16),np.uint8);body2=np.zeros((16,16),np.uint8);dy=1 if up else -1
    body2[max(dy,0):16+min(dy,0)]=body[max(-dy,0):16-max(dy,0)];a=body2
    im=Image.new('L',(16,16));d=ImageDraw.Draw(im)
    p=[(6,9),(8,3),(12,0),(14,1),(12,6),(11,10)] if up else [(6,8),(7,12),(10,15),(13,15),(12,11),(11,8)]
    d.polygon(p,fill=3,outline=6);w=np.array(im);a=np.where(w>0,w,a)
    for q in ((10,4),(9,6),(11,6)) if up else ((9,12),(10,13),(9,10)):a[q[1],q[0]]=4
    return a
pg=[side,peck,wing(1),wing(0)];pp=palf(R+'graphics/pokemon/pidgey/overworld_normal.pal');save(np.concatenate(pg,1),'pidgey',pp);wpal(pp,'pidgey')
for s in('pidgeotto','pidgeot','noctowl'):
    a=ow(s)[:,4*32:6*32];p=palf(R+f'graphics/pokemon/{s}/overworld_normal.pal');save(a,s,p);wpal(p,s)
# ---- space: one palette for everything
SP=[0,0,0, 24,16,40, 56,64,96, 104,120,152, 168,184,208, 240,248,248, 40,152,208, 136,232,248, 232,64,152, 255,168,216, 248,192,64, 255,240,168, 72,216,120, 24,96,56, 88,40,136, 184,120,232];wpal(SP,'space')
def G(rows):return np.array([[0 if c=='.' else int(c,16) for c in r] for r in rows],np.uint8)
st=[G(['........']*3+['...3....']+['........']*4),G(['........']*2+['...3....','..353...','...3....']+['........']*3),G(['........','...4....','...5....','.45554..','...5....','...4....','........','........']),
    G(['...4....','...5....','..353...','455555 4'.replace(' ','4')[:7]+'.','..353...','...5....','...4....','........'])]
save(np.concatenate(st,1),'star',SP)
sh=np.zeros((16,32),np.uint8)                                     # head at lower left, tail up to the right
for i in range(26):
    x,y=3+i,12-i//2.6
    y=int(y);c=5 if i<6 else 7 if i<12 else 4 if i<18 else 3 if i<22 else 2
    if i<22 or i%2:sh[y,x]=c
    if i<9:sh[y-1,x]=max(sh[y-1,x],7 if i<5 else 6)
for x,y,c in((3,12,5),(4,12,5),(3,11,5),(4,11,5),(2,12,7),(3,13,7),(4,13,7),(2,11,7),(5,12,5)):sh[y,x]=c
save(sh,'shooting_star',SP)
def ufo(k):
    a=np.zeros((16,32),np.uint8);im=Image.new('L',(32,16));d=ImageDraw.Draw(im)
    d.ellipse((10,0,21,11),fill=6,outline=1);d.ellipse((11,1,20,9),fill=6);d.ellipse((12,2,15,5),fill=7);d.point((13,3),fill=5)
    d.ellipse((14,4,17,8),fill=12);d.point([(14,5),(17,5)],fill=1)                       # the pilot
    d.ellipse((2,6,29,13),fill=3,outline=1);d.ellipse((4,6,27,10),fill=4);d.arc((3,6,28,12),200,340,fill=5);d.line((6,12,25,12),fill=2)
    d.rectangle((11,5,20,6),fill=0) if 0 else None
    for i,x in enumerate((5,10,15,20,25)):
        c=[8,10,12][(i+k)%3];d.rectangle((x,10,x+1,10),fill=c)
    for x in range(9,23,2):
        if (x//2+k)%2:d.point((x,14),fill=7)
    return np.array(im)
save(np.concatenate([ufo(k) for k in range(3)],1),'ufo',SP)
# ---- little lights that hang in a tree: 3 moments of 32x32, for two moods
B=[(8,10),(15,6),(22,11),(11,17),(19,18),(25,20),(6,21),(15,24)]
def lights(cols,k):
    a=np.zeros((32,32),np.uint8)
    for i,(x,y) in enumerate(B):
        dim,br,hot=cols[i%len(cols)];s=(i+k)%3
        a[y,x]=a[y,x+1]=a[y+1,x]=a[y+1,x+1]=dim if s==0 else br
        if s==2:
            a[y,x]=hot
            for q in((y-1,x),(y+2,x+1),(y,x+2),(y+1,x-1)):a[q]=dim
    return a
save(np.concatenate([lights([(3,10,11),(6,7,5)],k) for k in range(3)],1),'tree_lights_gold',SP)
save(np.concatenate([lights([(8,9,5),(6,7,5)],k) for k in range(3)],1),'tree_lights_pink',SP)
for n in('pidgey','pidgeotto','pidgeot','noctowl'):
    P=np.array(palf(OUT+n+'.pal')).reshape(-1,3);u=np.unique(np.array(Image.open(OUT+n+'.png')));k=min((int(P[v].sum()),int(v)) for v in u if v)[1];print(n,'darkest',P[k])
    im=Image.new('L',(16,8));ImageDraw.Draw(im).ellipse((2,2,13,6),fill=k);save(np.array(im),'shadow_'+n,P.ravel().tolist())
W=Image.new('RGB',(1500,760),(120,176,120));y=4
def show(n,x,y,z,pal,bg=None):
    a=np.array(Image.open(OUT+n+'.png'));P=np.array(palf(OUT+pal+'.pal')).reshape(-1,3).astype(np.uint8)
    if bg:W.paste(bg,(x,y,x+a.shape[1]*z,y+a.shape[0]*z))
    W.paste(Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0))
show('pidgey',4,4,9,'pidgey')
for i,s in enumerate(('pidgeotto','pidgeot','noctowl')):show(s,600+i*290,4,4,s)
D=(16,0,40);show('star',4,170,9,'space',D);show('shooting_star',310,170,9,'space',D);show('ufo',620,170,9,'space',D);show('tree_lights_gold',4,340,7,'space',(24,56,136));show('tree_lights_pink',700,340,7,'space',(72,24,104));W.save('/tmp/fr/amb.png')
