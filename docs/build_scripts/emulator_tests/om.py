exec(open('new.py').read())
o=[]
b.warp('NeonCity',14,54,200);b.step(70,('RIGHT',))
for k in range(16):b.step(4,('RIGHT',));cap()
b.step(40,('LEFT',))
for k in range(8):b.step(4,('LEFT',));cap()
W=Image.new('RGB',(8*180,3*130))
for i,q in enumerate(o):W.paste(Image.fromarray(q).crop((75,42,165,107)).resize((180,130),0),(i%8*180,i//8*130))
W.save('/tmp/fr/om.png')
