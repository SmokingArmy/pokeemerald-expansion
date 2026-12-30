from city import *
F=[lambda t:t,lambda t:t[:,::-1],lambda t:t[::-1],lambda t:t[::-1,::-1]]
def ts(a):
    return {min(f(a[y:y+8,x:x+8]).tobytes() for f in F) for y in range(0,a.shape[0]//8*8,8) for x in range(0,a.shape[1]//8*8,8) if a[y:y+8,x:x+8,3].any()}
O=list(OBJ);OBJ.clear();L,HU=compose();g=ts(L[0])|ts(L[1]);print('ground',len(ts(L[0])),len(g));seen=set(g)
for o in O:
    OBJ[:]=[o];L,HU=compose();u=ts(L[1])|ts(L[2]);n=u-seen;seen|=u
    if n:print(o[0].shape,o[1],o[2],len(n))
