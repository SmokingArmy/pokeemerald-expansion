# sleeve stripes and sneakers on the heroes' real walking pictures (all poses); hair, faces and poses untouched
import numpy as np,subprocess,io,sys
from PIL import Image
from scipy import ndimage as nd
D='graphics/object_events/pics/people/multiverse_test/multiverse_';PP='/home/claude/repo/graphics/object_events/palettes/multiverse_'
SK=[(216,160,120),(248,208,184),(184,120,80)];CL=[(56,72,88),(80,88,96),(88,96,104),(104,112,120),(120,128,136),(32,40,48)]
TR={'male':[(24,88,112),(16,136,152),(40,208,224)],'female':[(120,24,88),(208,56,160),(248,88,200)]};WH=(232,232,224)
def git(p):return subprocess.run(['git','-C','/home/claude/repo','show','HEAD:'+p],capture_output=True).stdout
def dress(g,ix,s,shoes=True,arms=True):
    f=lambda C:[ix[c] for c in C if c in ix]
    sk=f(SK);cl=f(CL);tr=f(TR[s]);o=g.copy();W=g.shape[1];cx=W//2
    ys=np.argwhere(g>0)
    if not len(ys):return o
    bot=ys[:,0].max()
    if arms:
        l,n=nd.label(np.isin(g,sk),np.ones((3,3)))
        for i in range(1,n+1):
            q=np.argwhere(l==i)
            if len(q)>8 or q[:,0].mean()<bot-9.5:continue                  # face or ear
            y=q[:,0].min();x=int(round(q[q[:,0]==y][:,1].mean()));d=1 if x<cx else -1;k=0
            for t in range(1,5):
                for dx in (0,d,-d,2*d):
                    X=x+dx
                    if y-t>=bot-11 and 0<=X<W and g[y-t,X] in cl and k<3:o[y-t,X]=tr[-1] if k<2 else tr[1];x=X;k+=1;break
                else:
                    if k:break
    if shoes:
        T=np.isin(g,tr);T[:bot-4]=False
        for x in range(W):
            c=np.where(T[:,x])[0]
            if len(c)>=2:o[c[-1],x]=ix.get(WH,g[c[-1],x]);o[c[0],x]=tr[-1]
            elif len(c)==1:o[c[0],x]=tr[-1]
    return o
F=[('normal',1,1),('machbike',0,1),('surfing',1,1),('fieldmove',1,1),('fishing',1,1),('jet',1,1)]
if __name__=='__main__':
    R=[]
    for s in('male','female'):
        for f,sh,ar in F:
            im=Image.open(io.BytesIO(git(D+f'{s}_{f}.png')));a=np.array(im)
            q=[tuple(map(int,l.split())) for l in open(PP+f'{s}_{"surfing" if f=="jet" else f}.pal').read().split('\n')[3:19]];ix={c:i for i,c in enumerate(q) if i}
            b=a.copy()
            for k in range(a.shape[1]//32):b[:,k*32:k*32+32]=dress(a[:,k*32:k*32+32],ix,s,sh,ar)
            if s=='female' and f=='normal':          # run up, second step: the first one mirrored (the old one had grey hair edges)
                m=b[:,14*32:15*32][:,::-1];b[:,15*32:16*32]=m
            z=Image.fromarray(b,'P');z.putpalette(im.getpalette());z.save('/home/claude/repo/'+D+f'{s}_{f}.png',bits=4)
            Q=np.array(q,np.uint8);Q[0]=(200,224,192)
            for t in(a,b):
                r=Q[t%16]
                for k in range(0,min(18,a.shape[1]//32),9):w=np.full((32,288,3),160,np.uint8);v=r[:32,k*32:k*32+288];w[:,:v.shape[1]]=v;R.append((f,w))
    N=[w for f,w in R if f=='normal'];O=[w for f,w in R if f!='normal']
    Image.fromarray(np.concatenate(N)).resize((288*6,32*len(N)*6),0).save('/tmp/z1.png');Image.fromarray(np.concatenate(O)).resize((288*4,32*len(O)*4),0).save('/tmp/z2.png')
