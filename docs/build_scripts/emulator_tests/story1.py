# chapter 1 end to end after the lake rift, both heroes
exec(open('new.py').read())
import json
import re
H=open('/home/claude/repo/include/constants/vars.h').read();FH=open('/home/claude/repo/include/constants/flags.h').read()
v=lambda n:int(re.search(r'define '+n+r'\s+(0x\w+)',H)[1],16);fl=lambda n:0x867 if 'BADGE01' in n else int(re.search(r'define '+n+r'\s+(0x\w+)',FH)[1],16)
o=[]
S={l.split()[2]:int(l.split()[0],16) for l in open('bot.sym') if len(l.split())==3}
def fin():                                   # win whatever battle is running
    for i in range(500):
        if b.ow:break
        a=S['gBattleMons']+140;m=b.u32(a+40)>>16
        try:b.wr(a+40+2,struct.pack('<H',1)) if 0 else None
        except:pass
        b.tap('A',3,20)
    b.settle()
def talk(k):b.step(8,(k,));b.step(12);b.tap('A',4,40)
F=lambda k:b.u32(S['gBattlerControllerFuncs']+4*k)&~1
G=lambda n:{int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' '+n)}
ACT=G('HandleInputChooseAction');MV=G('HandleInputChooseMove')
def mash(n=60):
    for i in range(n*8):
        if b.ow and not b.lock:return
        if b.ow:b.tap('A',4,16)
        elif F(0) in ACT:b.wr(S['gBattleMons']+0x50-0x50+12,struct.pack('<H',53));b.wr(S['gActionSelectionCursor'],b'\0');b.step(4);b.tap('A',3,20)
        elif F(0) in MV:b.wr(S['gMoveSelectionCursor'],b'\0');b.step(4);b.tap('A',3,30)
        else:b.step(16);b.tap('B',2,2)
    print('  stuck?',b.ow,b.lock)
for g in(0,1):
    b.wr(b.u32(S['gSaveBlock2Ptr'])+8,bytes([g]))
    for n in('FLAG_BADGE01_GET','FLAG_MISSION_ANCHOR_DONE','FLAG_RIFT_GATE_READY','FLAG_RIFT_GUARD_CLEARED','FLAG_RIFT_NEXSPARK_FRIEND','FLAG_MISSION_SEAL_RIFT_DONE','FLAG_NEXSPARK_RESCUED','FLAG_CHAPTER1_COMPLETE'):b.flag(fl(n),0)
    for t in(858,859,860):b.flag(0x500+t,0)
    b.flag(fl('FLAG_NEXUS_DEVICE'),1);b.flag(0x860,1);b.var(v('VAR_EVERMERE_RIFT_STATE'),1);b.var(v('VAR_NEBULANE_HQ_STATE'),1);cmd(0xBEE3);cmd(0xBEE1,1590,100);[b.flag(0x868+q,1) for q in range(7)]
    # walk in through the city door
    b.warp('DrescoCity',14,37,150);b.step(40,('UP',));b.step(10);b.tap('A',4,120);b.step(120);print(g,'door ->',b.map,b.pos)
    for t,x,y,k in((858,4,10,'LEFT'),(859,12,10,'RIGHT'),(860,8,7,'UP')):
        b.settle();b.warp('DrescoCity_Gym',x,y,150);talk(k);b.step(60);cap();mash(200);print(' trainer',t,'beaten',b.flag(0x500+t),'badge',b.flag(fl('FLAG_BADGE01_GET')))
    b.settle();b.warp('DrescoCity_Gym',8,5,150);talk('UP');mash();print(' anchor',b.flag(fl('FLAG_MISSION_ANCHOR_DONE')))
    m=__import__('json').load(open('/home/claude/repo/data/maps/NebulaneBase_HQ/map.json'));p=[q for q in m['object_events'] if q['script']=='NebulaneHQ_Professor'][0];b.warp('NebulaneBase_HQ',p['x'],p['y']+1,150);talk('UP');mash();print(' gate ready',b.flag(fl('FLAG_RIFT_GATE_READY')))
    b.warp('EvermereRiftPocket',10,14,150);talk('UP');b.step(60);cap();mash(150);print(' guard',b.flag(fl('FLAG_RIFT_GUARD_CLEARED')))
    b.settle();b.warp('EvermereRiftPocket',11,6,150);talk('UP');mash();print(' friend',b.flag(fl('FLAG_RIFT_NEXSPARK_FRIEND')))
    b.warp('EvermereRiftPocket',10,4,150);talk('UP');cap();mash(60);b.step(200);cap();mash();print(' sealed',b.map,b.pos,b.var(v('VAR_EVERMERE_RIFT_STATE')),'complete',b.flag(fl('FLAG_CHAPTER1_COMPLETE')))
    b.warp('NebulaneBase_HQ',p['x'],p['y']+1,150);talk('UP');mash(60);print(' nexspark',b.flag(fl('FLAG_NEXSPARK_RESCUED')))
    b.warp('DrescoCity_Gym',8,15,150);b.step(40,('DOWN',));b.step(150);print(' out ->',b.map,b.pos)
W=Image.new('RGB',(6*240,2*160+160))
for i,q in enumerate(o[:18]):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
W.save('/tmp/fr/st1.png')
