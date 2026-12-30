from mug2 import *
import pickle
M=pickle.load(open('mugs.pkl','rb'))
def box(g,x0,x1,y0,y1,c):g[y0:y1+1,x0:x1+1]=c
b,Pb=M[0];g,Pg=M[1]
for _ in range(4):                                   # sky-blue crumbs outside his outline
    p=np.pad(b,1);S=[p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]];m=(b==6)&(sum((s==0) for s in S)>=1)&(sum(np.isin(s,(7,8)) for s in S)==0)
    m[50:]=False;b[m]=0
b[:45][(b[:45]==6)&(np.arange(64)[None]<21)&(np.arange(45)[:,None]<13)]=1
box(b,25,30,28,28,1);box(b,26,27,29,34,15);box(b,28,30,29,31,1);box(b,28,30,32,34,14);box(b,31,31,29,34,11)
box(b,37,42,28,28,1);box(b,41,42,29,34,15);box(b,38,40,29,31,1);box(b,38,40,32,34,14);box(b,37,37,30,34,11);b[34,28:31]=[14,14,12]*1;b[34,38:41]=[12,14,14]
b[29,28]=12;b[29,38]=12
box(g,19,24,32,32,1);box(g,20,20,33,38,15);box(g,21,23,33,35,1);box(g,21,23,36,38,14);box(g,24,24,34,38,11)
box(g,30,35,32,32,1);box(g,33,34,33,38,15);box(g,30,32,33,35,1);box(g,30,32,36,38,14);box(g,29,29,34,38,11);g[33,21]=12;g[33,30]=12
g[40,54]=6 if g[40,54]==15 else g[40,54]
for a in(b,g):                                       # lone accent dots on cloth
    for y in range(52,64):
        for x in range(1,63):
            if a[y,x] in(6,7,8,10,9) :
                q=a[max(0,y-1):y+2,x-1:x+2]
                if np.isin(q,(6,7,8,9,10,11)).sum()<=2:a[y,x]=13
def ol(a):
    n=a.copy();p=np.pad(a>0,1);e=(a>0)&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]);e[63]=e[:,0]=e[:,63]=False
    n[e&np.isin(a,(2,3,4,5,6,12,13,9,10))]=1;return n
b,g=ol(b),ol(g);pickle.dump([(b,Pb),(g,Pg)],open('mugs3.pkl','wb'))
rgb=lambda a,P,bg:np.array([bg]+P,np.uint8)[a]
W=Image.new('RGB',(1300,640),(8,24,40))
for i,(a,P) in enumerate(((b,Pb),(g,Pg))):W.paste(Image.fromarray(rgb(a,P,(8,24,40))).resize((640,640),0),(i*655,0))
W.save('/tmp/fr/mug.png')
