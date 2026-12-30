import numpy as np
from PIL import Image
R='/home/claude/repo/'
G=R+'data/tilesets/primary/general/'
t=np.array(Image.open(G+'tiles.png'));mt=np.fromfile(G+'metatiles.bin','<u2').reshape(-1,12)
def pal(k):
    L=open(G+f'palettes/{k:02d}.pal').read().split('\n')[3:19];return np.array([[int(v) for v in l.split()] for l in L],np.uint8)
def meta(i):
    o=np.zeros((16,16,4),np.uint8)
    for n,w in enumerate(mt[i]):
        w=int(w);a=w&1023
        if a>=512:continue
        q=t[a//16*8:a//16*8+8,a%16*8:a%16*8+8].copy()
        if w&0x400:q=q[:,::-1]
        if w&0x800:q=q[::-1]
        x,y=n%4%2*8,n%4//2*8;m=q%16!=0;c=pal(w>>12)[q%16];o[y:y+8,x:x+8][m]=np.dstack([c,np.full((8,8),255,np.uint8)])[m]
    return o
closed=meta(0x21)
g=np.array(Image.open(R+'graphics/door_anims/general.png'))%16;p1=pal(1)
frames=[p1[g[k*32+16:k*32+32,:16]] if g.shape[0]==96 else p1[g[k*16:k*16+16,:16]] for k in range(3)]
if __name__=='__main__':
    print(g.shape,mt[0x21]);W=Image.new('RGB',(5*170,170),(200,0,200));W.paste(Image.fromarray(closed).resize((160,160),0).convert('RGB'),(0,0))
    for k,f in enumerate(frames):W.paste(Image.fromarray(f).resize((160,160),0),((k+1)*170,0))
    W.save('dz.png')
