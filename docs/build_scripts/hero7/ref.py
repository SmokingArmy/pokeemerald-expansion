"""Third pass: new front faces with room for eyes, nose and mouth; one side face for her; thin lines"""
import io,contextlib
src=open('face.py').read().split("if __name__=='__main__'")[0]
with contextlib.redirect_stdout(io.StringIO()):exec(src)
from scipy import ndimage as nd
KEEP=[np.zeros(g.shape,bool) for g in Q]
def cells(i,y,x,s):
    g=Q[i]
    for k,c in enumerate(s):
        if c!=' ':g[y,x+k]=ch.index(c);KEEP[i][y,x+k]=c=='#'
# ---- boy, front
for y,x,s in((14,18,'bbbbaa'),(15,17,'bbbaabb'),(16,12,'aabaabbabaabaaab'),(17,12,'aba2aaba22aaabaa'),(18,12,'aa2###2a2###2aa'),
  (19,12,'#23##W333##W32#'),(20,12,'#23#xW333#xW32#'),(21,12,'#12xyW333xyW21#'),(22,12,' #2333323333 2#'.replace(' 2#','2# ')),(23,13,' #23331133321#'.replace('21#','2# ')),(24,14,' 1233333 21'.replace(' 21','21 '))):
    cells(0,y,x,s)
# ---- girl, front
for y,x,s in((16,18,'bbcbbabbcbba'),(17,17,'babaa2abb2aaaba'),(18,17,'aa2yyy2a2yyy2aa'),(19,17,'a2y##Wyyy##Wy2a'),(20,17,'a2y#aWy3y#aWy2a'),(21,17,'a1yaaWy3yaaWy1a'),(22,17,'aa2xxx323xxx2aa'),(23,18,'a2333333333 2a'.replace(' 2a','2a ')),(24,19,'1233113321'),(25,20,'12333321')):
    cells(5,y,x,s)
# ---- her side face: the first pose is the good one, the others take it over
E={1:(26,22),2:(34,22),3:(37,22),4:(28,21),6:(34,22),7:(35,22),8:(42,22),9:(32,22)}
x0,y0=E[6]
g=Q[6];g[24,x0+1:x0+4]=(15,1,2);g[25,x0+1:x0+4]=(15,2,2)
patch=np.pad(g,((0,0),(0,8)))[y0:y0+10,x0-1:x0+9].copy()
for i in(7,8,9):
    x,y=E[i];g=np.pad(Q[i],((0,0),(0,4)));n=8 if i==9 else 10;g[y:y+n,x-1:x+9]=patch[:n]
    # what stuck out beyond the new outline goes
    while not g[:,-1].any():g=g[:,:-1]
    Q[i]=g;KEEP[i]=np.zeros(g.shape,bool)
for i,(x,y) in E.items():KEEP[i][y-1:y+4,x-1:x+7]=True
KEEP[0][17:23,14:26]|=Q[0][17:23,14:26]==1;KEEP[5][18:23,18:32]|=Q[5][18:23,18:32]==1
# ---- thin lines: black only as one line around the figure, dark shades inside
for L in(q.BOY,q.GIRL):L[2]=L[6]=(40,32,48);L[3]=L[7]=(72,60,76);L[4]=L[8]=(120,100,120)
from skimage.morphology import skeletonize
DK=[]
for g in Q:                                            # flat areas: the two dark grays become one
    g[g==2]=3;g[g==6]=7
for i,g in enumerate(Q):
    p=np.pad(g,1);bg=p==0;edge=np.zeros_like(bg)
    for a_,b_ in((1,0),(-1,0),(0,1),(0,-1)):edge|=np.roll(np.roll(bg,a_,0),b_,1)
    edge=edge[1:-1,1:-1];edge[-1]|=False;blk=(g==1)&~edge&~KEEP[i];out=g.copy();todo=blk.copy()
    nb=lambda m:np.roll(m,1,0)|np.roll(m,-1,0)|np.roll(m,1,1)|np.roll(m,-1,1)
    col=(g>1);second=blk&nb(edge&(g==1))&nb(col);core=blk&~second;sk=skeletonize(core);deep=nd.distance_transform_cdt(np.pad(core,1),'taxicab')[1:-1,1:-1]>2;line=sk|deep;fill=blk&~line
    while todo.any():                                  # nearest colour decides which dark shade
        done=False;nx=out.copy();left=todo.copy()
        for y,x in np.argwhere(todo):
            n=[int(out[yy,xx]) for yy in range(max(0,y-1),min(g.shape[0],y+2)) for xx in range(max(0,x-1),min(g.shape[1],x+2)) if (yy,xx)!=(y,x) and out[yy,xx]>1 and not todo[yy,xx]]
            if not n:continue
            grp=[2 if v<=4 else 6 if v in(6,7,8,9,10,11,15) else 12 if v>=12 else 0 for v in n];
            c=max(set(grp),key=grp.count)
            if c==12 and (2 in grp or 6 in grp) and y<HOOD[i]+2:c=2 if y<HOOD[i] else 6
            nx[y,x]=(c+1 if c and fill[y,x] else c) or 1;left[y,x]=False;done=True
        out,todo=nx,left
        if not done:break
    g[:]=out
    l,n=nd.label(g==0)
    for k in range(1,n+1):                             # pinholes
        m=l==k
        if m.sum()<=4 and not (m[0].any() or m[-1].any() or m[:,0].any() or m[:,-1].any()):g[m]=7
if __name__=='__main__':
    def dump(i,y0,y1,x0,x1):
        g=Q[i];print(i,g.shape);print('    '+''.join(str(x%10) for x in range(x0,x1)));[print('%2d  '%y+''.join(ch[v] for v in g[y,x0:min(x1,g.shape[1])])) for y in range(y0,y1)]
    def zoom(L,path,s=17):
        W=Image.new('RGB',(500*len(L),430),(60,60,60))
        for n,(k,b) in enumerate(L):p=np.array(q.BOY if k<5 else q.GIRL,np.uint8);p[0]=q.BG;g=Q[k][b[1]:b[3],b[0]:b[2]];W.paste(Image.fromarray(p[g]).resize((g.shape[1]*s,g.shape[0]*s),0),(n*500,0))
        W.save(path)
    zoom(((0,(5,4,33,29)),(5,(12,5,39,30))),'/tmp/fr/r1.png')
    zoom(((6,(18,10,46,35)),(7,(18,10,46,35)),(8,(26,10,54,35)),(9,(16,10,44,35))),'/tmp/fr/r2.png');show('/tmp/fr/f8.png')
    zoom(((0,(5,4,33,29)),(5,(12,5,39,30))),'/tmp/fr/r1.png')
    R='/home/claude/repo/graphics/trainers/';Q[5]=np.delete(Q[5],46,0)
    for k,n,pal in((0,'brendan',q.BOY),(5,'may',q.GIRL)):
        f=np.zeros((64,64),np.uint8);g=Q[k];h,w=g.shape;x=(64-w)//2+2;f[64-h:,x:x+w]=g;b=np.zeros((256,64),np.uint8)
        for j in range(1,5):
            g=Q[k+j];h,w=g.shape;z=np.nonzero(np.isin(g[:14],(2,3,4)))[1];x=max(0,min(64-w,int(round(27-(z.min()+z.max())/2))));b[j*64-h:j*64,x:x+w]=g
        for a,p in((f,'front_pics/'),(b,'back_pics/')):i=Image.fromarray(a,'P');i.putpalette([int(v) for c in pal for v in c]);i.save(R+p+n+'.png',bits=4)
        open(R+'palettes/'+n+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in pal))
