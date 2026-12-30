import sys;sys.path.insert(0,'/home/claude/w')
import mapr,numpy as np
from PIL import Image
m=mapr.Map('LAYOUT_DRESCO_CITY');curb=249
S={(37,6):9,(38,6):236,(39,6):9,(37,7):9,(38,7):9,(39,7):9,(61,18):9,(62,18):236,(63,18):9,(61,19):9,(62,19):9,(63,19):9,(48,45):254,(34,20):curb,(34,21):7,(42,31):curb,(43,53):curb}
if m.d[53,44]&1023==7:S[44,53]=curb
for (x,y),i in S.items():
    k=int(m.d[y,x])&~1023
    if i in(9,236):k=1<<10|3<<12
    m.d[y,x]=k|i
m.d.tofile(mapr.R+m.l['blockdata_filepath'])
o=np.zeros((m.h*16,m.w*16,3),np.uint8)
for y in range(m.h):
    for x in range(m.w):o[y*16:y*16+16,x*16:x*16+16]=m.metat(m.d[y,x]&1023)
im=Image.fromarray(o);W=Image.new('RGB',(1500,900))
for k,b in enumerate(((500,300,660,390),(640,480,800,570),(640,690,800,780),(640,830,800,920),(560,64,720,154),(864,256,1024,346))):W.paste(im.crop(b).resize((490,275),0),(k%3*500,k//3*300))
W.save('/tmp/fr/z.png')
# the roof corner with plain pavement beside it, in the slot of the removed car
use=[l for l in mapr.LAY.values() if l['primary_tileset']==m.l['primary_tileset']]
N=237;assert not any((np.fromfile(mapr.R+l['blockdata_filepath'],'<u2')&1023==N).any() for l in use),[l['id'] for l in use]
A,B=(m.P.meta[k*12:k*12+12].copy() for k in(283,265));A[1::2]=B[1::2]
m.P.meta[N*12:N*12+12]=A;m.P.attr[N]=m.P.attr[283];m.P.meta.tofile(mapr.R+m.P.paths[0]);m.P.attr.tofile(mapr.R+m.P.paths[1])
m.d[45,48]=(int(m.d[45,48])&0xFC00)|N;m.d.tofile(mapr.R+m.l['blockdata_filepath'])
m=mapr.Map('LAYOUT_DRESCO_CITY');o=np.zeros((160,160,3),np.uint8)
for y in range(10):
    for x in range(10):o[y*16:y*16+16,x*16:x*16+16]=m.metat(m.d[41+y,43+x]&1023)
Image.fromarray(o).resize((640,640),0).save('/tmp/fr/c.png')
