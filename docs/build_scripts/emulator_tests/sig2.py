exec(open('sig.py').read())
b.flag(0x25,1);b.flag(badge,1);b.var(FS,5);b.var(VS,1);b.flag(F_('FLAG_CALL_HARBOR'),1)
# ride from the beach of Tidehaven over the border
b.warp('Tidehaven',26,45,300);st('pier');b.tap('DOWN',6,20);b.tap('A',6,60);say(6);b.step(120);st('board?');cap()
for i in range(9):b.step(16,('DOWN',));b.step(2)
st('south');b.step(60);cap()
for i in range(6):b.step(16,('DOWN',));b.step(2)
st('south2');b.step(60);cap()
for x,y in((14,14),(33,20)):
    b.warp('SignalPlatform',x,y,300);b.step(60);cap();st('w')
b.warp('SignalPlatform',18,33,300);b.step(60);cap();st('dock')
for i in range(4):
    b.step(16,('UP',));b.step(4)
    if b.lock:break
b.step(60);say();st('arrive')
sheet('/tmp/fr/g2.png',c=5)
