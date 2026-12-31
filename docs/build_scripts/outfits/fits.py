"""The five costumes (designs by AllSmoke with ChatGPT), on our two heroes, in every pose.
Standing pictures are the designs row by row; all other poses put the same clothes on the hero's own frames."""
import numpy as np,sys
from PIL import Image
src=open('/home/claude/repo/docs/build_scripts/nexus_cape.py').read();exec(src[:src.index("def paint(")])
BASEP={g:PAL[g][:10]+[(168,48,48) if g=='male' else (144,112,128),(232,232,224)] for g in PAL}
for g in PAL:BASEP[g][2:4]=[(112,80,120),(80,56,88)]          # the hair as it is in the game
BASEP['female'][10]=(144,112,152)
Z={'casual':{'male':[(80,80,92),(232,224,200),(104,136,152),(60,84,104)],'female':[(184,136,176),(144,88,128),(104,136,152),(60,84,104)]},
'agent':[(66,66,82),(152,64,208),(96,40,136),(48,60,76)],'frost':[(240,220,192),(196,168,148),(160,184,204),(80,104,136)],
'star':[(48,52,66),(240,192,88),(172,124,56),(68,74,88)],'rift':[(120,80,96),(96,60,72),(44,52,64),(84,92,104)]}
PALS={(n,g):BASEP[g]+(Z[n][g] if isinstance(Z[n],dict) else Z[n]) for n in Z for g in PAL}
FEET={'male':["...KnnKKKKKnnK...","....KK.....KK...."],'female':["....KnnKKKnnK....",".....KK...KK....."]}
SF=["...KnnnKK...","....KKKK...."]
C={'casual':dict(a=12,d=(4,13),w=(13,11),j=14,i=15,sl=(12,(4,13)),cuff=None,pn=(14,15)),
'agent':dict(a=12,d=4,v=13,u=14,p=15,sl=(12,4),cuff=13,pn=(15,4)),
'frost':dict(f=12,F=13,b=14,B=15,d=4,sl=(14,15),cuff=None,pn=(4,4)),
'star':dict(a=12,g=13,G=14,p=15,d=4,sl=(12,4),cuff=13,pn=(15,4)),
'rift':dict(a=12,b=13,p=14,q=15,sl=(12,13),cuff=None,pn=(14,4))}
COM=dict(K=1,n=7,s=8,t=9,L=5,M=6,N=7,W=11);COM['4']=4
H1="...K_________K..."
D={('casual','F'):[H1,H1,"..KaaK_____KaaK..",".KaadaKwwwKadaaK.",".KadKaawwwaaKdaK.","KssKaadwwwdaaKssK","KttKaadwwwdaaKttK",".KKKddKiiiKddKKK.","...KjjjiiijjjK..."],
('casual','B'):[H1,"....K44___44K....","..KaaKKKKKKKaaK..",".KaadaaaaaaadaaK.",".KadKaaaaaaaKdaK.","KssKaaaaaaaaaKssK","KttKaaaaaaaaaKttK",".KKKdddddddddKKK.","...KjjjjijjjjK..."],
('casual','S'):["___________.",".________K..","..____KdaK..","..KwKaaaaK..","..KwKaddaaK.","..KwKadKaaK.","..KiKssKdaK.","..KiKttKKK..","..KjjjjiK..."],
('agent','F'):["...K__daaad__K...","...K_ddaaadd_K...","..KaaKdddddKaaK..",".KaavvKdddKvvaaK.",".KaaavvdddvvaaaK.","KvvKaavdddvaaKvvK","KssKaaadddaaaKssK",".KKKddKpppKddKKK.","...KppppKppppK..."],
('agent','B'):[H1,"....K44___44K....","..KaaKKKKKKKaaK..",".KaadaaavaaadaaK.",".KadKaaavaaaKdaK.","KvvKaaaavaaaaKvvK","KssKaaaavaaaaKssK",".KKKddddvddddKKK.","...KppppKppppK..."],
('agent','S'):["dd_________.",".aaaaad__K..","..ddddKdaK..","..KvKaaaaK..","..KvvadaaaK.","..KavKvvKaK.","..KaaKssKaK.","..KdpKttKK..","..KppppdK..."],
('frost','F'):[H1,H1,".KfffM_____MfffK.",".KfffFMNNNMFfffK.",".KbbKFBbKMNFKbbK.","KbbKBbbKBMNbBKbbK","KssKBbbKBMNbBKssK",".KKKBBBKBLMBBKKK.","...KddddKddddK..."],
('frost','B'):[H1,"....K44___44K....","..KMMMMMMMMMMMK..",".KffMMMMMMMNNffK.",".KFfffffffFNNfFK.","KbbKbbbbbbKMMKbbK","KssKBBbbbbBBBKssK",".KKKBBBBBBBBBKKK.","...KddddKddddK..."],
('frost','S'):["___________.",".________K..","..__MfffffK.","..KNNMfffFK.","..KNMKbbBBK.","..KNMKbbKBBK","..KNMKssKBBK","..KKBKttKBK.","..KdddddK..."],
('star','F'):[H1,H1,"..KagK_____KgaK..",".KaadgKdddKgdaaK.",".KaaaagdddgaagaK.","KggKaagdddgagKggK","KssKaagpgpgaaKssK",".KKKggKpppKggKKK.","...KppppKppppK..."],
('star','B'):[H1,"....K44___44K....","..KggKKKKKKKggK..",".KaadaaaaagadaaK.",".KaaKaaagaaaKaaK.","KggKaagaaaaaaKggK","KssKaaaaaaaaaKssK",".KKKggggKggggKKK.","...KppppKppppK..."],
('star','S'):["___________.",".________K..","..____KggK..","..KgKaaaaK..","..KgKadaaK..","..KgaKggKaK.","..KgaKssKaK.","..KggKttKgK.","..KppppdK..."],
('rift','F'):[H1+"....",H1+"....","..KaMN_____NMKMMKK....",".KaabMNNNNNMbKMNNNK...",".KabaKMLLLMKNaKKKNNK..","KssKaaKpppKNaKssKKK...","KttKabKpppNbaKttK.....",".KKaabKqpqKbaaKK......","..KaabKqKqKbaaK......."],
('rift','B'):[H1,"....K44___44K....","..KMMMMMMMMMMMKKK.....",".KaaMMNNNNNMMKMNNK....",".KabaLLLLLLNaKKNNNK...","KssKaaaabNNaaKssKKK...","KttKaaaabNaaaKttK.....",".KKaaabaKabaaaKK......","..KaaabKqKbaaaK......."],
('rift','S'):["___________.",".________K..","..___MMMMMKKK.....","..KMNNMMNNNMMKK...","..KMLLaaKKNNNNK...","..KNabaaaKKKKK....","..KNaKssKaK.......","..KpaKttKaK.......","..KpqKaabaK......."]}
RF={'F':["..KKKnnKKKnnKKK..",".....KK...KK....."],'S':["...KnnnKaK..","....KKKKK..."]}
for k,l in D.items():
    w=12 if k[1]=='S' else 17
    for r in l:
        if len(r)!=w and k[0]!='rift':print('len',k,r,len(r))
