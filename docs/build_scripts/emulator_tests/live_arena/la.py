exec(open('/home/claude/emu/qol/look.py').read())
import random
def cmd(*a):b.wr(SYM['gTestBox']+2,struct.pack('<%dH'%(len(a)-1),*a[1:]) if len(a)>1 else b'');b.wr(SYM['gTestBox'],struct.pack('<H',a[0]))
S=int(open('bot.sym').read().split(' sArena\n')[0].split('\n')[-1].split()[0],16)
def enter(mons=None,moves=None,slot=0):
    global b
    b=load('qol/h1.st');b.step(30)
    if mons:
        cmd(0xBEE3);b.step(6)
        for s,l in mons:cmd(0xBEE1,s,l);b.step(8)
    b.warp('NeonCity_Arena',6,11,200);b.step(40)
    if moves:MOV(moves)
    b.tap('UP',4,20);b.tap('A',4,30)
def ar():return b.u32(S)
def info():
    a=ar();h=b.rd(a,0x40);return dict(state=h[4],wave=h[6],tocome=h[7],alive=h[8],shield=h[12],combo=h[14])
