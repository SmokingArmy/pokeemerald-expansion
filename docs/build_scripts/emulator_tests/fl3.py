exec(open('fl2.py').read().split("go('views'")[0].replace("b.step(40,('DOWN',))","b.step(40,('RIGHT',))"))
def lr(s):
    if s['scene']==1 and s['t']<340:return('RIGHT',) if s['t']//40%2 else('LEFT','B')
    return views(s)
go('views',lr,{(1,200):1,(1,240):1,(1,230):1,(1,275):1,(2,95):1,(2,300):1,(2,370):1,(2,50):1}.items())
W=Image.new('RGB',(4*480,(len(Z)+3)//4*320))
for i,q in enumerate(Z):W.paste(Image.fromarray(q).resize((480,320),0),(i%4*480,i//4*320))
W.save('/tmp/fr/fl2.png')
