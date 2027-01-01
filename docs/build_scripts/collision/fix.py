exec(open('/home/claude/w/col/ov.py').read().split("if __name__")[0])
import struct,random
random.seed(4)
FREE,LEFT=pickle.load(open('/tmp/F.pkl','rb'));OUT=pickle.load(open('/tmp/R.pkl','rb'));RC=pickle.load(open('/tmp/fr.pkl','rb'))[1]
SKIP={'DrescoCity','DrescoCity_Gym','DrescoCity_Hangar','DrescoCity_RedDoor_Lab','GalaxyRoute','NebulaneBase','NebulaneBase_HQ','NebulaneBase_LaunchPad','Tidehaven_HarborOffice','BlueTown','NeonCity_Mart'}
CH=collections.defaultdict(dict)   # map -> (x,y) -> value
def V(m,x,y):M=load(m);return CH[m].get((x,y),M['d'][y*M['w']+x])
def setv(m,x,y,i=None,c=None,e=None):
    v=V(m,x,y);CH[m][x,y]=((v&1023) if i is None else i)|((v>>10&3) if c is None else c)<<10|((v>>12) if e is None else e)<<12
bd=json.load(open('/tmp/bad.json')) if os.path.exists('/tmp/bad.json') else {}
for m,L in FREE.items():
    if m in SKIP:continue
    for x,y,e in L:
        if m=='Aerie' and 70<=x<=80 and y<14:continue
        if m=='CorruptedWorld' and V(m,x,y)&1023 and (x,y)==(38,63):continue
        if [x,y] in bd.get(m,[]):continue
        if m in('LittlerootTown','Route102','Route101','Route103Coast','EvermereLakeside','SkybreakEdge'):
            # only real ground, not the corner of a tree crown
            p=pic(m,x,y);g=p.reshape(-1,3).astype(int);
            if len({tuple(q) for q in g})>6:continue
        setv(m,x,y,c=0,e=e)
def comp(m,lo,keep=lambda x,y:True):
    M=load(m)
    for o in OUT[m]:
        if o[3]==lo:
            for x,y in o[4]:
                if keep(x,y):setv(m,x,y,c=0,e=3)
            return
    raise SystemExit((m,lo))
comp('OldaleTown',(26,7,49,8),lambda x,y:x<49);comp('OldaleTown',(0,7,22,8),lambda x,y:x>0)
comp('Willowmere',(67,18,74,21));comp('Willowmere',(67,25,71,27));comp('MountainRoad',(0,20,8,20))
RW=load('Windward')
for q in((60,10,61,16),(57,8,60,9)):
    o=[o for o in OUT['Windward'] if o[3]==q][0]
    for x,y in o[4]:
        E={RW['d'][(y+b)*RW['w']+x+a]>>12 for a in range(-2,3) for b in range(-1,2) if (x+a,y+b) in RC['Windward']};print('wind',x,y,E,end=' ')
comp('StillControl',(10,15,16,15));comp('StillControl',(0,15,6,15))
for x in range(14,61):   # Emberline: the last row before the cliff line
    if V('Emberline',x,51)>>10&3 and any(o[0]>=3 and (x,51) in o[4] for o in OUT['Emberline']):setv('Emberline',x,51,c=0,e=3)
for x,y in [(x,13) for x in range(19,28)]+[(27,12),(18,14),(25,14),(26,14),(27,14)]:setv('LittlerootTown',x,y,c=0,e=3)
# --- real barriers where the ground goes on
for y in list(range(12,20))+list(range(22,34))+list(range(37,42)):setv('Emberline',0,y,i=9,c=1)
for y in list(range(12,20))+list(range(22,36))+list(range(39,44)):setv('Emberline',73,y,i=18,c=1)
# Meridian: flower hedges round the park
M=load('Meridian');w=M['w'];g=lambda x,y:M['d'][y*w+x]&1023
HP=[[g(x,y) for x in range(73,76)] for y in(13,14)];HK=[[g(x,y) for x in range(76,79)] for y in(13,14)];print('\nhedge',HP,HK)
plain={V('Meridian',x,y)&1023 for o in OUT['Meridian'] for x,y in o[4]}
cn=collections.Counter(V('Meridian',x,y)&1023 for o in OUT['Meridian'] for x,y in o[4]);print('ground',cn.most_common(8));GR=[i for i,_ in cn.most_common(1)]
def hedge(y0,x0,x1,k=0):
    x=x0
    while x<=x1:
        if V('Meridian',x,y0)&1023 not in plain or V('Meridian',x,y0+1)&1023 not in plain:x+=1;continue
        n=0
        while x+n<=x1 and n<3 and V('Meridian',x+n,y0)&1023 in plain and V('Meridian',x+n,y0+1)&1023 in plain:n+=1
        r=x
        while r<=x1 and V('Meridian',r,y0)&1023 in plain and V('Meridian',r,y0+1)&1023 in plain:r+=1
        if r-x==4:n=2
        if n<2:x+=1;continue
        H=(HP,HK)[k%2];k+=1
        for j in range(n):
            s={3:[0,1,2],2:[0,2]}[n][j]
            for b in(0,1):setv('Meridian',x+j,y0+b,i=H[b][s],c=1)
        x+=n
