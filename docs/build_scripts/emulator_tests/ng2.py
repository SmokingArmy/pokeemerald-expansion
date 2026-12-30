exec(open('ng.py').read().split("b.warp('NeonCity',32")[0])
def fight(who):
    for n in range(900):
        if not b.ow and F(0) in ACT:break
        if b.ow:b.tap('A',4,16)
        else:b.step(4)
    b.step(10);cap();mash(200);cap();print(who,b.map,b.pos,n,'lock',b.lock)
cmd(0xBEE3);cmd(0xBEE1,1590,100);[b.flag(0x867+q,1) for q in(0,2,3,4,5,6,7)];b.step(20)
T=[int(re.search(n+r'\s+(\d+)',open('/home/claude/repo/include/constants/opponents.h').read())[1]) for n in('TRAINER_KIRK','TRAINER_SHAWN','TRAINER_BEN','TRAINER_VIVIAN')]
b.flag(0x500+T[0],1);b.flag(0x500+T[1],1)
b.warp('NeonCity_Gym',12,6,150);go('UP',1);fight('coral')
b.warp('NeonCity_Gym',8,6,150);go('UP',1);
for i in range(60):
    if not b.ow:break
    b.tap('A',4,16)
for i in range(60):b.step(6);cap() if i in(18,) else 0
fight('ziva');mash(60)
print('flags',[b.flag(0x500+t) for t in T],'badge',b.flag(0x868),b.flag(0x49));cap()
b.warp('NeonCity_Gym',6,19,150);go('LEFT',1);b.tap('A',4,120);cap()
n=len(o);W=Image.new('RGB',(4*245,((n+3)//4)*165))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((240,160)),((i%4)*245,(i//4)*165))
W.resize((W.width*2,W.height*2),0).save('/tmp/fr/ng2.png')
