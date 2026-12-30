import subprocess
subprocess.run(['git','-C','/home/claude/repo','checkout','-q','graphics/battle_interface','graphics/balls'])
from PIL import Image
import numpy as np,os
R='/home/claude/repo/';B=R+'graphics/battle_interface/';N=R+'graphics/nexus_dialogue/'
def ld(f):
    i=Image.open(f);p=np.array(i.getpalette()[:48]).reshape(16,3);return np.array(i)%16,p
def sv(a,pal,f):
    i=Image.fromarray(np.asarray(a,np.uint8),'P');q=np.zeros((256,3),np.uint8);q[:16]=pal;i.putpalette(q.ravel().tolist());i.save(f,bits=4)
def jp(f):return np.array([list(map(int,l.split())) for l in open(f).read().split('\n')[3:19]])
def wj(p,f):open(f,'w').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in p))
fr,NP=ld(N+'frame_240x64.png');gl,_=ld(N+'glass_240x64.png');em,_=ld(N+'pokeball_24x24.png')
# --- text box, palette 0 (index 1 text, 6 shadow, 15 panel stay as they are) ---
P0=jp(B+'textbox_0.pal');P0[3]=(206,0,206);P0[4]=(255,58,239);P0[9]=(8,82,123);P0[12]=(0,247,255);P0[13]=(165,255,255);P0[14]=(0,189,214);P0[8]=(8,57,90);P0[11]=(41,107,156);wj(P0,B+'textbox_0.pal')
use=[3,4,6,8,9,10,11,12,13,14,15]
near=lambda c,ids:min(ids,key=lambda k:((P0[k]-np.array(c))**2).sum())
fm=[0]+[near(NP[i],[8,9,11,12,13,14,10]) for i in range(1,16)]
gm={0:0,1:15,2:8,3:9,14:9,15:11}
ez=[0]+[near(NP[i],use+[1]) for i in range(1,16)]
rows=list(range(12,36))+list(range(39,63))
F=np.array(fm)[fr[rows]];Gz=np.vectorize(lambda v:gm.get(int(v),15))(gl[rows])
outer=np.zeros((48,240),bool)          # everything inside the ring
for y in range(48):
    xs=np.where(F[y]>0)[0]
    if len(xs):outer[y,xs.min():xs.max()+1]=1
def box(w,art):
    h=w//2;ix=list(range(h))+list(range(240-h,240));f=F[:,ix];o=outer[:,ix];r=np.zeros((48,w),int);r[o]=15
    if art=='full':g=Gz[:,ix];r=np.where(o&(g>0),g,r)
    if art=='grid':          # grid only, no globe
        for y in range(48):
            for x in range(w):
                if o[y,x] and ((x-16)%12==8 or (y-6)%10==4):r[y,x]=8
    r=np.where(f>0,f,r);return r
msg=box(240,'full');e=np.array(ez)[em];msg[0:24,211:235]=np.where(em>0,e,msg[0:24,211:235])
act=np.hstack([box(120,'grid'),box(120,None)]);mov=np.hstack([box(160,None),box(80,None)])
# cursor: a clean cyan arrow, 8x16
cur=np.full((16,8),15)
for k,(a,b) in enumerate([(1,3),(1,4),(1,5),(1,6),(1,7),(1,6),(1,5),(1,4),(1,3)]):cur[4+k,a:b]=12
for k,(a,b) in enumerate([(2,3),(2,4),(2,5),(2,6),(2,5),(2,4),(2,3)]):cur[5+k,a:b-0]=13
cur[3:13]=np.where((cur[3:13]==15)&(np.roll(cur,1,0)[3:13]!=15),9,cur[3:13])
free=[0x00]+list(range(3,0x12))+list(range(0x1b,0x22))+list(range(0x2b,0x30))+list(range(0x3e,0x90))
T=np.zeros((256,8,8),int);T[1]=cur[:8];T[2]=cur[8:];have={T[0].tobytes():0};fi=iter(free[1:]);panel=np.full((8,8),15);n=0
WIN=[[(2,1,26,4)],[(1,1,14,4),(17,1,12,4)],[(2,1,16,4),(11,1,8,4),(21,1,8,4)]]
mp=np.fromfile(R+'graphics/battle_interface/textbox_map.bin','<u2') if not os.path.exists('map0.bin') else np.fromfile('map0.bin','<u2')
mp.tofile('map0.bin');mp=mp.reshape(64,32).copy()
def put(t):
    global n
    for h in(0,1):
        for v in(0,1):
            k=t[::-1] if v else t;k=k[:,::-1] if h else k;k=np.ascontiguousarray(k)
            if k.tobytes() in have:return have[k.tobytes()]|h<<10|v<<11
    i=next(fi);T[i]=t;have[np.ascontiguousarray(t).tobytes()]=i;n+=1;return i
for img,top,ws in((msg,14,WIN[0]),(act,34,WIN[1]),(mov,54,WIN[2])):
    for y in range(6):
        for x in range(30):
            cov=any(a<=x<a+w and b<=y<b+h for a,b,w,h in ws)
            mp[top+y,x]=put(panel if cov else img[y*8:y*8+8,x*8:x*8+8])
        mp[top+y,30:32]=0
