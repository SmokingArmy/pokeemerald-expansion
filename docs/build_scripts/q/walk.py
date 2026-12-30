import sys;sys.path.insert(0,'/home/claude/w/tr')
import paint as T,seg
from paint import *
from scipy.ndimage import distance_transform_edt as edt,label
PAL=PAL.copy();PAL[2]=(40,33,54);PAL[3]=(66,52,86);PAL[4]=(104,88,122)
def materials(k):       # run the painter but keep its material map
    src=open('/home/claude/w/tr/paint.py').read();return None
code=open('/home/claude/w/tr/paint.py').read();i=code.index('def paint(k):');j=code.index("    # shade\n",i)
ns=dict(T.__dict__);exec(code[i:j].replace('def paint(k):','def mat(k):')+"    return M,ln,bg,g\n",ns);mat=ns['mat']
def shade(k):
    M,ln,bg,g=mat(k);n=k[1:];sp=SP[k];shp=M.shape;sil=(M>0)|ln;out=np.zeros(shp,np.uint8);yy,xx=np.mgrid[0:shp[0],0:shp[1]]
    def off(m,dx,dy):
        r=np.zeros_like(m);H,W=m.shape;r[max(dy,0):H+min(dy,0),max(dx,0):W+min(dx,0)]=m[max(-dy,0):H-max(dy,0),max(-dx,0):W-max(dx,0)];return r
    # fill lines with the nearest material so shading flows over them
    idx=edt(M==0,return_indices=True)[1];F=np.where(sil,M[idx[0],idx[1]],0)
    for c in 'HDTOCXwG':
        m=F==MI[c]
        if not m.any():continue
        # light comes from the upper left; every closed part is shaded on its own
        part=(M==MI[c]);d=edt(part)
        lit=part&~off(part,4,4);sha=part&~off(part,-4,-5)
        if c=='H':out[m]=6;out[lit]=7;out[part&~off(part,7,6)]=7;out[sha]=5
        elif c=='D':out[m]=3;out[lit]=4;out[sha]=2
        elif c=='w':out[m]=5;out[sha]=4
        elif c=='C':out[m]=15
        elif c=='O':
            cx,cy=xx[m].mean(),yy[m].mean();r=np.hypot(xx-cx+4,yy-cy+4);out[m]=8;out[m&(r<13)]=9;out[m&(r<6)]=10
        elif c=='X':x0=xx[m].mean();y0=yy[m].mean();out[m]=8;out[m&(xx<x0)]=9;out[m&(xx<x0)&(yy<y0)]=10;out[m&(np.abs(xx-x0)<2)&(yy<y0)]=12
        elif c=='T':out[m]=8;out[part&~off(part,6,6)]=9;out[lit]=10
        else:
            out[m]=13;out[part&(d<8)&~off(part,7,7)]=9;out[part&~off(part,4,3)]=10
            w=np.sin(xx*.13+yy*.10+1.4*np.sin(yy*.09)) if n[0]!='u' else np.sin(yy*.17-xx*.07+1.6*np.sin(xx*.11));q=part&(d>5);out[q&(np.abs(w)<.38)]=14;out[q&(np.abs(w)<.13)]=15
    # black only around the outside, coloured lines inside
    dist=edt(sil);outer=ln&(dist<=4.2)
    near=lambda c,r:edt(M!=MI[c])<=r
    H=near('H',3.2);D=near('D',3.2)|near('w',3.2);G=near('G',3.2)|near('T',3.2)
    out[ln]=1;inn=ln&~outer
    out[inn&H&~D&~G]=4;out[inn&D&~H&~G]=1;out[inn&G&~D&~H]=8;out[inn&H&D]=2
    for x,y,rx,ry,rot in sp.get('o',[]):
        (x,y),=cv(n,[(x,y)]);e=ell(shp,x,y,rx*K,ry*K,rot);out[(e<=1.05)&np.isin(out,(1,2,3,4))]=3
    if 'g' in sp:
        (x,y),=cv(n,[sp['g']]);q=np.hypot(xx-x,yy-y);out[q<6.5]=9;out[q<4.6]=10;out[q<2.6]=7
    out[~sil]=0;return out,[cv(n,[e])[0] for e in sp.get('e',[])]
SC=(.25,.29,.325);WT=np.ones(16);WT[1]=.9;WT[15]=1.35;WT[14]=1.15;WT[2]=.9;WT[7]=1.05;WT[12]=1.6
def down(a,s,oy=0,ox=0):
    H,W=a.shape;u=8;b=np.repeat(np.repeat(a,u,0),u,1);h,w=int(H*s)+1,int(W*s)+1;r=np.zeros((h,w),np.uint8)
    for y in range(h):
        for x in range(w):
            q=b[max(int((y+oy)/s*u),0):int((y+1+oy)/s*u),max(int((x+ox)/s*u),0):int((x+1+ox)/s*u)]
            if not q.size:continue
            v=np.bincount(q.ravel(),minlength=16)*WT
            if v[0]>.52*v.sum():continue
            v[0]=0
            # tones of one material vote together first
            fam=[(1,),(2,3,4),(5,6,7),(8,9,10),(13,14,15),(11,12)];z=[sum(v[i] for i in f) for f in fam];f=fam[int(np.argmax(z))];r[y,x]=max(f,key=lambda i:v[i])
    return r
