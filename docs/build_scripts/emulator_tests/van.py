exec(open('new.py').read())
o=[];b.flag(0x860,1);b.warp('DrescoCity',30,30,150)
import re
hit=0;st=0
for t in range(14):
    b.step(90)
    for k in('LEFT','RIGHT'):
        p=b.pos;b.step(40,(k,));
        if b.pos==p:st+=1;cap()
print('blocked times',st,b.pos)
W=Image.new('RGB',(5*240,-(-max(1,len(o))//5)*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%5*240,i//5*160))
W.save('/tmp/fr/van.png')
