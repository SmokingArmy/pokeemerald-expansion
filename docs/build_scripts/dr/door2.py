import numpy as np
from PIL import Image
R='/home/claude/repo/data/tilesets/'
def T(p):
    d=R+p+'/';i=np.array(Image.open(d+'tiles.png'));i=i%16
    ps=[np.array([[int(v) for v in l.split()] for l in open(d+f'palettes/{k:02d}.pal').read().split('\n')[3:19]],np.uint8) for k in range(16)]
    return i,np.fromfile(d+'metatiles.bin','<u2'),ps
P=T('primary/general_frlg')
def meta(sec,i):
    S=T('secondary/'+sec) if sec else None;src=P if i<640 else S;per=12 if len(P[1])%12==0 and len(P[1])//12>=640 else 8
    m=src[1].reshape(-1,per)[i if i<640 else i-640];o=np.zeros((16,16,3),np.uint8)
    for n,w in enumerate(m):
        w=int(w);a=w&1023;s=P if a<640 else S;a2=a if a<640 else a-640;t=s[0]
        if a2//16*8>=t.shape[0]:continue
        q=t[a2//16*8:a2//16*8+8,a2%16*8:a2%16*8+8]
        if w&0x400:q=q[:,::-1]
        if w&0x800:q=q[::-1]
        k=w>>12;c=(P if k<7 else S)[2][k][q];x,y=n%4%2*8,n%4//2*8;mk=q!=0;o[y:y+8,x:x+8][mk]=c[mk]
    return o
C=[('general_frlg','',0x3D,2),('four_island_day_care','sevii_islands_45_frlg',0x2B9,None),('sevii_45','sevii_islands_45_frlg',0x29A,None),('pallet','pallet_town_frlg',0x2A3,None),('fuchsia','fuchsia_city_frlg',0x2BF,None),('viridian','viridian_city_frlg',None,None),('pewter','pewter_city_frlg',None,None)]
def frames(n):
    im=Image.open(f'/home/claude/repo/graphics/door_anims/{n}.png');return [np.array(im.convert('RGB'))[k*16:k*16+16,:16] for k in range(3)]
if __name__=='__main__':
    W=Image.new('RGB',(4*166,len(C)*166),(200,0,200))
    for r,(n,s,i,_) in enumerate(C):
        try:
            if i:W.paste(Image.fromarray(meta(s,i)).resize((160,160),0),(0,r*166))
        except Exception as e:print(n,repr(e))
        for k,f in enumerate(frames(n)):W.paste(Image.fromarray(f).resize((160,160),0),((k+1)*166,r*166))
    W.save('dz.png')
