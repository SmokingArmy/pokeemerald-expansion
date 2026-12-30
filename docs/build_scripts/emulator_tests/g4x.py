import sys
exec(open('story1.py').read().split("for g in(0,1):")[0])
o=[];WHO=int(sys.argv[1]) if len(sys.argv)>1 else 858
b.flag(fl('FLAG_NEXUS_DEVICE'),1);b.flag(0x860,1);b.var(v('VAR_EVERMERE_RIFT_STATE'),1);cmd(0xBEE3);cmd(0xBEE1,1590,100);[b.flag(0x868+q,1) for q in range(7)]
x,y,k={858:(4,10,'LEFT'),859:(12,10,'RIGHT'),860:(8,7,'UP')}[WHO]
b.warp('DrescoCity_Gym',x,y,150);b.step(8,(k,));b.step(12);b.tap('A',4,40);last=None
E='/home/claude/repo/pokeemerald.elf'
S2=sorted((int(l.split()[0],16),l.split()[2]) for l in open('bot.sym') if len(l.split())==3 and l.split()[1] in 'tTrRdD');import bisect;A=[a for a,_ in S2]
nm=lambda v_:(lambda i:S2[i][1]+'+%x'%((v_&~1)-S2[i][0]))(bisect.bisect_right(A,v_&~1)-1)
seen=False;log=[];bt=False
for i in range(9000):
    if b.ow and not bt:b.tap('A',4,16);continue
    if not b.ow:
        bt=True
        if F(0) in ACT:b.wr(S['gActionSelectionCursor'],b'\0');b.step(4);b.tap('A',3,20)
        elif F(0) in MV:b.wr(S['gMoveSelectionCursor'],b'\1');b.step(4);b.tap('A',3,30)
        elif seen and b.u32(S['gMain']+4)&~1==S.get('CB2_InitCopyrightScreenAfterBootup',0)&~1:print('RESET');break
        else:b.step(3);b.tap('B',1,1) if i%4==0 else 0
    if b.ow and bt:
        if not seen:seen=True
        c=S['sGlobalScriptContext'];ctx=b.rd(c,0x74);stk=b.rd(0x03007f00-0x400,0x400)
        calls=[nm(q) for q in struct.unpack('<256I',stk) if 0x08000000<q<0x08400000 and q&1]
        log.append((ctx[1],nm(struct.unpack('<I',ctx[8:12])[0]),calls[-14:]));
        SP_=[(k,b.rd(S['gSprites']+k*0x44,0x44)) for k in range(65)];b.step(1)
    if not b.lock and seen and len(log)>300:print('fine');break
print(len(log))
for l in log[-4:]:print(l)

S3=sorted((int(l.split()[0],16),l.split()[2]) for l in open('bot.sym') if len(l.split())==3);A3=[a for a,_ in S3]
n3=lambda v_:S3[bisect.bisect_right(A3,v_&~1)-1][1]+'+%x'%((v_&~1)-S3[bisect.bisect_right(A3,v_&~1)-1][0])
for k,d in SP_:
    if d[0x3e]&1:an,im,_,cb=struct.unpack_from('<4I',d,8);print(k,'anims',n3(an),'num',d[0x2a],'cmd',d[0x2b],'cb',n3(cb),'img',n3(im) if im>>24==8 or im>>24==9 else hex(im))
