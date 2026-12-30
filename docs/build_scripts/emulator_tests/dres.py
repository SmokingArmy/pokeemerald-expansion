exec(open('sig.py').read())
b.var(0x40FB,1);cmd(0xBEE3);cmd(0xBEE1,65,60)
B0=int(re.search(r'FLAG_BADGE01_GET\s+\(SYSTEM_FLAGS \+ (0x\w+)\)',fl2)[1],16)+0x860
b.warp('DrescoCity',10,18,300);go('UP',3);b.step(120);cap();st('center')
go('DOWN',3);b.step(120);st('out');cap()
b.warp('DrescoCity',30,30,300);go('UP',3);b.step(120);cap();st('mart');go('DOWN',4);b.step(120);st('out')
b.warp('DrescoCity_PokemonCenter',2,6,240);go('LEFT',1);b.step(200);st('upstairs?');cap()
def talkto(x,y,k,t,n=60):
    b.warp('DrescoCity',x,y,260);b.tap(k,6,20);b.tap('A',6,30);say(n,every=9);st(t+' lunch %d'%b.var(0x40B8))
talkto(34,29,'UP','ask');talkto(50,40,'UP','one');talkto(38,51,'UP','two');talkto(27,64,'DOWN','three');talkto(34,29,'UP','reward')
talkto(29,49,'UP','ace',5)
for k in range(120):
    if k%14==0:cap()
    b.tap('A',4,30)
    if k>9 and b.ow and not b.lock:break
st('ace done %d'%k)
for x,y in((15,40),(14,62),(33,63),(42,40),(37,18),(18,11)):b.warp('DrescoCity',x,y,260);b.step(40);cap()
sheet('/tmp/fr/dres.png',c=7,z=1)
