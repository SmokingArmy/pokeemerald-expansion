import sys
src=open('mug.py').read();i=src.index("b.var(W_,1);go('portal'")
j=src.index("S=o;n=len(S)")
sys.argv=['x','1'];pre=src[:src.index("b.var(W_,0)")];mid=src[src.index("def scene("):i]
exec(pre+"\n"+mid);import pickle
b.var(0x4083,3);b.flag(0x860,0);go('grove','EvermereStarterGrove',18,14,'UP');cap('groveend')
b.goto((17,13));b.tap('UP',2,12);b.tap('A',4,60);scene('choose',90)
b.settle();b.var(0x40F9,1);go('lab','DrescoCity_RedDoor_Lab',7,9,'UP')
b.settle();print(b.objs());n0=len(o)
b.warp('Route102_OldMansHouse',4,6,200);b.settle();print(b.objs(),b.pos)
ob=[q for q in b.objs()][-1];print(ob)
import json
m=json.load(open('/home/claude/repo/data/maps/Route102_OldMansHouse/map.json'))['object_events'][0]
b.goto((m['x'],m['y']+1));b.tap('UP',2,14);b.tap('A',4,30);scene('old',40)
b.var(0x4083,4);b.flag(0x860,1);b.flag(0x51,1);b.warp('LittlerootTown_BrendansHouse_1F',5,6,200);b.settle()
m=json.load(open('/home/claude/repo/data/maps/LittlerootTown_BrendansHouse_1F/map.json'))['object_events'][0];print(m['x'],m['y'],m['script'],b.objs())
for dx,dy,k in((0,1,'UP'),(-1,0,'RIGHT'),(1,0,'LEFT')):
    if b.goto((m['x']+dx,m['y']+dy)):b.tap(k,2,14);b.tap('A',4,30);break
scene('mom',30)
S=o;W=Image.new('RGB',(8*240,(len(S)+7)//8*160))
for i,s in enumerate(S):W.paste(s,(i%8*240,i//8*160))
W.save('/tmp/fr/npcs.png');pickle.dump([np.array(s) for s in S],open('/tmp/fr/npcs.pkl','wb')) if 'pickle' in globals() else __import__('pickle').dump([np.array(s) for s in S],open('/tmp/fr/npcs.pkl','wb'))
