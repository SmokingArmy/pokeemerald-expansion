import sys,pickle
from story import *
exec(open('shoot2.py').read().split("NB=json")[0].replace("Film('bot.gba','u.sav')","Bot('bot.gba','u.sav')").replace('from film import *',''))
import numpy as np;R=[]
for g in(0,1):
    b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.var(0x40F9,2);b.warp('DrescoCity_RedDoor_Lab',7,8,200);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.warp('DrescoCity_RedDoor_Lab',7,8,200);b.settle()
    for k in('DOWN','LEFT','UP'):b.tap(k,2,30);R.append(b.img().convert('RGB').crop((72,32,168,96)))
t=[pickle.load(open(f'th{k}.pkl','rb')) for k in(0,1)];m=[pickle.load(open(f'/tmp/fr/mug{g}.pkl','rb')) for g in(0,1)]
W=Image.new('RGB',(1448,968+330),(255,255,255))
for k in(0,1):
    W.paste(Image.fromarray(t[k][34+26].astype(np.uint8)).resize((720,480),0),(k*728,0))
    W.paste(Image.fromarray(m[k][8 if k else 8]).resize((720,480),0),(k*728,488))
for i,r in enumerate(R):W.paste(r.resize((236,157*1),0) if 0 else r.resize((480,320),0).crop((120,0,356,320)),(i*242,976))
W.save('/mnt/user-data/outputs/matched_look.png')
