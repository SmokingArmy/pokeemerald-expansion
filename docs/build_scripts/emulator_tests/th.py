from story import *
import numpy as np,sys
from PIL import Image
exec(open('shoot2.py').read().split("NB=json")[0].replace("Film('bot.gba','u.sav')","Bot('bot.gba','u.sav')").replace('from film import *',''))
g=int(sys.argv[1]);p=b.u32(SYM['gSaveBlock2Ptr'])
b.warp('GalaxyRoute',62,41,200);b.settle();p=b.u32(SYM['gSaveBlock2Ptr']);b.wr(p+8,bytes([g]))
for _ in range(6):
    if b.lock or not b.ow:break
    b.move('UP')
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]))
S=[]
for i in range(700):
    b.step(4)
    if not b.ow:S.append(b.img().copy())
    if i%25==24:b.tap('A',4,2)
A=[np.array(s.convert('RGB') if hasattr(s,'convert') else s).astype(int) for s in S]
o=[]
for a in A:
    if not o or np.abs(o[-1][60:112,:120]-a[60:112,:120]).mean()>3:o.append(a)
W=Image.new('RGB',(4*480,6*320));print(len(o))
import pickle
sel=o[-24:] if len(sys.argv)<3 else o[int(sys.argv[2]):int(sys.argv[2])+24]
for i,a in enumerate(sel):W.paste(Image.fromarray(a.astype(np.uint8)).resize((480,320),0),(i%4*480,i//4*320))
W.save('th%d.png'%g);pickle.dump(o,open('th%d.pkl'%g,'wb'))