plain=set(GR);hedge(8,57,85);hedge(64,10,82)
# River Road: bushes, one on the sand
S='RiverRoad'
for x in range(60,65):
    if V(S,x,39)&1023 in(757,749,794):setv(S,x,39,i=847,c=1)
lay=[l for l in world.LAY.values() if l['secondary_tileset']=='gTileset_RiverRoad'];usedm=set()
for l in lay:usedm|={struct.unpack('<H',open(R+l['blockdata_filepath'],'rb').read()[k:k+2])[0]&1023 for k in range(0,l['width']*l['height']*2,2)}
pic(S,0,0);RL=LY[load(S)['j']['layout']];fr_=[i for i in range(1023,600,-1) if i not in usedm][:3];print('river slots',fr_,len(lay))
nm=RL.S.meta.copy();na=RL.S.attr.copy();BU=[0xb2d5,0xb2d6,0xb2d7,0xb2d8]
for x,nid in zip((57,58,59),fr_):
    i=V(S,x,39)&1023;q=[int(v) for v in RL.S.meta[(i-512)*12:(i-512)*12+12]]
    q=q[:4]+BU+[0]*4 if not any(q[4:]) else q[:8]+BU
    if x!=57 or 1:nm[(nid-512)*12:(nid-512)*12+12]=q;na[nid-512]=0 if not any(q[8:]) else na[i-512]
    setv(S,x,39,i=nid,c=1)
if len(sys.argv)>1:nm.tofile(R+RL.S.paths[0]);na.tofile(R+RL.S.paths[1])
# Mountain Road: trees and boulders
m='MountainRoad';L4={4,71,262,586,50}
T=[[106,107],[2,1],[15,16]]
def wallrow(y,xs):
    xs=list(xs);i=0;last='tree'
    while i<len(xs):
        x=xs[i]
        if not(V(m,x,y)>>10&3) or V(m,x,y)&1023 not in(4,749,71,262,114,7,6):i+=1;continue
        def free2():
            return all(V(m,x+a,y+b)&1023==4 for a in(0,1) for b in(-1,0,1)) and V(m,x+2,y)&1023==4 and V(m,x-1,y)&1023 in(4,499,1,16,3)
        if last!='tree' and free2():
            for b in range(3):
                for a in(0,1):setv(m,x+a,y-1+b,i=T[b][a],c=(0 if b==0 else 1))
            if V(m,x+2,y)&1023==4:setv(m,x+2,y,i=3)
            last='tree';i+=2;continue
        if V(m,x,y)&1023 in(4,):setv(m,x,y,i=499,c=1)
        last='rock';i+=1
wallrow(46,range(20,75))
for x0 in(51,62,71):
    if all(V(m,x0+a,46)&1023==499 for a in(0,1)) and all(V(m,x0+a,45)&1023==4 for a in(0,1)):
        for a in(0,1):setv(m,x0+a,45,i=(484,485)[a],c=1);setv(m,x0+a,46,i=(497,498)[a],c=1)
for y in range(33,46):
    if (70,y) in RC[m]:continue
    if V(m,70,y)&1023==4 and V(m,70,y)>>10&3:setv(m,70,y,i=499,c=1)
for x in(15,16,17,18):
    if V(m,x,5)&1023==4:setv(m,x,5,i=499,c=1)
for x in range(25,28):
    for y in(3,4,5):setv(m,x,y,i=4 if y<5 else 499,c=1)
pickle.dump({k:dict(v) for k,v in CH.items()},open('/tmp/CH.pkl','wb'))
print({k:len(v) for k,v in CH.items()})
# validate: no new short cuts
for m in CH:
    M=load(m);w=M['w'];old=RC[m];D=list(M['d'])
    for (x,y),v in CH[m].items():D[y*w+x]=v
    save=M['d'];M['d']=tuple(D);new=reach(m);M['d']=save
    lost=old-new;fresh=new-old;print(m,'new',len(fresh),'lost',sorted(lost)[:12])
if len(sys.argv)>1:
    for m in CH:
        l=world.LAY[load(m)['j']['layout']];p=R+l['blockdata_filepath'];b=bytearray(open(p,'rb').read())
        for (x,y),v in CH[m].items():struct.pack_into('<H',b,(y*l['width']+x)*2,v)
        open(p,'wb').write(b)
