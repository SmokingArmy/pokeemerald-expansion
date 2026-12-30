import hand,numpy as np
from hand import *
old=o[:,384:448]
def headold(rows,cols,ylim=45):
    h=old[24:ylim,11:11+33].copy();h=np.delete(h,rows,0);return np.delete(h,cols,1)
V=[([12,14],[9,12]),([12,14,17],[8,12]),([11,13],[5,9,12])]
def side(ph,v=0,SH=1):
    b=1 if ph else 0;F=np.zeros((64,64),int)
    for y in range(24,54):
        for i in range(29,48):
            if old[y,11+i] and i>=(33 if y in(32,33,34,35,38,39,40) else 30 if y<42 else 33 if y>=47 else 36) and not(y in(30,31) and i<29):F[y-b,11+i-SH]=old[y,11+i]
    paste(F,LEGS[ph],52,11);paste(F,SIDE[-1:],51,11);paste(F,BODY,42-b,11)
    r,c=V[v];h=headold(r,c)
    # keep only head, horns and mane (drop chest rows and the tail)
    n=h.shape[0];top=42-b-n+1
    for y in range(n):
        for x in range(h.shape[1]):
            if h[y,x] and (x<27 if y>4 else x<24) and not(y>=n-3 and (x<3 or x>18)):
                F[top+y,11+x+1]=h[y,x]
    return F
if __name__=='__main__':
    W=Image.new('RGB',(1536,800),(120,176,120));q=(120,176,120)
    for v in range(3):
        f=side(0,v);W.paste(big(f[20:63,6:62],9),(v*512,0));r=OP.astype(np.uint8)[side(1,v)];r[side(1,v)==0]=q
        W.paste(Image.fromarray(r[20:63]).resize((256,172),0),(v*512,400));r=OP.astype(np.uint8)[side(2,v)];r[side(2,v)==0]=q;W.paste(Image.fromarray(r[20:63]).resize((256,172),0),(v*512+220,400))
    W.crop((0,0,1536,600)).save('/tmp/fr/h2.png')
