"""Green turns to orange step by step, over the borders of Bellin into both routes. The mixed trees use one block list all three maps share."""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/r102','/home/claude/w/harvest'];import os
os.chdir('/home/claude/w/r102');from falls import *;import falls
os.chdir('/home/claude/w/harvest')
z=dict(np.load('final.npz'));BPM,BPA=z['PM'].copy(),z['PA'].copy();BD=z['d'].copy();OR_=4
OPM=np.asarray(mapr.TS('gTileset_EvermereOutdoors').meta).reshape(-1,12).copy();OPA=np.asarray(mapr.TS('gTileset_EvermereOutdoors').attr).copy()
if len(OPM)<512:OPM=np.vstack([OPM,np.zeros((512-len(OPM),12),OPM.dtype)]);OPA=np.r_[OPA,np.zeros(512-len(OPA),OPA.dtype)]
inb={int(v)&1023 for v in BD.ravel()};pool=[i for i in range(1,512) if not OPM[i].any() and i not in inb]
# blocks the town made for itself in slots the routes still need stay in the town; shared ones must be free in both
APM,APA=OPM.copy(),OPA.copy();new={}
f101='/home/claude/w/harvest/r101.bin';m1=mapr.Map('LAYOUT_ROUTE101')
if not os.path.exists(f101):np.asarray(m1.d).astype('<u2').tofile(f101)
D1=np.fromfile(f101,'<u2').reshape(m1.h,m1.w).astype(int);D2=K.d
PIECE={}
for k in(0,1):
    for n,q in(('top',T_TOP[k]),('mid',T_MID[k]),('bot',T_BOT[k])):PIECE[n,k]=set(q)
PIECE['L',0]={0x7080,0x7081};PIECE['R',0]={0x7480,0x7481}
swp=lambda e,s:[(v&0xFFF|OR_<<12) if v in s else v for v in e]
def shared(e,a):
    k=(tuple(e),a)
    if k not in new:i=pool.pop(0);new[k]=i;APM[i]=e;APA[i]=a;BPM[i]=e;BPA[i]=a
    return new[k]
def recolor(d,ent,att,trees,plants,rnd,chance,name):
    n=0;E={}
    def g(x,y):
        if (x,y) not in E:i=int(d[y,x])&1023;E[x,y]=[int(v) for v in ent(i)],int(att(i))
        return E[x,y]
    H,W=d.shape;ch=set()
    def sw(x,y,s):
        if 0<=x<W and 0<=y<H:
            e,a=g(x,y);q=swp(e,s)
            if q!=e:E[x,y]=q,a;ch.add((x,y))
    for x,y in trees:
        p=chance(y)
        if rnd.rand()>=p:continue
        n+=1
        for k in(0,1):sw(x+k,y-1,PIECE['top',k]);sw(x+k,y,PIECE['mid',k]);sw(x+k,y+1,PIECE['bot',k])
        sw(x-1,y,PIECE['L',0]);sw(x+2,y,PIECE['R',0])
    for x,y in plants:                                 # bushes and small conifers: the whole block
        if rnd.rand()<chance(y):
            for q in((x,y),(x,y+1)) if int(d[y,x])&1023==56 else ((x,y),):
                if not 0<=q[1]<H:continue
                e,a=g(*q);E[q]=[(v&0xFFF|OR_<<12) if v>>12==7 and v&1023 not in(1,2,3,4) else v for v in e],a;ch.add(q)
    for x,y in ch:e,a=E[x,y];d[y,x]=shared(e,a)|int(d[y,x])&0xFC00
    print(name,'trees',n,'of',len(trees),'blocks left',len(pool))
