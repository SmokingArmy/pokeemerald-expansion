from clean import *
HR={C1:H1,C2:H2,C3:H3};CL={H1:C1,H2:C2,H3:C3}
OFFS={'b':[(0,0),(8,0),(9,0),(-4,0)],'g':[(0,0),(5,0),(5,0),(-7,0)]}
def head0(g,w):
    h=g.copy();lim=29 if w=='b' else 29;h[lim:]=0
    if w=='b':h[28:,:]=0
    else:h[28:,20:]=0
    # nothing of the hood or hand in the head stamp
    for y in range(64):
        for x in range(64):
            if h[y,x] in HR:h[y,x]=HR[h[y,x]]
    F={'b':{(37,19):OUT,(37,20):OUT,(37,21):C1,(36,20):W,(36,19):W,(36,21):W,(35,20):S1,(35,21):S1,(35,19):OUT,(38,19):W,(38,20):W,(38,21):W},
       'g':{**{(x,18):T2 for x in range(40,45)},**{(x,22):T2 for x in range(40,45)},**{(x,19):T2 for x in range(35,40)},(35,19):T1,
            (40,19):T2,(41,19):OUT,(42,19):OUT,(43,19):OUT,(44,19):T2,(40,20):T2,(41,20):W,(42,20):OUT,(43,20):W,(44,20):T2,(40,21):T2,(41,21):W,(42,21):C1,(43,21):W,(44,21):T2,
            (44,18):T1,(44,22):T1,(40,22):T1}}[w]
    for (x,y),v in F.items():h[y,x]=v
    return h
def cloth(g,h,w,i):
    n=g.copy();dx,dy=OFFS[w][i];hm=np.roll(h,dx,1)>0
    zip_=lambda x,y:i==3 and 30<y<46 and x>25
    for y in range(64):
        for x in range(64):
            if hm[y,x]:continue
            n[y,x]=CL.get(n[y,x],n[y,x])
    return specks(n,zip_)
def build(w):
    L=pickle.load(open(w+'raw.pkl','rb'));h=head0(L[0],w);o=[]
    for i,g in enumerate(L):
        dx,dy=OFFS[w][i];H=np.roll(h,dx,1);n=cloth(g,h,w,i);dil=nd.binary_dilation(H>0,np.ones((3,3)),iterations=2)
        for y in range(28):
            for x in range(64):
                if H[y,x]:n[y,x]=H[y,x]
                elif dil[y,x] and y<20 and g[y,x] in(OUT,H1,H2,H3,C1,C2,C3,T1,T2,T3):n[y,x]=0
        m=np.zeros((64,64),int);m[2:]=n[:62];o.append(m)
    return o
if __name__=='__main__':
    Q=[(g,p) for w,p in(('b',BOY),('g',GIRL)) for g in build(w)]
    show(Q,'/tmp/fr/cv.png',7,4)
