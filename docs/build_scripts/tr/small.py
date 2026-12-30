from paint import *
import pickle
SC=(.252,.285,.315)
WT=np.ones(16);WT[0]=1.0;WT[1]=.82;WT[[11,12]]=1.5;WT[15]=1.45;WT[[13,14]]=1.1;WT[7]=1.1
def down(a,s):
    H,W=a.shape;h,w=int(np.ceil(H*s)),int(np.ceil(W*s));u=8
    b=np.repeat(np.repeat(a,u,0),u,1);r=np.zeros((h,w),np.uint8)
    for y in range(h):
        for x in range(w):
            q=b[int(y/s*u):int((y+1)/s*u),int(x/s*u):int((x+1)/s*u)]
            if q.size==0:continue
            v=np.bincount(q.ravel(),minlength=16)*WT
            if v[0]>.5*v.sum():continue
            v[0]=0;r[y,x]=v.argmax()
    return r
def edge(r):
    p=np.pad(r,1);e=(p[:-2,1:-1]==0)|(p[2:,1:-1]==0)|(p[1:-1,:-2]==0)|(p[1:-1,2:]==0);o=r.copy();o[(r>0)&e&~np.isin(r,(15,14))]=1;return o
def ringat(o,x,y,rx,ry,big):
    cx,cy=int(round(x-.5)),int(round(y-.5))
    P={'b':[".cb.","c22b","c22b","b22b",".bb."],'B':["..c..",".c2b.","c222b","c222b","c222b",".b2b.","..b.."],'m':[".cb.","c22b","b22b",".bb."],'s':["cb","2b","bb"],'t':[".cb","c2b","b2b","bb."],'u':[".cb","c2b","c2b","b2b","bb."],'v':[".b.","c2b","c2b",".b."]}[big]
    h,w=len(P),len(P[0]);y0=int(round(y-h/2));x0=int(round(x-w/2))
    q=o[max(y0-2,0):y0+h+2,max(x0-2,0):x0+w+2];q[np.isin(q,(11,12))]=3
    for j,r in enumerate(P):
        for i,c in enumerate(r):
            if c!='.' and 0<=y0+j<o.shape[0] and 0<=x0+i<o.shape[1]:o[y0+j,x0+i]=int(c,16)
def make(k,a,e):
    s=SC[int(k[0])];o=edge(down(a,s));n=k[1:];sp=SP[k];st=int(k[0])
    for i,(x,y,rx,ry,rot) in enumerate(sp.get('o',[])):
        (X,Y),=cv(n,[(x,y)])
        if n[0]=='d':b='B' if st==2 else 'b' if st else 'm'
        elif i==0:b='u' if st else 't'
        else:b='v' if (i==2 or st==2) else 's'
        ringat(o,X*s,Y*s,rx*K*s,ry*K*s,b)
    for j,(x,y) in enumerate(e):
        X,Y=int(x*s),int(y*s)
        if n[0]=='d':
            d=1 if j==0 else -1;ins=[(0,0,12),(d,0,7),(d,1,11)] if st else [(0,0,12),(d,0,11)]
        else:ins=[(0,0,7),(1,0,12),(1,-1,1),(0,-1,1)]+([(1,1,11)] if st else [])
        for dx,dy,c in ins:o[Y+dy,X+dx]=c
    # stray single pixels
    for y in range(1,o.shape[0]-1):
        for x in range(1,o.shape[1]-1):
            if o[y,x] and (o[y-1:y+2,x-1:x+2]>0).sum()<=2:o[y,x]=0
    ys,xs=np.where(o>0);return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
if __name__=='__main__':
    A=pickle.load(open('a.pkl','rb'));R={k:make(k,*A[k]) for k in A};pickle.dump(R,open('s.pkl','wb'));W=Image.new('RGB',(1900,900),(120,176,120));P=PAL.copy();P[0]=(120,176,120)
    for s in range(3):
        x=0
        for n in('di','ds','ui','us','li','ls','lt'):
            r=R[f'{s}{n}'];z=6;W.paste(Image.fromarray(P[r]).resize((r.shape[1]*z,r.shape[0]*z),0),(x,s*250));x+=r.shape[1]*z+14
            W.paste(Image.fromarray(P[r]).resize((r.shape[1]*2,r.shape[0]*2),0),(100*['di','ds','ui','us','li','ls','lt'].index(n)+s*0+ (700*0),760+s*0) if s==2 else (1840,0));print(s,n,r.shape,end='; ')
    W.save('/tmp/fr/sm.png')