def trees(d,ent,rows):return [(x,y) for y in rows if 0<=y<d.shape[0] for x in range(d.shape[1]) if 0x700d in [int(v) for v in ent(int(d[y,x])&1023)]]
def plants(d,rows):return [(x,y) for y in rows if 0<=y<d.shape[0] for x in range(d.shape[1]) if int(d[y,x])&1023 in(2,56)]
be=lambda i:BPM[i] if i<512 else z['SM'][i-512];ba=lambda i:BPA[i] if i<512 else z['SA'][i-512]
rnd=np.random.RandomState(11)
rn,rs=range(0,9),range(41,49)
north=lambda y:.38+.045*y;south=lambda y:.75-.055*(y-41)
recolor(BD,be,ba,trees(BD,be,rn),plants(BD,rn),rnd,north,'Bellin north');recolor(BD,be,ba,trees(BD,be,rs),plants(BD,rs),rnd,south,'Bellin south')
s1=np.asarray(m1.S.meta).reshape(-1,12);a1=np.asarray(m1.S.attr);e1=lambda i:OPM[i] if i<512 else s1[i-512];A1=lambda i:OPA[i] if i<512 else a1[i-512]
recolor(D1,e1,A1,trees(D1,e1,range(0,16)),plants(D1,range(0,16)),rnd,lambda y:max(0,.34-.022*y),'Route 101')
recolor(D2,K.ent,K.att,trees(D2,K.ent,range(26,45)),[q for q in plants(D2,range(26,45)) if q[0]>28],rnd,lambda y:max(0,.36-.02*(44-y)),'Route 102')
# old man's house: its four blocks leave colour set 4 free for the leaves
P4=np.array(K.P.pals[4],float)
for i in(519,527,551,559):
    e=K.ent(i)
    for q,v in enumerate(e):
        if v>>12==4 and v&1023:
            t=np.asarray(K.P.tiles)[v&1023] if v&1023<512 else K.T[(v&1023)-512];rgb=P4[t];m=t>0
            if v&1024:rgb,m=rgb[:,::-1],m[:,::-1]
            if v&2048:rgb,m=rgb[::-1],m[::-1]
            p=min((9,10,11,12),key=lambda k:(((rgb[:,:,None]-K.pal[k][None,None,1:])**2*W3).sum(3).min(2)*m).sum());e[q]=K.tile(rgb,m,p)
    K.SM[i-512]=e
AP4=z['pal4']
np.savez('blend.npz',BD=BD,BPM=BPM,BPA=BPA,APM=APM,APA=APA,D1=D1,D2=D2,pal4=AP4)
def pic(d,PM_,S_meta,T,Ptiles,ppal,spal,path):
    m=mapr.Map('LAYOUT_ROUTE101');m.P.meta=PM_.ravel();m.S.meta=S_meta.ravel();m.P.tiles=Ptiles;m.S.tiles=T
    for k,v in ppal.items():m.P.pals[k]=[tuple(int(q) for q in c) for c in v]
    for k,v in spal.items():m.S.pals[k]=[tuple(int(q) for q in c) for c in v]
    m.cache={};m.d=d;m.h,m.w=d.shape;i=m.render(d).convert('RGB');i.save(path);return i
if __name__=='__main__':
    ot=np.asarray(mapr.TS('gTileset_EvermereOutdoors').tiles);op={k:np.array(K.P.pals[k]) for k in(1,2,3,5)}
    b=pic(BD,BPM,z['SM'],z['T'],z['TP'],{k:z['pal%d'%k] for k in range(1,6)},{k:z['pal%d'%k] for k in range(6,13)},'/tmp/fr/Bellin.png')
    a=pic(D1,APM,s1,np.asarray(m1.S.tiles),ot,{4:AP4,**op},{k:np.array(m1.S.pals[k]) for k in range(6,13)},'/tmp/fr/R101.png')
    c=pic(D2,APM,K.SM,K.T,ot,{4:AP4,**op},{k:K.pal[k] for k in range(6,13)},'/tmp/fr/R102.png')
    W=Image.new('RGB',(1232,720+784+784));W.paste(c,(0,0));W.paste(b,(432,720));W.paste(a,(432,1504));W.save('/tmp/fr/chain.png')
