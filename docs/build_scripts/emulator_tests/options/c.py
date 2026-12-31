exec(open('/home/claude/emu/qol/look.py').read())
j=json.load(open(R+'data/maps/DrescoCity_Gym/map.json'));L=[o for o in j['object_events'] if 'Leader' in o['script']][0]
GP=SYM['gParties'];lv=lambda b,t:[b.rd(GP+600*t+100*i+84,1)[0] for i in range(4)]
def cmd(*a):b.wr(SYM['gTestBox']+2,struct.pack('<%dH'%(len(a)-1),*a[1:]) if len(a)>1 else b'');b.wr(SYM['gTestBox'],struct.pack('<H',a[0]))
def opt(d,off):a=b.u32(SYM['gSaveBlock2Ptr'])+0x14;b.wr(a,struct.pack('<H',b.u16(a)&~0x7000|d<<12|off<<14))
for d in(1,0,2):
    b=load('qol/h1.st');b.step(30);opt(d,0);b.flag(0x500+860,0);b.flag(0x867,0)
    b.warp('DrescoCity_Gym',L['x'],L['y']+1,200);b.step(60);b.tap('UP',4,20);b.tap('A',4,30)
    for i in range(60):
        if not b.ow:break
        b.tap('A',4,20)
    b.step(500);print(('normal','easy','hard')[d],lv(b,1),'lead HP atk def spe spa spd',struct.unpack('<6H',b.rd(GP+600+88,12)))
I=[]
for d,off in((0,0),(0,1),(1,0)):
    b=load('qol/h1.st');b.step(30);opt(d,off);cmd(0xBEE3);b.step(6)
    for s,l in((448,30),(4,10),(7,10)):cmd(0xBEE1,s,l);b.step(8)
    e0=lv(b,0);cmd(0xBEE2,20,30,0);b.step(100)
    for i in range(300):
        if b.ow and i>30:break
        if i<200:b.wr(SYM['gBattleMons']+140+42,b'\1\0') if i==40 else None
        b.tap('A' if i%9 else 'B',3,17)
        if i in(60,66,72,78,84,90,96,102):I.append(b.img())
    print('difficulty',d,'exp share','off' if off else 'on',e0,'->',lv(b,0),i)
sheet(I)
