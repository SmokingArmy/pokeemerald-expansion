exec(open('new.py').read())
o=[];b.flag(0x26,1)
import re
v=re.search(r'VAR_NEBULANE_HQ_STATE\s+(0x\w+)',open('/home/claude/repo/include/constants/vars.h').read())[1];b.var(int(v,16),1)
b.warp('NebulaneBase_HQ',21,8,150);cap();b.step(60,('UP',));b.step(150);cap();print(b.pos,b.lock);b.tap('A',4,60);b.tap('A',4,60);print(b.lock)
# Omnexion walking sideways, in the city market
b.warp('NeonCity',12,38,200)
for k in range(8):b.step(6,('RIGHT',));cap()
b.step(120,('RIGHT',));b.step(40);cap()
W=Image.new('RGB',(6*240,320))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
W.save('/tmp/fr/hq.png')
