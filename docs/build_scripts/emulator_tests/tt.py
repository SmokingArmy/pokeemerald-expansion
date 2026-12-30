exec(open('new.py').read())
b.warp('DrescoCity_RedDoor_1F',5,5,150);b.settle();cmd(0xBEE3);cmd(0xBEE1,1573,60);b.warp('Route102',42,36,200);b.settle();b.step(30);b.move('RIGHT')
last=None
for i in range(700):
    b.step(3);x=np.array(b.img().convert('RGB')).astype(int)
    if i%30==29:b.tap('A',2,1)
    if last is None or abs(x-last).mean()>4:cap();last=x
    if len(o)>=40:break
W=Image.new('RGB',(8*240,5*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%8*240,i//8*160))
W.save('/tmp/fr/tt.png')