mp.astype('<u2').tofile(R+'graphics/battle_interface/textbox_map.bin');print('tiles',n,'of',len(free))
sv(T.reshape(16,16,8,8).swapaxes(1,2).reshape(128,128),P0,B+'textbox.png')
sv(msg[8:40,16:224],P0,B+'nexus_msg_art.png');sv(act[8:40,8:120],P0,B+'nexus_prompt_art.png')
# --- digital Poke Balls: ok / empty / status / fainted, 16x16 each ---
BP=np.array([(0,0,0),(8,16,32),(8,41,74),(0,132,173),(0,231,255),(165,255,255),(255,255,255),(24,82,123),(41,107,156),(255,181,49),(255,231,140),(132,82,16),(255,74,99),(107,24,57),(57,82,115),(0,189,214)])
S=["...ooooo...","..o#####o..",".o#hhhhh#o.","o#hhhhhhh#o","o#hh###hh#o","o####w####o","o#dd###dd#o","o#ddddddd#o",".o#ddddd#o.","..o#####o..","...ooooo..."]
def ball(c):
    a=np.zeros((16,16),int)
    for y,r in enumerate(S):
        for x,ch in enumerate(r):
            if ch!='.':a[y+2,x+2]=c[ch]
    return a
ok=ball({'o':1,'#':4,'h':3,'w':6,'d':2});ok[5,6]=5;ok[5,7]=5;ok[6,5]=5
st=ball({'o':1,'#':9,'h':11,'w':10,'d':2});st[5,6]=10;st[5,7]=10;st[6,5]=10
em_=ball({'o':1,'#':7,'h':0,'w':7,'d':0})
for y,x in((6,6),(6,7),(6,8),(7,3+1),(7,5),(7,6),(7,7),(7,8),(7,9),(7,10),(8,6),(8,7),(8,8)):em_[y,x]=0
em_[7,7]=8
ft=ball({'o':1,'#':14,'h':1,'w':14,'d':1})
for k in range(-2,3):ft[7+k,7+k]=12;ft[7+k,7-k]=12
sv(np.vstack([ok,em_,st,ft]),BP,B+'nexus_status_balls.png')
# --- the data line they sit on ---
L=np.zeros((8,128),int)
L[4,6:]=4;L[3,6:]=1;L[5,6:]=3;L[6,6:]=1;L[4,6:10]=5
for x in range(16,96,16):L[2:4,x]=15;L[2,x+1]=1;L[1,x]=1
L[4,2:6]=[1,5,6,5];L[3,3:6]=[1,5,1];L[5,3:6]=[1,5,1];L[2,4]=1;L[6,4]=1
for x in range(96,128):          # breaks up into data blocks and fades
    k=(x-96)/32
    if (x//3)%2 and k>.25:L[:,x]=0
    elif k>.5:L[:,x]=np.where(L[:,x]>0,[0,0,0,1,3,7,1,0],0)
    if k>.8:L[:,x]=np.where((x//2)%2,0,[0,0,0,0,7,0,0,0])
sv(L,BP,B+'nexus_status_bar.png')
# --- health boxes: same art, device colours ---
a,p=ld(B+'ball_status_bar.png');q=p.copy()
q[1]=(231,247,255);q[2]=(8,33,57);q[3]=(0,14,28);q[4]=(16,74,115);q[5]=(66,181,222);q[6]=(8,57,90);q[7]=(0,214,239);q[8]=(24,107,156);q[9]=(255,206,66)
sv(a,q,B+'ball_status_bar.png')
a,p=ld(B+'ball_display.png');q=p.copy()
q[1]=(8,16,32);q[2]=(198,239,255);q[3]=(66,181,222);q[4]=(24,82,123);q[5]=(8,49,82);q[6]=(8,57,90);q[7]=(198,255,255);q[8]=(0,231,255);q[9]=(0,132,173)
sv(a,q,B+'ball_display.png')
# --- thrown Poke Ball ---
f=R+'graphics/balls/poke.png';a,p=ld(f);q=p.copy();q[1]=(0,41,107);q[2]=(0,90,165);q[3]=(0,173,231);q[4]=(148,247,255);q[5]=(231,247,255);q[6]=(107,140,181);q[7]=(24,41,74);q[8]=(8,16,32);sv(a,q,f)
q=jp(B+'ability_pop_up.pal');q[1]=(66,181,222);q[2]=(8,57,90);q[3]=(8,41,74);q[4]=(0,214,239);q[5]=(8,57,90);q[6]=(24,107,156);q[7]=(8,24,41);q[10]=(66,181,222);q[11]=(198,247,255);q[13]=(8,41,74);q[14]=(0,189,214);q[9]=(231,247,255);q[8]=(0,0,0);wj(q,B+'ability_pop_up.pal')
for n_ in('move_info_window_l','move_info_window_r'):
    a,p=ld(B+n_+'.png');a=a.copy();a[a==5]=9;a[a==11]=9;a[a==10]=9;sv(a,q,B+n_+'.png')
V=np.vstack([P0[msg],P0[act],P0[mov]]).astype(np.uint8);Image.fromarray(V).resize((960,576),0).save('/tmp/fr/a.png')
bb=np.hstack([ok,em_,st,ft]);Z=np.full((26,128,3),(49,74,123),np.uint8);m=np.zeros((26,128),int);m[:16,:64]=bb;m[17:25]=L;Z=np.where(m[...,None]>0,BP[m],Z).astype(np.uint8);Image.fromarray(Z).resize((1024,208),0).save('/tmp/fr/b.png')
