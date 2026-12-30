import sys;sys.path.insert(0,'/home/claude/w')
from view import fr,lib
from PIL import Image,ImageDraw
import numpy as np
P='/home/claude/repo/graphics/object_events/pics/people/multiverse_test/multiverse_'
ks=list(lib);W=Image.new('RGB',(1300,540),(120,170,120));D=ImageDraw.Draw(W)
for g,y in (('male',0),('female',180)):
    im=Image.open(P+g+'_normal.png');print(g,im.size,im.mode);a=np.array(im);p=im.getpalette()[:48]
    print([tuple(p[i*3:i*3+3]) for i in range(16)],np.bincount(a.ravel(),minlength=16))
    r=np.array(im.convert('RGBA'));r[a==0]=0
    for s in range(9):
        f=Image.fromarray(r[:,s*32:s*32+32]).resize((128,128),0);W.paste(f,(s*142,y+20),f)
for s in range(9):
    f=fr(ks[291],s).resize((128,128),0);W.paste(f,(s*142,380),f)
W.save('d.png');print({k:hex(v) for k,v in lib[ks[291]]['pal'].items()})
a=np.concatenate([np.array(Image.open(f"{__import__('view').O}{ks[291]}_slot_{s:03d}.png")) for s in range(9)],1);print(np.bincount(a.ravel(),minlength=16))
for r in a[:,:32]: print(''.join('%x'%v if v else '.' for v in r))
