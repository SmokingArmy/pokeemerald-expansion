# battle pictures of the star line, in the slot order the glow in multiverse_effects.c expects (9, 10, 11 = smoke)
import pickle,numpy as np,os,sys
from PIL import Image
os.chdir('/home/claude/repo');S=pickle.load(open('/home/claude/w/sf/star.pkl','rb'));PAL=S['PAL']
ORD=[0,1,2,3,4,10,11,15,9,5,6,7,8,13,12,14];INV=np.zeros(16,int)
for new,old in enumerate(ORD):INV[old]=new
BG=(120,176,120);N=[BG]+[PAL[o] for o in ORD[1:]]
SH=[BG,(16,8,16),(40,40,48),(72,64,80),(112,0,72),(144,96,112),(240,184,200),(248,248,248),(248,216,224),(168,0,96),(232,16,112),(248,64,112),(248,136,168),(80,216,240),(24,112,136),(176,240,248)]
def pal(p,P):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v)//8*8 for v in c) for c in P))
def png(p,ix):
    im=Image.fromarray(ix.astype(np.uint8),'P');im.putpalette([int(v)//8*8 for c in N for v in c]);im.save(p,bits=4)
def breathe(z,split):                    # second frame: everything above the split sinks one pixel
    o=np.zeros_like(z);o[split:]=z[split:];o[1:split+1]=np.where(z[:split]>0,z[:split],o[1:split+1]);return o
for n,f,b,sp in(('nexspark','nx','nb',None),('luminex','lx','lb',46),('omnexion','om','ob',44)):
    a=INV[S[f]];g=np.roll(a,1,0) if sp is None else breathe(a,sp)
    png(f'graphics/pokemon/{n}/anim_front.png',np.concatenate([a,g]));png(f'graphics/pokemon/{n}/back.png',INV[S[b]])
    pal(f'graphics/pokemon/{n}/normal.pal',N);pal(f'graphics/pokemon/{n}/shiny.pal',SH);print(n,np.argwhere(a>0).min(0),np.argwhere(a>0).max(0))