def grid(n,g,v):
    """rows 19..29 as numbers; -1 keep the hero's own pixel, 0 empty"""
    x0=10 if v=='S' else 7;o=np.zeros((32,32),int);rows=list(D[n,v])
    ft=RF['S' if v=='S' else 'F'] if n=='rift' else SF if v=='S' else FEET[g]
    if n=='star':ft=[ft[0].replace('nn','gn',1) if v=='S' else ft[0].replace('Knn','Kng').replace('nnK','gnK'),ft[1]]
    c=dict(COM);c.update({k:(q[g=='female'] if isinstance(q,tuple) else q) for k,q in C[n].items() if k not in('sl','cuff','pn')});c['_']=-1;c['.']=0
    for y,r in enumerate(rows+list(ft)):
        for x,q in enumerate(r):o[19+y,x0+x]=c[q]
    if g=='female' and v=='B':          # her hair falls over the collar
        o[19:21]=-1
        if n in('frost','rift'):pass
        o[21,9:22]=[1,4,4,4,4,3,3,3,4,4,4,4,1]
        if n=='rift':o[21,22:]=0
    if g=='female' and v=='F':          # pink strands beside the face
        o[19,9:11]=[6,5];o[19,20:22]=[5,6];o[19,8]=o[19,22]=1
        if o[20,9]==0:o[20,9]=o[20,21]=1
    return o
