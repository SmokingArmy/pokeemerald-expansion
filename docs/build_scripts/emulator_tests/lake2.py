exec(open('new.py').read())
import sys
MODE=sys.argv[1]
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]));b.flag(0x860,1)
def shot():o.append(np.array(b.img().convert('RGB')))
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')}
for i in range(8):b.flag(0x867+i,1)
cmd(0xBEE3);cmd(0xBEE1,1574,60 if MODE!='lose' else 2);b.var(0x4083,5)
for q in(0x26,0x27,0x29):b.flag(q,1)
b.var(0x40FA,1);b.var(0x40FB,1)
X=int(sys.argv[2]) if len(sys.argv)>2 else 29
b.warp('EvermereLakeside',X,14);b.settle();b.move('UP');b.move('UP');b.move('UP');print(b.pos,b.lock)
inb=0
for i in range(400):
    b.step(10)
    g=b.u32(SYM['gMain']+4)&~1
    if g!=SYM['CB2_Overworld']:inb=1;break
    if i%9==0:shot()
    if i%5==4:b.tap('A',4,2)
for i in range(300):
    if f(0) in ACT:break
    b.step(8)
    if i%8==7:b.tap('B',2,2)
b.step(30);shot()
if MODE=='run':b.tap('DOWN',3,10);b.tap('RIGHT',3,10);b.tap('A',3,30)
for i in range(700):
    b.step(10)
    g=b.u32(SYM['gMain']+4)&~1
    if g==SYM['CB2_Overworld'] and b.ow:break
    if i%3==2:b.tap('A',3,4)
print('back on map',b.map,b.pos,'state',b.var(0x40FC))
for i in range(260):
    b.step(8)
    if i%8==0:shot()
    if i%6==5:b.tap('A',4,2)
    if b.ow and not b.lock and i>10:
        b.step(30)
        if not b.lock:break
shot();print('end',b.map,b.pos,'state',b.var(0x40FC),'done',b.flag(0x28),'track',b.var(0x40FA),'temp5',b.var(0x4005))
c=6;W=Image.new('RGB',(c*320,((len(o)+c-1)//c)*214))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((320,214),0),(i%c*320,i//c*214))
W.save(f'/tmp/fr/lk_{MODE}{X}.png');print(len(o),b.objs())
n=b.h.retro_serialize_size();S_=C.create_string_buffer(n);b.h.retro_serialize(S_,C.c_size_t(n));open(f'lake_{MODE}.st','wb').write(S_.raw)
