import sys;sys.path.insert(0,'/home/claude/w')
from audit import *
from PIL import ImageDraw
for n in sys.argv[1:]:
    l=J[n]['layout'];M=Map(l);d,beh=load(n);h,w=d.shape;im=M.render(d&1023).convert('RGB').resize((w*32,h*32),0);D=ImageDraw.Draw(im,'RGBA');col=(d>>10)&3
    st=[(q['x'],q['y']+1) for q in J[n]['warp_events']]+[(c['x'],c['y']) for c in J[n]['coord_events']];seen={p for p in st if 0<=p[0]<w and 0<=p[1]<h and not col[p[1],p[0]]};q=list(seen)
    while q:
        x,y=q.pop()
        for a,c in((1,0),(-1,0),(0,1),(0,-1)):
            p=(x+a,y+c)
            if 0<=p[0]<w and 0<=p[1]<h and p not in seen and not col[p[1],p[0]]:seen.add(p);q.append(p)
    for y in range(h):
        for x in range(w):
            if (x,y) in seen:
                wat='WATER' in beh[y,x] or 'OCEAN' in beh[y,x] or 'POND' in beh[y,x] or (d[y,x]>>12)==1
                D.rectangle((x*32+10,y*32+10,x*32+22,y*32+22),fill=(80,80,255,210) if wat else (255,255,0,190))
    for o in J[n]['object_events']:D.ellipse((o['x']*32+6,o['y']*32+6,o['x']*32+26,o['y']*32+26),outline=(255,0,0),width=3)
    for q_ in J[n]['warp_events']:D.rectangle((q_['x']*32+2,q_['y']*32+2,q_['x']*32+30,q_['y']*32+30),outline=(255,0,255),width=3)
    for x in range(0,w,5):
        for yy in range(0,h,12):D.text((x*32+2,yy*32),str(x),fill='red')
    for y in range(0,h,5):
        for xx in range(0,w,14):D.text((xx*32+2,y*32+12),'y%d'%y,fill='red')
    im.save(f'/tmp/ov_{n}.png');print(n,im.size)