def pick(q,g):return q[g=='female'] if isinstance(q,tuple) else q
def near(P,rgb,no=()):
    d=((np.array(P[1:16])-rgb)**2).sum(1).astype(float)
    for i in no:d[i-1]=1e9
    return int(d.argmin())+1
X=np.arange(32)[None]+np.zeros((32,1),int);Y=np.arange(32)[:,None]+np.zeros((1,32),int)
def frame(n,g,k,i,f,T):
    v=VIEW[k][i];P=PALS[n,g];dx,dy=headoff(T[v],f);G=shift(grid(n,g,v)+1,dx,dy)-1   # empty rows come in as -1 = keep
    G[Y<19+dy]=-1
    st=4 if n=='frost' else near(P,(56,72,88),(2,3,10));red=10 if g=='male' else 5;keep=f.copy();keep[f==12]=4 if False else st;keep[(f==12)&(Y<20+dy)]=4;keep[f==13]=red
    if g=='male':keep[f==10]=near(P,(104,114,124),(2,3,10))
    if k=='machbike':keep[f==13]=4
    o=np.where(Y<19+dy,keep,0);feet=np.nonzero(f.any(1))[0][-1]
    if (k,i) in(('normal',0),('normal',1),('normal',2)):
        return np.where(G==-1,keep,G)
    s1,s2=(pick(q,g) for q in C[n]['sl']);p1,p2=C[n]['pn'];cu=C[n]['cuff']
    c=15+dx;skin=np.isin(f,(8,9))
    bike=k=='machbike';hip=min(feet-3,25+dy)
    if bike:hip=min(23+dy,feet-6)
    if k=='jet':hip=feet-2
    B=Y>=19+dy
    # his own body, in the new cloth
    m=B&(f>0)
    q=keep.copy()
    up=m&(Y<=hip)&~skin&(f!=1)
    q[up&np.isin(f,(6,7,12,11,10))]=s1;q[up&np.isin(f,(4,5,13))]=s2
    if bike and v=='S':
        w=up&((X<12+dx)|(X>19+dx)|(Y>22+dy));q[w]=keep[w]
    lo=m&(Y>hip)&~skin&(f!=1)
    if not bike and k!='jet':
        ft=Y>=feet-(2 if k!='fishing' else 2)
        q[lo&np.isin(f,(12,10))]=p1;q[lo&(f==4)]=p2
        q[lo&~ft&np.isin(f,(5,6,7,11))]=p1
        if n=='star':q[lo&ft&(f==11)]=13
    face=np.zeros((32,32),bool)
    kp=(G==-1)&(Y>=19+dy)&(Y<=21+dy)
    pods=np.zeros((32,32),bool)
    if k=='jet':pods=((X<=8+dx)|(X>=22+dx))&(Y>=19) if v!='S' else (X>=21+dx)&(Y>=20);q[pods]=keep[pods]
    o[m]=q[m];o[kp]=keep[kp]
    # the costume itself, wherever his body is
    x0,x1=((12,20) if v=='S' else (10,20));lim=min(hip+(1 if n=='rift' and not bike else 0),feet-3)
    H=G.copy();H[np.isin(H,(8,9))]=s1
    if v!='S' and lim<26+dy and not bike and k!='jet' and 26+dy<32:H[lim]=np.where(np.isin(H[26+dy],(-1,0)),H[lim],H[26+dy])   # short bodies still show the trousers
    if v!='S':
        z=(X>=x0+dx)&(X<=x1+dx)
    else:z=(X>=10+dx)&(X<=x1+1+dx)
    rod=np.zeros((32,32),bool)
    if k=='fishing':
        rod=(((X<9+dx)|(X>21+dx)) if v!='S' else ((X<12+dx)|(X>21+dx)))&~skin&(Y>=0)
        o[rod]=keep[rod]
        if v=='F' and i>=10:
            r=(Y>feet-5)&(X>=14+dx)&(X<=17+dx)&np.isin(f,(1,4,12));rod|=r;o[r]=keep[r]
    u=B&(Y<=lim)&z&(H>0)&(f>0)&~skin&~rod&~pods
    if v=='S':u&=~((H==1)&(f!=1)&(X>13+dx)&(X<20+dx))       # inner arm lines move with the arm
    o[u]=H[u]
    j=B&(Y<=21+dy)&(G==0)&~skin&~pods&~rod&(k!='fieldmove');o[j&~((f==1)&(k=='fishing'))]=0
    j=B&(Y<=21+dy)&(G==1)&(f>=0)&~skin&~pods&~rod;o[j]=1
    if n=='agent' and v!='B':           # the mask
        j=B&(Y<=20+dy)&(G>0)&(G!=1)&((X>=c-4)&(X<=c+4) if v=='F' else (X<=16+dx))&(f>0)&~(rod&~skin);o[j]=G[j]
        if v=='F':j=(Y==21+dy)&(X>=c-2)&(X<=c+2)&(f>0);o[j]=4
        else:j=(Y==21+dy)&(X>=12+dx)&(X<=15+dx)&np.isin(f,(2,8,9));o[j]=4
    # cuffs
    if cu and k!='fishing':
        for x in range(32):
            ys=np.nonzero(skin[:,x]&(Y[:,x]>=(23 if v=='S' else 22)+dy))[0]
            if len(ys) and ys[0]>0 and not (v=='S' and skin[ys[0]-1:ys[0],x].any()) and (abs(x-c)>=5 or v=='S') and o[ys[0]-1,x] in(s1,s2):o[ys[0]-1,x]=cu
    # the scarf in the wind
    if n=='rift':
        e=(G>0)&((X>=(21 if v=='F' else 19 if v=='B' else 20)+dx))&(Y>=21+dy)&(Y<=24+dy)
        if v!='S':e&=~((X<=(23 if v=='F' or (X>21+dx).all() else 21)+dx)&(Y>=23+dy))
        sw=[0,0,0,0,-1,-1,0,0,-1,0,0,0,0,-1,-1,0,0,-1][i%18] if k=='normal' else i%2*-1 if k in('machbike','surfing','jet') else 0
        a=np.where(e,G,0);a=shift(a,0,sw);a&=0xff;o[(a>0)&(~skin)]=a[(a>0)&~skin]
    # nothing may stand without an outline
    ed=(o==0)&edge((o>1)&(Y>=21+dy)&(Y<=lim+1));
    return o
