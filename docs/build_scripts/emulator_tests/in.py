exec(open('new.py').read())
b.h.retro_reset();
for i in range(24):b.step(120);cap()
W=Image.new('RGB',(6*240,4*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
W.save('/tmp/fr/in.png')
o.clear();b.h.retro_reset();b.step(300)
for i in range(60):b.step(6,('A','START'));b.step(6)
