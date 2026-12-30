exec(open('new.py').read())
import re as _r
J=json.load(open('/home/claude/w/vr/cw.json'));A=tuple(J['A']);K=[tuple(k) for k in J['K']];G=[tuple(g) for g in J['G']]
RP=int(_r.search(r'VAR_REPEL_STEP_COUNT\s+(0x\w+)',open('/home/claude/repo/include/constants/vars.h').read())[1],16)
b.flag(0x20,0);cmd(0xBEE3);cmd(0xBEE1,1573,100);b.var(RP,240)
b.warp('CorruptedWorld',*A,200);b.settle();cap();print('at',b.map,b.pos)
n=0
def go(t,cap_at=()):
    global n
    for i in range(500):
        if b.pos==t:return True
        r=b.path(t)
        if not r:print('no path from',b.pos,'to',t);return False
        p=b.pos;b.move(r[0]);b.var(RP,240);n+=1
        if b.pos==p and not b.ow:print('interrupted',b.pos);cap();return False
        if n%22==0:cap()
    return False
def use():
    b.move('UP');cap();b.tap('A',4,110);cap()
    for _ in range(6):
        if b.settle(40):break
        b.tap('A',4,40)
    b.step(20);cap();print('flag blue',b.flag(0x20))
print('gate reachable at start?',b.path(G[0]) is not None)
print('C',go(K[0]));use();print('back at start?',go(A));print('F',go(K[2]));use()
g=(G[0][0],G[0][1]+1);print('gate',go(g));cap();b.step(30,('UP',));b.step(60);cap();b.talk();cap();print('end',b.pos,'steps',n)
b.warp('CorruptedWorld',*A,200);b.settle();print('reload keeps colour',b.flag(0x20))
W=Image.new('RGB',(6*240,(len(o)+5)//6*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%6*240,i//6*160))
W.save('/tmp/fr/cw.png');print(W.size)
