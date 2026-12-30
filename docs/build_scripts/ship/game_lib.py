import numpy as np
from PIL import Image
G='/home/claude/repo/graphics/ship_flight/'
def c5(p):return [tuple(int(v)//8*8 for v in c) for c in p]
def savepal(p,n,k=16):
    p=(c5(p)+[(0,0,0)]*k)[:k];open(G+n+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n%d\r\n'%k+''.join('%d %d %d\r\n'%tuple(c) for c in p))
def png(a,p,n):
    i=Image.fromarray(a.astype(np.uint8),'P');q=(c5(p)+[(0,0,0)]*16)[:16];i.putpalette([v for c in q for v in c]);i.save(G+n+'.png',bits=4)
def out(n,T,M):T.tofile(G+n+'_tiles.bin');M.astype('<u2').tofile(G+n+'_map.bin');print(n,T.nbytes,len(T))
def bg8(im,n,cols):
    """8-bit picture; colours sit at 16+ so palette row 0 stays free for text"""
    im=im.convert('RGB');W,H=im.size;q=im.quantize(cols,method=Image.Quantize.MEDIANCUT,kmeans=3,dither=0);P=[tuple(q.getpalette()[i*3:i*3+3]) for i in range(cols)];a=np.array(q).astype(int)+16;U={bytes(64):0};T=[np.zeros((8,8),np.uint8)];M=np.zeros((32,32),np.uint16)
    for y in range(H//8):
        for x in range(W//8):
            t=a[y*8:y*8+8,x*8:x*8+8].astype(np.uint8);k=t.tobytes()
            if k not in U:U[k]=len(T);T.append(t)
            M[y,x]=U[k]
    out(n,np.array(T),M);savepal(P,n,(cols+15)//16*16)
