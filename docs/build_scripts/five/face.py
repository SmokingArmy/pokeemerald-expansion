from nat2 import *
from PIL import ImageDraw
R=pickle.load(open('r.pkl','rb'))
def zoom(L,path,z=20):
    W=Image.new('RGB',(1920,len(L)*420),(150,190,140));g=ImageDraw.Draw(W)
    for k,(i,c,(x0,y0,x1,y1)) in enumerate(L):
        s,pal=R[i,0,c];oy=k*420
        for y in range(y0,min(y1,s.shape[0])):
            for x in range(x0,min(x1,s.shape[1])):
                if s[y,x]:g.rectangle((20+(x-x0)*z,oy+20+(y-y0)*z,20+(x-x0)*z+z-1,oy+20+(y-y0)*z+z-1),fill=tuple(int(v) for v in pal[s[y,x]-1]));g.text((24+(x-x0)*z,oy+24+(y-y0)*z),str(s[y,x]),fill=(255,0,255))
        for x in range(x0,x1,2):g.text((22+(x-x0)*z,oy+4),str(x),fill=(0,0,0))
        for y in range(y0,y1,2):g.text((2,oy+24+(y-y0)*z),str(y),fill=(0,0,0))
        q,n=cells(i)[0,c];h,w=s.shape;fx,fy=q.shape[1]/w,q.shape[0]/h
        im=Image.fromarray(q.astype(np.uint8)).crop((int(x0*fx),int(y0*fy),int(x1*fx),int(y1*fy)));W.paste(im.resize((int(400*im.width/im.height),400),0),(960,oy+10))
        g.text((700,oy+200),' '.join(f'{a+1}:{tuple(int(v) for v in p)}' for a,p in enumerate(pal))[:0],fill=(0,0,0));print(i,c,[(a+1,tuple(int(v) for v in p)) for a,p in enumerate(pal)])
    W.save(path)
zoom([(1,0,(0,4,22,22)),(1,1,(4,8,30,27)),(4,0,(6,8,24,24)),(4,1,(10,12,32,30)),(0,0,(0,6,20,24))],'/tmp/fr/z1.png')
zoom([(3,0,(4,6,30,26)),(3,1,(12,4,36,24)),(3,2,(18,8,42,28)),(2,0,(4,6,24,24)),(2,1,(2,8,26,26))],'/tmp/fr/z2.png')
