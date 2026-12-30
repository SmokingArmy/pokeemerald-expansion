"""The faces, pixel by pixel: same eye, same glasses, same mouth in every pose"""
import quant as q,numpy as np,pickle
from PIL import Image
q.BOY[12]=q.GIRL[12]=(168,96,72)
ch=q.ch;Q=[q.conv(i,o) for i,o in enumerate(q.O)]
def row(g,y,x,s):
    for i,c in enumerate(s):
        if c!=' ':g[y,x+i]=ch.index(c)
def mouth(g,y,lim,n=2):
    sk=np.nonzero(np.isin(g[y,:lim],(12,13,14)))[0];e=sk.max();g[y,e-n+1:e+1]=12
for i in(2,7):g=Q[i];g[g==5]=13                       # no ball in the hand here, only a smear
# boy, front
g=Q[0]
row(g,18,14,'####a22a#####');row(g,19,14,'2W#W3333W#W2');row(g,20,14,'2WxW3333WxW2');row(g,21,13,'23333333333332');row(g,22,16,'33311333')
# boy, from behind
for i,x,y in((1,26,22),(2,34,22),(3,37,22),(4,28,21)):
    g=Q[i];row(g,y-1,x-1,'#####');row(g,y,x-1,'2W##3#');row(g,y+1,x-1,'2W#x3#');row(g,y+2,x-1,'2Wxy3#');row(g,y+3,x-1,'33333');mouth(g,y+6,x+7)
# girl, front
g=Q[5]
row(g,17,27,'22');g[18,20:30][g[18,20:30]==12]=13
row(g,19,20,'xxxxx2xxxxx#');row(g,20,20,'xW#WxxxW#Wx#');row(g,21,20,'xWaWx3xWaWx#');row(g,22,20,'3xxx333xxx3#');row(g,23,20,'#2333333332#');row(g,24,22,'2311332')
for i,x,y in((6,34,22),(7,35,22),(8,42,22),(9,32,22)):
    g=Q[i];row(g,y,x,'xxxxx#')
    for k,e in((1,'xW##x#'),(2,'xW#ax#'),(3,'xWWax#')):row(g,y+k,x,e)
    row(g,y+4,x-1,'33xxx3#' if x+6<g.shape[1] else '33xxx3')
    for yy in range(y,y+5):
        for xx in range(x+6,min(x+9,g.shape[1])):
            if g[yy,xx] in(9,10,11):g[yy,xx]=0
    mouth(g,y+7,x+7)
g=Q[9];z=g[31:40,14:31];z[np.isin(z,(9,10,11))&(np.arange(31,40)[:,None]<=33+(np.arange(14,31)[None]-14)//2+1)]-=7      # her hood is gray in every pose
HOOD=[24,30,30,29,28,26,32,32,32,30]
for i,g in enumerate(Q):
    yy,xx=np.mgrid[:g.shape[0],:g.shape[1]];j=(yy>=HOOD[i])&np.isin(g,(2,3,4))
    if i==5:j&=~((xx<15)&(yy<29))
    g[j]+=4
def show(path,s=6):
    W=Image.new('RGB',(5*66*s,2*68*s),tuple(int(v) for v in q.BG))
    for i,g in enumerate(Q):
        p=np.array(q.BOY if i<5 else q.GIRL,np.uint8);p[0]=q.BG;im=Image.fromarray(p[g]).resize((g.shape[1]*s,g.shape[0]*s),0);W.paste(im,(i%5*66*s+6,(i//5+1)*68*s-6-im.height))
    W.save(path)
if __name__=='__main__':
    show('/tmp/fr/f7.png');pickle.dump((Q,q.BOY,q.GIRL),open('final.pkl','wb'));W=Image.new('RGB',(2000,860),(60,60,60))
    for i,(k,b) in enumerate(((0,(7,8,33,30)),(1,(12,8,40,32)),(5,(14,8,40,30)),(6,(20,12,48,36)),(2,(20,8,48,32)),(3,(23,8,51,32)),(4,(14,8,42,32)),(9,(18,12,46,36)))):
        p=np.array(q.BOY if k<5 else q.GIRL,np.uint8);p[0]=q.BG;g=Q[k][b[1]:b[3],b[0]:b[2]];W.paste(Image.fromarray(p[g]).resize((g.shape[1]*17,g.shape[0]*17),0),(i%4*500,i//4*430))
    W.save('/tmp/fr/fz.png')
    # ---- into the game
    R='/home/claude/repo/graphics/trainers/';Q[5]=np.delete(Q[5],46,0)
    for k,n,pal in((0,'brendan',q.BOY),(5,'may',q.GIRL)):
        f=np.zeros((64,64),np.uint8);g=Q[k];h,w=g.shape;x=(64-w)//2+2;f[64-h:,x:x+w]=g;b=np.zeros((256,64),np.uint8)
        for j in range(1,5):
            g=Q[k+j];h,w=g.shape;z=np.nonzero(np.isin(g[:14],(2,3,4)))[1];x=max(0,min(64-w,int(round(27-(z.min()+z.max())/2))));b[j*64-h:j*64,x:x+w]=g
        for a,p in((f,'front_pics/'),(b,'back_pics/')):i=Image.fromarray(a,'P');i.putpalette([int(v) for c in pal for v in c]);i.save(R+p+n+'.png',bits=4)
        open(R+'palettes/'+n+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in pal))
