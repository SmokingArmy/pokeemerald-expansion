from story import *
exec(open('shoot2.py').read().split("NB=json")[0].replace("Film('bot.gba','u.sav')","Bot('bot.gba','u.sav')").replace('from film import *',''))
import json,numpy as np,pickle
o=[]
for g,h in((0,'LittlerootTown_BrendansHouse_1F'),(1,'LittlerootTown_MaysHouse_1F')):
  for ch in(1,4):
    b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.flag(0x51,1);b.flag(0x860,1 if ch==4 else 0);b.var(0x4083,ch);b.var(0x4092,7)
    b.warp(h,5,6,200);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.settle()
    m=[q for q in json.load(open(f'/home/claude/repo/data/maps/{h}/map.json'))['object_events'] if 'GFX_MOM' in q['graphics_id']][0]
    print(h,ch,m['x'],m['y'],m['script'],m['flag'],b.objs())
    for dx,dy,k in((0,1,'UP'),(-1,0,'RIGHT'),(1,0,'LEFT'),(0,-1,'DOWN')):
        if b.goto((m['x']+dx,m['y']+dy)):b.tap(k,2,14);b.tap('A',4,30);break
    n=0
    for i in range(12):
        b.step(110)
        if not b.lock:break
        o.append(np.array(b.img().convert('RGB')));n+=1;b.tap('A',4,16)
    print('frames',n,'free',not b.lock)
W=Image.new('RGB',(6*240,(len(o)+5)//6*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%6*240,i//6*160))
W.save('/tmp/fr/mom.png');pickle.dump(o,open('/tmp/fr/mom.pkl','wb'))
