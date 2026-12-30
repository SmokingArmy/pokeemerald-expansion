exec(open('new.py').read())
def shot():return np.array(b.img().convert('RGB'))
L=(5,20,45);b.warp('GalaxyRoute',62,45,200);b.settle()
for i,n in enumerate(N):
    cmd(0xBEE3);cmd(0xBEE1,SP[n],L[i%3]);b.step(30)
    cmd(0xBEE2,SP[N[(i+3)%9]],L[i%3],1 if i in(2,5,8) else 0)
    seen=0
    for t in range(120):
        b.step(20);a=shot()
        if b.ow:continue
        # command box is up when the menu text shows at the lower right
        if t>20 and abs(a[116:156,130:230].astype(int)-(shot() if b.step(6) else shot())[116:156,130:230]).max()<1:
            w=(a[118:154,136:226].min(2)>180).sum()
            if w>120:break
        if t%12==11:b.tap('B',2,4)
    o.append(shot());print(n,t)
    for _ in range(3):b.tap('B',3,10)
    b.tap('DOWN',3,10);b.tap('RIGHT',3,10);b.tap('A',3,60)
    for _ in range(40):
        b.step(20);b.tap('A',3,10)
        if b.ow:break
    b.settle()
W=Image.new('RGB',(3*480,3*320))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((480,320),0),(i%3*480,i//3*320))
W.save('/tmp/fr/bat.png')