if __name__=='__main__':
    out={}
    for g in PAL:
        N=load(g,'normal');T={}
        for i,v in enumerate('FBS'):
            t=N[i].copy();t[19:]=0
            if v!='B':t[18][(t[18]!=8)&(t[18]!=9)&(t[18]!=10)]=0
            if g=='female' and v=='B':t[19]=np.where(np.isin(N[i][19],(2,3,5,6)),N[i][19],0)
            T[v]=t
        for n in Z:
            for k in VIEW:out[n,g,k]=[frame(n,g,k,i,f,T) for i,f in enumerate(load(g,k))]
    import pickle;pickle.dump((out,PALS),open('/home/claude/w/outfits/out.pkl','wb'))
    a=[q for q in sys.argv[1:]]
    if a:
        z=6;show=a[0].split(',');gs=a[1].split(',') if len(a)>1 else ['male','female'];rows=[]
        for n in show:
            for g in gs:
                for l in((('normal',0,18),),(('machbike',0,9),('fieldmove',0,5)),(('fishing',0,12),('jet',0,6))):
                    fr=[f for k,s,e in l for f in out[n,g,k][s:e]]
                    p=np.array(PALS[n,g]);p[0]=(110,165,105);c=np.full((32,18*32,3),(80,120,80),np.uint8);A=p[np.concatenate(fr,1)];c[:,:A.shape[1]]=A;rows.append(c)
        W=np.concatenate(rows).astype(np.uint8)
        W=np.concatenate([np.concatenate([r[:,:288],r[:,288:]]) for r in rows]) if len(a)>2 else W
        z=1900//W.shape[1];Image.fromarray(W.astype(np.uint8)).resize((W.shape[1]*z,W.shape[0]*z),0).save('/tmp/fr/d.png')