def put(o,x,y,rows,wipe=True):
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c!='.' and 0<=y+j<o.shape[0] and 0<=x+i<o.shape[1]:o[y+j,x+i]=int(c,16)
RG={'0f':[".cb.","c33b","c33b",".bb."],'1f':[".cb.","c33b","c33b","b33b",".bb."],'2f':["..c..",".c3b.","c333b","c333b","c333b",".b3b.","..b.."],
 '0h':[".cb","c3b","c3b","bb."],'1h':[".cb","c3b","c3b","c3b","bb."],'2h':[".cb.",".c3b","c33b","c33b","c3b.",".bb."][:0] or [".cb","c3b","c3b","c3b","b3b","bb."],
 '0b':[".b.","c3b","c3b",".b."],'1b':[".cb.","c33b","c33b",".bb."],'2b':[".cb.","c33b","c33b","c33b",".bb."]}
EF={0:["11.","cb1","1b."],1:["11..","1cb1",".17b"],2:["11..","1cb1",".17b"]}
ES={0:["11","7c","1b"],1:[".11","17c",".bb"],2:["..11","117c",".1bb"]}
OFFS={}
def make(k):
    a,e=shade(k);s=SC[int(k[0])];n=k[1:];o=down(a,s);st=int(k[0]);p=np.pad(o,1);z=(p[:-2,1:-1]==0)|(p[2:,1:-1]==0)|(p[1:-1,:-2]==0)|(p[1:-1,2:]==0)
    o[(o>0)&z&~np.isin(o,(15,14))]=1
    for i,(x,y,rx,ry,rot) in enumerate(SP[k].get('o',[])):
        (X,Y),=cv(n,[(x,y)]);R=RG[f"{st}{'f' if n[0]=='d' else 'h' if i==0 else 'b'}"];h,w=len(R),len(R[0]);put(o,int(round(X*s-w/2)),int(round(Y*s-h/2)),R)
    for j,(x,y) in enumerate(e):
        X,Y=x*s,y*s
        if n[0]=='d':
            R=EF[st];R=R if j==0 else [r[::-1] for r in R];put(o,int(round(X-len(R[0])/2)),int(round(Y-1.2)),R)
        else:R=ES[st];put(o,int(round(X-len(R[0])/2)),int(round(Y-1.2)),R)
    for y in range(1,o.shape[0]-1):
        for x in range(1,o.shape[1]-1):
            if o[y,x] and (o[y-1:y+2,x-1:x+2]>0).sum()<=2:o[y,x]=0
    if st==2 and n[0]=='l':
        l,c=label(o>0,np.ones((3,3)));q=np.bincount(l.ravel());q[0]=0;m=(l>0)&(l!=q.argmax());ys,xs=np.where(m);cx=int(round((xs.min()+xs.max())/2));y0=ys.min();o[m]=0
        H=["......7ffffff......","...77f.......fff...",".7f.............ff.","f.................f",".ff.............ff.","...fff.......fff...","......fff.fff......"]
        put(o,cx-9,y0+1,H);put(o,cx-3,y0+3,["...1...","..1c1..",".1ac91.",".1a991.","1aa9981",".1a981.",".19881.","..181..","...1..."])
        OFFS[k]=1
    ys,xs=np.where(o>0);return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
if __name__=='__main__':
    import pickle
    A={k:shade(k) for k in SP};T.PAL[:]=PAL;show(A).save('/tmp/fr/w0.png')
    R={k:make(k) for k in SP}
    # Luminex: the planet and tail of the standing frame, carried by the steps
    a=R['1li'];s1=SC[1]
    def org(k):
        A0,_=shade(k);ys,xs=np.where(down(A0,s1)>0);return xs.min(),ys.min()
    ax,ay=org('1li');hx,hy=(488*K-ax/s1+0)*s1,((940*K-124)*s1-ay);hx=488*K*s1-ax
    m=np.zeros(a.shape,bool);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];m=(a>0)&(xx>=hx+4.0)&(yy>=(728*K-124)*s1-ay)&(yy<=hy+3)
    for k,(px,py) in(('1ls',(1322*K-172.8,927*K-124)),('1lt',(2165*K-345.6,915*K-124))):
        bx,by=org(k);dx=int(round(px*s1-bx-hx));dy=int(round(py*s1-by-hy));b=np.pad(R[k],((0,2),(0,4)));Y,X=np.mgrid[0:b.shape[0],0:b.shape[1]]
        b[(X>=hx+dx+4.0)&(Y>=(728*K-124)*s1-ay+dy)&(Y<=hy+dy+3)&~np.isin(b,(5,6,7))]=0
        ys,xs=np.where(m)
        for y,x in zip(ys,xs):
            if 0<=y+dy<b.shape[0] and 0<=x+dx<b.shape[1]:b[y+dy,x+dx]=a[y,x]
        ys,xs=np.where(b>0);R[k]=b[ys.min():ys.max()+1,xs.min():xs.max()+1]
    pickle.dump(R,open('walk.pkl','wb'));W=Image.new('RGB',(1900,1000),(120,176,120));P=PAL.copy();P[0]=(120,176,120)
    for s in range(3):
        x=0
        for n in('di','ds','ui','us','li','ls','lt'):r=R[f'{s}{n}'];z=6;W.paste(Image.fromarray(P[r]).resize((r.shape[1]*z,r.shape[0]*z),0),(x,s*250));x+=r.shape[1]*z+10;W.paste(Image.fromarray(P[r]).resize((r.shape[1]*2,r.shape[0]*2),0),(s*620+80*['di','ds','ui','us','li','ls','lt'].index(n)+(0),800))
    W.save('/tmp/fr/w1.png')
