from verdant2 import *
I=Image.new('RGB',(1500,1100),(146,212,128));x=y=0;mh=0
src=Image.fromarray(res(P6,0,62,44,122).clip(0,255).astype(np.uint8))
for n,o in [('src',src)]+[(n,globals()[n]) for n in('PLANT','CYAN','GLOWB','GLOWF','STONE','FLAG_','BOXV','LAMP','TREEG','TREEB','TREE','TANK','CRATE','BOX2')]:
    k=8;q=o.resize((o.width*k,o.height*k),0)
    if x+q.width>1500:x=0;y+=mh+8;mh=0
    I.paste(q,(x,y),q if q.mode=='RGBA' else None);x+=q.width+10;mh=max(mh,q.height);print(n,o.size)
I.save('/tmp/fr/pl.png')
