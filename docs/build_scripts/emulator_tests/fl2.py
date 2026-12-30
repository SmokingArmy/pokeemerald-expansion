exec(open('fl1.py').read().split("if __name__")[0])
Z=[]
def z():Z.append(np.array(b.img().convert('RGB')))
def go(name,ctl,shots):
    global Z
    b.warp('LittlerootTown',19,34,150);cmd(0xBEE7);want=dict(shots)
    def c(s):
        k=(s['scene'],s['t'])
        if k in want:want.pop(k);z()
        return ctl(s)
    r=flight(None,c,9000);print(name,r[0],r[1]['orbs'],'hits',r[2],r[3][:6])
    b.step(150);b.tap('A',4,60);b.tap('A',4,60);p0=b.pos;b.step(40,('DOWN',));b.step(20);print('  back',b.map,p0,b.pos)
rng=np.random.default_rng(1)
def views(s):
    if s['scene']==2 and s['t']<520:return[('LEFT',),('UP',),('DOWN',),('RIGHT','UP'),('LEFT','DOWN')][s['t']//70%5]
    return pilot(s)
def bad(s):
    if s['scene']==1:return('LEFT','B') if s['t']//200%2 else('RIGHT','B')
    return pilot(s)
def idle(s):return() if s['scene']!=2 or s['t']<900 else pilot(s)
def skip(s):
    if s['scene'] in(0,3):return('B',) if s['t']%10<3 else()
    return pilot(s)+(('B',) if s['scene']==1 else())
go('views',views,{(1,150):1,(1,700):1,(2,60):1,(2,95):1,(2,165):1,(2,235):1,(2,300):1,(2,370):1}.items())
go('bad',bad,{(1,300):1,(1,310):1,(1,420):1}.items())
go('idle',idle,{(1,800):1}.items());go('skip+boost',skip,{(1,300):1}.items())
W=Image.new('RGB',(4*480,(len(Z)+3)//4*320))
for i,q in enumerate(Z):W.paste(Image.fromarray(q).resize((480,320),0),(i%4*480,i//4*320))
W.save('/tmp/fr/fl2.png')
