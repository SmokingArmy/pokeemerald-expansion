exec(open('sea1.py').read().split("if __name__")[0])
A=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sLightingPreview'][0];b.wr(A,bytes([12]))
vs=open('/home/claude/repo/include/constants/vars.h').read();V=lambda n:int(re.search(r'#define '+n+r'\s+(0x\w+)',vs)[1],16)
b.flag(0x860,0);b.var(V('VAR_EVERMERE_CHAPTER1'),3)
b.warp('LittlerootTown',28,7,300);snap('entry');go('LEFT',6);snap('grass');go('LEFT',7);snap('near');go('LEFT',5);cap();print(b.pos,b.lock)
for i in range(14):
    b.step(50)
    if i in(3,6,8,10,13):cap()
for _ in range(6):b.tap('A',4,40)
snap('after');
for k,n in(('UP',1),('LEFT',2),('UP',1)):go(k,n);print(b.pos)
b.step(200);snap('through')
b.warp('LittlerootTown',9,6,260);snap('return');go('DOWN',1);go('RIGHT',14);snap('out')
sheet('/tmp/fr/po.png')
