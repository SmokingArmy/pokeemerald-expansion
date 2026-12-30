exec(open('new.py').read())
b.h.retro_reset();o.clear();n=0
import sys
while n<900 and (b.u32(SYM['gMain']+4)&~1)!=(SYM['CB2_RunShot']&~1):b.step(1);n+=1
print('starts at',n)
for i in range(108):b.step(15);cap()
W=Image.new('RGB',(12*200,9*134))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((200,133)),(i%12*200,i//12*134))
W.save('/tmp/fr/op.png')
