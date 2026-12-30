import sys
exec(open('story1.py').read().split("for g in(0,1):")[0])
b.flag(0x860,1);cmd(0xBEE3);cmd(0xBEE1,1590,100);[b.flag(0x868+q,1) for q in range(7)]
M,x,y=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
b.warp(M,x,y,150);cmd(0xBEE2,263,3,0);bt=False;rs=S['CB2_InitCopyrightScreenAfterBootup']&~1
for i in range(1500):
    if not b.ow:
        bt=True
        if b.u32(S['gMain']+4)&~1==rs:print(M,'RESET');break
        if F(0) in ACT:b.wr(S['gActionSelectionCursor'],b'\0');b.step(4);b.tap('A',3,20)
        elif F(0) in MV:b.wr(S['gMoveSelectionCursor'],b'\1');b.step(4);b.tap('A',3,30)
        else:b.step(3);b.tap('B',1,1) if i%4==0 else 0
    else:
        b.step(1)
        if bt and not b.lock:
            b.step(200);print(M,'fine' if b.ow else 'RESET late');break
