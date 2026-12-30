exec(open('new.py').read())
J=json.load(open('/home/claude/w/vr/cw.json'));A=tuple(J['A']);G=J['G']
def reg(n):return [hex(b.u16(0x04000000+i)) for i in n] if 0 else None
def t(label,seq):
    for m,x,y,mode in seq:
        b.warp(m,x,y,200);b.settle();b.step(30)
        if mode=='gate':b.step(24,('UP',));b.step(100)
        if mode=='gate2':b.step(24,('UP',));b.step(130);b.talk();b.step(30)
    cap();print(label,b.map,b.lock)
g=(G[0][0],G[0][1]+1)
t('plain',[('CorruptedWorld',*A,''),('Route102',34,16,'')])
t('gate open box',[('CorruptedWorld',*g,'gate'),('Route102',34,16,'')])
t('again',[('GalaxyRoute',62,45,''),('Route102',34,16,'')])
t('gate done',[('CorruptedWorld',*g,'gate2'),('Route102',34,16,'')])
t('neb',[('NebulaneBase',10,56,''),('Route102',34,16,'')])
t('dresco',[('DrescoCity',30,40,''),('Route102',34,16,'')])
W=Image.new('RGB',(720,320))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%3*240,i//3*160))
W.save('/tmp/fr/st3.png')
