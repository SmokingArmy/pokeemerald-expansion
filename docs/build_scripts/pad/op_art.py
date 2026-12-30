import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/ship']
import numpy as np,os
from mapr import *
from PIL import Image
import game_lib as gl
OUT=R+'graphics/multiverse_opening/';os.makedirs(OUT,exist_ok=True)
def pic(im,n,cols,W,H):
    im=im.convert('RGB');assert im.size==(W,H),im.size
    q=im.quantize(cols,method=Image.Quantize.MEDIANCUT,kmeans=3,dither=0);_p=q.getpalette()+[0]*800;P=[tuple(_p[i*3:i*3+3]) for i in range(cols)];a=np.array(q).astype(int)+16
    tw,th=(64,32) if W>256 else (32,64);U={bytes(64):0};T=[np.zeros((8,8),np.uint8)];M=np.zeros((th,tw),np.uint16)
    for y in range(H//8):
        for x in range(W//8):
            t=a[y*8:y*8+8,x*8:x*8+8].astype(np.uint8);hit=None
            for f,v in((0,t),(1,t[:,::-1])):
                k=v.tobytes()
                if k in U:hit=U[k]|f<<10;break
            if hit is None:U[t.tobytes()]=hit=len(T);T.append(t)
            M[y,x]=hit
    M=np.concatenate([M[:,:32],M[:,32:]]) if tw==64 else M          # screenblocks one after the other
    np.array(T).tofile(OUT+n+'_tiles.bin');M.astype('<u2').tofile(OUT+n+'_map.bin');gl.G=OUT;gl.savepal(P,n,(cols+15)//16*16);print(n,len(T),len(T)*64);assert len(T)<768
    return im
def shade(im,m,add=(0,0,0)):return Image.fromarray((np.array(im.convert('RGB'))*np.array(m)+np.array(add)).clip(0,255).astype(np.uint8))
def night(im):
    a=np.array(im.convert('RGB')).astype(float);l=a@np.array([.3,.5,.2]);o=a*np.array([.42,.46,.78])+np.array([4,4,22]);r,g,b=a[...,0],a[...,1],a[...,2];win=(b>200)&(g>170)&(r<175);o[win]=np.array([255,216,120])*(l[win]/220)[:,None];return Image.fromarray(o.clip(0,255).astype(np.uint8))
ren=lambda l,x,y,w,h:Map(l).render().crop((x,y,x+w,y+h))
S=[pic(ren('LAYOUT_LITTLEROOT_TOWN',352,250,240,320),'home',128,240,320),pic(night(ren('LAYOUT_DRESCO_CITY',330,226,384,160)),'city',144,384,160),pic(ren('LAYOUT_NEBULANE_BASE',536,120,240,304),'base',144,240,304),pic(ren('LAYOUT_CORRUPTED_WORLD',300,560,384,160),'corrupted',128,384,160)]
# speed lines: a dark centre with streaks, one palette each
r=np.random.default_rng(5);z=np.zeros((256,256),int)
for _ in range(190):
    y=int(r.integers(0,256));d=abs((y%160)-80)/80;L=int(r.integers(30,150));x=int(r.integers(0,256));c=int(r.integers(1,4))+(3 if d>.45 else 0)
    if r.random()>.25+d:continue
    for q in range(L):z[y,(x+q)%256]=max(z[y,(x+q)%256],c if q<L*.7 else max(1,c-2))
    if d>.5 and r.random()<.6:z[(y+1)%256]=np.maximum(z[(y+1)%256],np.where(z[y]>0,np.maximum(z[y]-1,1),0))
U={bytes(64):0};T=[np.zeros((8,8),int)];M=np.zeros((32,32),np.uint16);z=z[:160] if 0 else z
z[160:]=z[:96]
for y in range(32):
    for x in range(32):
        t=z[y*8:y*8+8,x*8:x*8+8];k=t.astype(np.uint8).tobytes()
        if k not in U:U[k]=len(T);T.append(t)
        M[y,x]=U[k]
b=np.array(T).reshape(-1,64);(b[:,0::2]|b[:,1::2]<<4).astype(np.uint8).tofile(OUT+'lines_tiles.bin');M.astype('<u2').tofile(OUT+'lines_map.bin');print('lines',len(T))
def ramp(lo,hi):return [tuple(int(l+(h-l)*k) for l,h in zip(lo,hi)) for k in(0,.12,.28,.45,.62,.8,1)]
gl.G=OUT
for n,l,h in(('lines_fire',(40,8,16),(255,176,72)),('lines_water',(8,16,56),(136,224,255)),('lines_grass',(8,32,24),(176,240,120)),('lines_cosmic',(24,8,48),(216,136,255))):gl.savepal(ramp(l,h),n)
I=Image.new('RGB',(1300,700));I.paste(S[0].resize((480,640)),(0,0));I.paste(S[1].resize((768,320)),(490,0));I.paste(S[3].resize((768,320)),(490,330));I.save('/tmp/fr/op.png');S[2].save('/tmp/fr/op2.png')
