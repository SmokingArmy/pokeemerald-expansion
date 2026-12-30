from base import *
from PIL import ImageDraw
def cols(cs):
    o=set()
    for x,y in cs:o|=set(map(tuple,N[y*16:y*16+16,x*16:x*16+16].reshape(-1,3).tolist()))
    return o
FL=cols([(34,16),(28,7),(33,29),(34,28),(16,29),(12,41),(6,51),(24,20),(45,31),(20,14),(31,31)])|{(80,200,232)}
frac=np.array([[np.mean([tuple(v) in FL for v in N[y*16:y*16+16,x*16:x*16+16].reshape(-1,3).tolist()]) for x in range(W)] for y in range(H)])
walk={(x,y) for y in range(H) for x in range(W) if not OUT[y,x] and frac[y,x]>.93 and not TM[y*16:y*16+16,x*16:x*16+16].any() and (L1[y*16:y*16+16,x*16:x*16+16,3]==0).mean()+0>=0}
GRS=cell_g=N[17*16:18*16,4*16:5*16]
grass={(x,y) for y in range(H) for x in range(W) if (N[y*16:y*16+16,x*16:x*16+16]==GRS).all(2).mean()>.9}
walk|=grass
if __name__=='__main__':
    im=flat().resize((WW*2,HH*2),0);D=ImageDraw.Draw(im,'RGBA')
    for y in range(H):
        for x in range(W):
            if (x,y) in walk:D.rectangle((x*32+8,y*32+8,x*32+24,y*32+24),fill=(255,255,0,150))
        D.text((2,y*32+8),str(y),fill='white')
    for x in range(0,W):
        for yy in(2,430,860,1290):D.text((x*32+8,yy),str(x),fill='white')
    im.crop((0,0,1056,864)).save('/tmp/q0.png');im.crop((1056,0,2112,864)).save('/tmp/q1.png');im.crop((0,864,1056,1728)).save('/tmp/q2.png');im.crop((1056,864,2112,1728)).save('/tmp/q3.png')
