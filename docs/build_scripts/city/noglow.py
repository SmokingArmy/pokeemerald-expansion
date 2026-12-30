"""Awnings, blue flowers and fans leave the window palette, so they do not light up at night"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import numpy as np,mapr,json
from PIL import Image
R='/home/claude/repo/';P=mapr.TS('gTileset_DrescoCity');S=mapr.TS('gTileset_DrescoCityBlocks');TI=[6,372,853,960,266,298,268,300,294]
p2,p3=np.array(P.pals[2]),np.array(P.pals[3]);mp=[0]+[1+int(((p3[1:]-c)**2).sum(1).argmin()) for c in p2[1:]]
metas=[(P,P.meta.copy()),(S,S.meta.copy())]
others=[l['id'] for l in mapr.LAY.values() if l.get('primary_tileset')=='gTileset_DrescoCity' and l.get('secondary_tileset')!='gTileset_DrescoCityBlocks'];print('shared with',others)
for t in TI:
    pals={int(v)>>12 for _,m in metas for v in m if int(v)&1023==t};print(t,pals)
    if pals!={2}:print('skip',t);continue
    T=P if t<512 else S;T.tiles[t%512]=np.array(mp)[T.tiles[t%512]]
    for _,m in metas:q=(m&1023)==t;m[q]=(m[q]&0xfff)|(3<<12)
for T,m in metas:
    m.astype('<u2').tofile(R+T.paths[0]);f=R+T.dir+'tiles.png';i=Image.open(f);W=i.width//8;n=len(T.tiles);a=T.tiles.reshape(n//W,W,8,8).swapaxes(1,2).reshape(-1,W*8).astype(np.uint8);assert a.shape==(i.height,i.width) and i.mode=='P',(a.shape,i.size,i.mode)
    o=Image.fromarray(a,'P');o.putpalette(i.getpalette());o.save(f,bits=4)
