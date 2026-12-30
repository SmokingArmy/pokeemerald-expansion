from tall import *
ACC={'b':[(16,88,120),(16,152,184),(40,216,240)],'g':[(136,24,80),(216,48,120),(248,112,168)]}
def pals(w):
    head=[(16,8,16),(44,32,44),(64,44,60),(88,62,80),(112,80,100),(136,100,120)]+ACC[w]+[(168,96,72),(224,160,120),(248,208,168),(48,72,112),(176,184,208),(248,248,248)]
    body=[(16,8,16),(36,38,50),(52,54,68),(68,72,88),(92,98,116),(148,156,172)]+ACC[w]+[(168,96,72),(224,160,120),(248,208,168),(216,48,48),(200,208,224),(248,248,248)]
    f=lambda P:[tuple(int(round(v/8)*8) if v<252 else 248 for v in c) for c in P]
    return f(head),f(body)
_d=abs(SRC-np.array([120,169,200]));_b=(_d.sum(2)<75)|((_d.max(2)<48)&(SRC[...,2]>SRC[...,0]+40)&(SRC[...,0]>70))
_l,_n=nd.label(_b);_sz=nd.sum(_b,_l,range(1,_n+1));_ok=np.zeros(_n+1,bool);_ok[1:]=_sz>120
BGM=_ok[_l]                      # real background only, never light piping inside the figure
# class numbers (1-based): 1 outline, 2-6 dark->light, 7-9 accent, 10-12 skin, 13 eye blue / red, 14 light grey, 15 white
def vote(w,p,wa=1.55,wl=1.2):
    global SRC
    q,up=cells(w,p,0);keep=SRC;import tall as TL;TL.SRC=np.repeat(BGM[...,None],3,2).astype(float);PH=cells.__globals__['PHASE'];TL.FORCE=PH;m,_=cells(w,p,0);TL.FORCE=None;TL.SRC=keep;m=m[...,0]>.5
    H,W_,n,_=q.shape;S=6;c=(np.arange(S)-(S-1)/2);wt=np.exp(-(c[:,None]**2+c[None]**2)/9).ravel()
    hp,bp=pals(w);g=np.zeros((H,W_),int);cov=np.zeros((H,W_))
    for part,P in((slice(0,up),hp),(slice(up,H),bp)):
        s=q[part];L=lab(s);PL=lab(np.array(P));k=((L[...,None,:]-PL)**2).sum(-1).argmin(-1)+1
        bg=m[part]
        k[bg]=0;acc=np.stack([((k==i)*wt).sum(-1) for i in range(16)],-1)
        cov[part]=1-acc[...,0]/wt.sum()
        fg=acc.copy();fg[...,0]=0;fg[...,7:10]*=wa;fg[...,14:16]*=wl;fg[...,1]*=1.1
        r=fg.argmax(-1);r[cov[part]<.5]=0;g[part]=r
    return g,up
def tidy(g):
    l,n=nd.label(g>0,np.ones((3,3)));sz=nd.sum(g>0,l,range(1,n+1));g[l!=1+int(np.argmax(sz))]=0
    for _ in range(2):          # silhouette pixels must be outline; bled-in fringe pixels go
        s=np.pad(g>0,1);p=np.pad(g,1);n=g.copy()
        for y,x in zip(*np.where(g>0)):
            q=[(p[y,x+1]),(p[y+2,x+1]),(p[y+1,x]),(p[y+1,x+2])]
            if 0 in q and g[y,x]!=1:
                if q.count(1)>=1 and q.count(0)>=2:n[y,x]=0
                elif g[y,x] in(5,6,13,14) or (g[y,x] in(2,3,4)):n[y,x]=1
        g=n
    return g
def rgb2(g,up,w,bg=(120,168,200)):
    hp,bp=pals(w);o=np.zeros(g.shape+(3,),np.uint8);h=np.array([bg]+hp,np.uint8);b=np.array([bg]+bp,np.uint8);o[:up]=h[g[:up]];o[up:]=b[g[up:]];return o
D2={c:i for i,c in enumerate('.0123456789ABCDE')}
def put(g,y,x,s):
    for i,c in enumerate(s):
        if c!='_':g[y,10+x+i]=D2[c]
def faces(g,w):
    if w=='b':
        for y,x,s in((17,18,'10000'),(17,27,'00'),(18,18,'AE006AAAA00E8'),(19,16,'11AEC0BBBBB0CE8B0..'),(20,16,'9ABECCBBBBBCCEBA0..'),(21,16,'9BBECCBBBBBCCEBA0..'),(22,16,'9BBBBBBBABBBBBB90'),(23,18,'BBBBBBBBBBBB'),(24,20,'BBB999BBBA')):put(g,y,x,s)
    else:
        for y,x,s in((22,26,'0000'),(23,18,'1E003AAB00EEB'),(24,18,'1E00ABBB0CEEA'),(25,18,'1EC0BBBB0CEEA'),(26,19,'BCCBBBBCCEBA'),(27,19,'BBBBBBBBBBBA'),(28,19,'BBBBBABBBBBA'),(29,20,'BBBBABBBBB'),(30,21,'BB999BBBA')):put(g,y,x,s)
    return g
if __name__=='__main__':
    W_=Image.new('RGB',(1000,790),(120,168,200));ch='.0123456789ABCDE'
    for i,w in enumerate('bg'):
        g,up=vote(w,3.75);g=faces(tidy(g),w);np.save(w+'t.npy',g);print(w,up,g.shape);W_.paste(Image.fromarray(rgb2(g,up,w)).resize((448,g.shape[0]*7),0),(i*500,0))
        a=9 if w=='b' else 13
        print('   '+''.join(str(x//10) for x in range(10,60)));print('   '+''.join(str(x%10) for x in range(10,60)))
        for y in range(a,up+3):print('%2d '%y+''.join(ch[v] for v in g[y,10:60]))
    W_.save('/tmp/fr/ta.png')
    s=Image.fromarray(np.uint8(SRC));Z=Image.new('RGB',(1300,600));Z.paste(s.crop((155,85,285,155)).resize((1300//2,350),0),(0,0));Z.paste(s.crop((140,500,300,590)).resize((640,360),0),(655,0));Z.save('/tmp/fr/ey.png')
