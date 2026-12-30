from cave import *
from mapkit import fitpal
def fit(m,seeds=6):return fitpal([(BASE,m,1)],seeds=seeds)
gl=(step>0)&~dark;soft=(BASE[...,2].astype(int)-BASE[...,0]);tiles={}
wet=np.repeat(np.repeat(nd.binary_dilation(A_,np.ones((3,3))),16,0),16,1);mos=np.repeat(np.repeat(D_,16,0),16,1)
G8=np.repeat(np.repeat(gl.reshape(H*2,8,W*2,8).any((1,3)),8,0),8,1)
ex=np.zeros_like(OM);ex[21*16:22*16,11*16:14*16]=1;a8=np.repeat(np.repeat(A_,16,0),16,1)
P={5:fit(ex),0:fit(~G8&~mos&~ex),1:fit(G8&~mos),2:fitpal([(BASE,mos&wet&~a8,1),(BASE,a8,1.6)],seeds=12),3:None,4:fit(mos&~wet)}
cm=np.zeros_like(OM);oc=OBJ[OM].astype(int);P[3]=fitpal([(OBJ,OM&(OBJ[...,2].astype(int)>OBJ[...,0].astype(int)+30),3),(OBJ,OM,1)])
P[0][15]=CL('181828')
T=[np.zeros((8,8),np.uint8)];seen={T[0].tobytes():0};PM=[[0]*12];PA=[0];IDX={}
def tl(q,m,ps):
    if not m.any():return 0
    b=None
    for p in ps:
        e=((q.astype(float)[:,:,None]-P[p][None,None,1:])**2*W3).sum(3);s=(e.min(2)*m).sum()
        if b is None or s<b[0]:b=(s,p,np.where(m,e.argmin(2)+1,0).astype(np.uint8))
    s,p,z=b;ERR.append(s/64)
    for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
        if v.tobytes() in seen:return seen[v.tobytes()]|f|p<<12
    T.append(z);seen[z.tobytes()]=len(T)-1;return len(T)-1|p<<12
ERR=[];d=np.zeros((H,W),int);full=np.ones((8,8),bool)
for y in range(H):
    for x in range(W):
        lo=[];hi=[]
        for i in range(4):
            r=(slice(y*16+i//2*8,y*16+i//2*8+8),slice(x*16+i%2*8,x*16+i%2*8+8));lo.append(tl(BASE[r],full,(5,) if y==21 and 11<=x<=13 else (2,) if A_[y,x] else (0,1,2,4)));hi.append(tl(OBJ[r],OM[r],(3,)))
        up=not COL[y,x];e=lo+([0]*4+hi if up else hi+[0]*4);b=EN['MB_NORMAL']
        if R_[y,x]:b=EN['MB_CAVE']
        if A_[y,x]:b=EN['MB_POND_WATER']
        if y==21 and 11<=x<=13:b=EN['MB_SOUTH_ARROW_WARP']
        k=(tuple(e),b)
        if k not in IDX:IDX[k]=len(PM);PM.append(e);PA.append(b)
        el=1 if A_[y,x] else 3
        d[y,x]=IDX[k]|(0 if A_[y,x] else int(COL[y,x]))<<10|el<<12
print('tiles',len(T),'blocks',len(PM),'worst',max(ERR)**.5);assert len(T)<=512 and len(PM)<=512
def png(ts,path):
    n=len(ts);a=np.zeros(((n+15)//16*8,128),np.uint8)
    for i,t in enumerate(ts):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(path,bits=4)
def jasc(p,path):open(path,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in p))
if __name__=='__main__':
    q='data/tilesets/primary/glimmer_cave';os.makedirs(R+q+'/palettes',exist_ok=True);png(T,R+q+'/tiles.png');np.array(PM).astype('<u2').tofile(R+q+'/metatiles.bin');np.array(PA).astype('<u2').tofile(R+q+'/metatile_attributes.bin')
    for k in range(16):jasc(P.get(k,np.zeros((16,3))),R+q+f'/palettes/{k:02d}.pal')
    os.makedirs(R+'data/layouts/GlimmerCave',exist_ok=True);d.astype('<u2').tofile(R+'data/layouts/GlimmerCave/map.bin');np.full(4,int(d[0,0])).astype('<u2').tofile(R+'data/layouts/GlimmerCave/border.bin')
    out=np.zeros((H*16,W*16,3),np.uint8)
    for y in range(H):
        for x in range(W):
            e=PM[int(d[y,x])&1023]
            for l in range(3):
                for i in range(4):
                    v=e[l*4+i];t=T[v&1023];t=t[:,::-1] if v&1024 else t;t=t[::-1] if v&2048 else t;s=out[y*16+i//2*8:y*16+i//2*8+8,x*16+i%2*8:x*16+i%2*8+8];s[t>0]=P[v>>12][t[t>0]]
    Image.fromarray(out).resize((W*48,H*48),0).save('/tmp/fr/cave2.png')
