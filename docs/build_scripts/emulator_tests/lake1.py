exec(open('new.py').read())
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]))
b.flag(0x860,1)
def shot():o.append(np.array(b.img().convert('RGB')))
cmd(0xBEE3);cmd(0xBEE1,1574,12);b.var(0x4083,5)
b.warp('LittlerootTown',29,36);b.step(60)
for _ in range(4):b.move('DOWN')
b.step(60);shot();b.talk();print('closed before mission:',b.map,b.pos)
b.flag(0x26,1);b.flag(0x27,1);b.flag(0x29,1);b.var(0x40FA,1);b.var(0x40FB,1)
for i in range(24):
    if not b.move('DOWN'):print('stuck',b.pos);break
    if i in(6,14,17,19,23):shot()
print('walked:',b.map,b.pos)
b.goto((29,14));print(b.pos);shot()
b.move('UP');b.move('UP');b.move('UP');print('stairs',b.pos,b.lock)
for i in range(120):
    b.step(10)
    if i%6==0:shot()
    f=b.u32(SYM['gMain']+4)&~1
    if f!=SYM['CB2_Overworld']:break
    if i%5==4:b.tap('A',4,2)
print('battle?',hex(f),f==SYM.get('CB2_InitBattle'))
b.step(500);shot()
b.h.retro_serialize_size.restype=C.c_size_t;n=b.h.retro_serialize_size();S_=C.create_string_buffer(n);b.h.retro_serialize(S_,C.c_size_t(n));open('lake.st','wb').write(S_.raw)
c=6;W=Image.new('RGB',(c*320,((len(o)+c-1)//c)*214))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((320,214),0),(i%c*320,i//c*214))
W.save('/tmp/fr/lk1.png');print(len(o))
