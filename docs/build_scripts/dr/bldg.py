import numpy as np
from PIL import Image
from door2 import meta,frames
SRC='/mnt/user-data/uploads/Users/Al3ct/OneDrive/Desktop/Forge-AI-Research/Forge_MapKit/recovered/Dresco_City_v22_from_Downloads/Story_X_Door_Source.png'
def build():
    b=np.array(Image.open(SRC).convert('RGBA')).copy();o=b.copy()
    dark=o[48,16].copy();light=o[48,17].copy();sill=o[53,22].copy();beamL=o[35,20].copy();beamD=o[36,20].copy();wall=o[38,20].copy()
    b[35:41,10:15]=o[35:41,11:16];b[35:41,32:37]=o[35:41,31:36]
    # header beam and transom window stay, bay widened by moving the pillars out
    b[35,15:32]=beamL;b[36,15:32]=beamD
    for y in range(37,41):
        b[y,17:30]=wall
        b[y,21:26]=o[y,21:26]
    b[40,17:30]=beamD
    for y in range(37,56):
        b[y,15]=dark;b[y,16]=light;b[y,30]=dark;b[y,31]=light
    b[55,15:17]=dark;b[55,30:32]=dark
    b[55,17:30]=0
    # door: asset art, no resampling (one panel column dropped), asset's blue outline -> the building's own dark stone
    c=meta('sevii_islands_45_frlg',0x2B9).astype(int);cols=[1,2,3,4,5,6,7,8,9,10,11,13,14]
    lum=lambda v:float(np.dot(v,[.3,.59,.11]));deep=[(120,16,32),(176,32,40),(208,64,56)]
    blue=sorted({tuple(v) for v in c.reshape(-1,3) if v[2]-v[0]>75},key=lum)
    def rec(im,ramp):
        im=im.copy()
        for k,v in enumerate(ramp):im[(im==v).all(2)]=deep[min(2,round(k*2/max(1,len(ramp)-1)))]
        nav=(abs(im-np.array([66,74,107])).sum(2)<30);im[nav]=dark[:3];return im
    c=rec(c,blue);b[41:54,17:30,:3]=c[0:13][:,cols];b[41:54,17:30,3]=255
    b[54,17:30]=sill
    fr=[]
    for f in frames('four_island_day_care'):
        f=f.astype(int);red=sorted({tuple(v) for v in f.reshape(-1,3) if v[0]-v[2]>60},key=lum) or None
        REDS=[(172,32,41),(205,82,74),(222,106,98)]
        for k,v in enumerate(REDS):f[(f==v).all(2)]=deep[k]
        inside=np.array([40,32,40]);f[(f[...,2]-f[...,0]>14)&(f[...,0]<120)&(abs(f-np.array([66,74,107])).sum(2)>=30)]=[88,80,80];f[abs(f-np.array([66,74,107])).sum(2)<30]=inside
        cell=b[41:57,16:32,:3].astype(int).copy();cell[0:13,1:14]=f[0:13,1:14];cell[13,1:14]=sill[:3];cell[14:16][b[55:57,16:32,3]==0]=-1;fr.append(cell)
    return b,fr,o
if __name__=='__main__':
    b,fr,o=build();k=9
    W=Image.new('RGB',(1500,620),(172,172,164))
    for i,(im) in enumerate((o,b)):
        q=Image.fromarray(im).resize((48*k,57*k),0);W.paste(q,(20+i*460,20),q)
    p=Image.open('/home/claude/repo/graphics/object_events/pics/people/scientist_1.png').convert('RGBA');z=np.array(p.crop((0,0,32,32)));bg=z[0,0,:3];z[(z[...,:3]==bg).all(2)]=0
    q=Image.fromarray(z).resize((32*k,32*k),0);W.paste(q,(20+460+8*k,20+30*k+16*k-9*k*0),q) if 0 else None
    for i,f in enumerate(fr):W.paste(Image.fromarray(f.astype(np.uint8)).resize((144,144),0),(960+i*160,60))
    W.save('zz.png')
