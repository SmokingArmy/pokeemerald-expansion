"""Bellin: the box around the blue house becomes a ridge with steps in its outline"""
import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
m=Map('LAYOUT_OLDALE_TOWN');d=m.d.copy();rim=int(d[13,7])&0xFC00;lawn=int(d[8,8])&0xF000
SET={(9,9):64,**{(x,9):65 for x in range(10,16)},(16,9):66,(7,10):64,(8,10):65,(9,10):407,(16,10):316,(17,10):65,(18,10):66,(7,16):80,(8,16):227,(8,17):80,(9,17):227,(9,18):80,(17,16):327,(18,16):82,(16,17):327,(17,17):82,(16,18):82}
for (x,y),v in SET.items():d[y,x]=v|rim
for x,y in((7,9),(8,9),(17,9),(18,9),(7,17),(7,18),(8,18),(18,17),(18,18),(17,18)):d[y,x]=lawn
print([ (v,bool(m.metat(v).std())) for v in(407,316,227,327)])
if 'install' in sys.argv:d.astype('<u2').tofile(R+m.l['blockdata_filepath'])
m.render(d&1023).crop((60,100,360,330)).resize((900,690),0).save('/tmp/fr/z.png')
if 'install' in sys.argv:                                 # the two inner corners, copied from Evermere's tiles
    E=Map('LAYOUT_LITTLEROOT_TOWN');P=R+m.P.dir;im=Image.open(P+'tiles.png');a=np.array(im);em=np.asarray(E.P.meta).reshape(-1,12);mt=np.fromfile(R+m.P.paths[0],'<u2').reshape(-1,12);at=np.fromfile(R+m.P.paths[1],'<u2');inv=a.max()>15 or im.mode!='P'
    used={int(v)&1023 for v in np.r_[mt.ravel(),np.asarray(m.S.meta).ravel()]};free=[i for i in range(300,512) if i not in used and not m.P.tiles[i].any()]
    for k in(227,327):
        r=[]
        for e in em[k]:
            e=int(e);i=e&1023;t=E.P.tiles[i]
            if not(m.P.tiles[i]==t).all():
                i=free.pop();y,x=i//16*8,i%16*8;a[y:y+8,x:x+8]=t if not inv else (15-t)*17
            r.append(i|e&0xFC00)
        mt[k]=r;at[k]=E.P.attr[k]
    o=Image.fromarray(a,im.mode)
    if im.mode=='P':o.putpalette(im.getpalette())
    o.save(P+'tiles.png',bits=4) if im.mode=='P' else o.save(P+'tiles.png');mt.tofile(R+m.P.paths[0]);at.tofile(R+m.P.paths[1])
    Map('LAYOUT_OLDALE_TOWN').render().crop((60,100,360,330)).resize((900,690),0).save('/tmp/fr/z.png')
