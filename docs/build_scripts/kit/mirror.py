import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import mapr,numpy as np,json,importlib
from PIL import Image
R='/home/claude/repo/'
a=np.zeros((32,16),int)
def r(x0,y0,x1,y1,c):a[y0:y1+1,x0:x1+1]=c
r(3,1,12,1,13);r(2,2,13,28,13);r(3,2,12,27,2);r(4,3,11,3,7);r(3,4,3,27,7);r(12,4,12,27,3)
r(4,4,11,24,13);r(5,5,10,23,14);r(5,5,10,5,1);r(5,18,10,23,5)
for y in range(6,22):
    x=16-y+0
    for d,c in((0,15),(1,1),(5,1)):
        q=x+d-2
        if 5<=q<=10:a[y,q]=c
r(4,25,11,27,3);r(7,26,8,26,7);r(1,28,14,28,13);r(1,29,14,29,3);r(1,30,14,30,13);a[29,1]=a[29,14]=13;r(2,29,3,29,2)
for l in('LAYOUT_LITTLEROOT_TOWN_BRENDANS_HOUSE_2F','LAYOUT_LITTLEROOT_TOWN_MAYS_HOUSE_2F'):
    m=mapr.Map(l);S=m.S;meta=S.meta.reshape(-1,12).copy();P=m.P.meta.reshape(-1,12);A=R+S.dir+'metatile_attributes.bin';at=np.fromfile(A,'<u2');
    f=R+S.dir+'tiles.png';i=Image.open(f);t=np.array(i);W=t.shape[1]//8
    used=set(int(v)&1023 for v in S.meta.ravel())|set(int(v)&1023 for v in m.P.meta.ravel());free=[q for q in range(512,512+t.size//64) if q not in used and not t[(q-512)//W*8:(q-512)//W*8+8,(q-512)%W*8:(q-512)%W*8+8].any()][:8];assert len(free)==8
    for k in range(8):y,x=(free[k]-512)//W*8,(free[k]-512)%W*8;t[y:y+8,x:x+8]=a[k//2*8:k//2*8+8,k%2*8:k%2*8+8]
    o=Image.fromarray(t.astype(np.uint8),'P');o.putpalette(i.getpalette());o.save(f,bits=4)
    print('bases',meta[675-512],meta[641-512],meta[791-512],at[675-512],at[791-512],at[641-512])
    g0=np.fromfile(R+next(q for q in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if q.get('id')==l)['blockdata_filepath'],'<u2');em=[q for q in range(400,512) if not meta[q].any()][:2];print(em)
    for j,(slot,base,atr) in enumerate(((em[0],675-512,675-512),(em[1],791-512,791-512))):
        n=meta[base].copy();n[8:12]=[free[j*4+q]|12<<12 for q in range(4)];n[4:8]=0 if j else n[4:8];meta[slot]=n;at[slot]=at[atr]
    meta.astype('<u2').tofile(R+S.paths[0]);at.astype('<u2').tofile(A)
    L=json.load(open(R+'data/layouts/layouts.json'));B=R+next(q for q in L['layouts'] if q.get('id')==l)['blockdata_filepath'];g=np.fromfile(B,'<u2');g[37]=512+em[0]|1<<10;g[47]=512+em[1]|1<<10;g.tofile(B)
    print(S.paths)
