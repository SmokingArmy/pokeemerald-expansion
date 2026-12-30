from fin2 import *
from done import holes
def big(w,p):
    bx,pal=(FB,BOY) if w=='b' else (FG,GIRL)
    k=classify(bx,pal);H=k.shape[0]
    kk=k[:int(H*.36)]                       # phase chosen for the head
    z=best(kk,[p]);g,_=sample(k,z[1],z[2],z[3],int(k.shape[1]/p)+3,int(H/p)+3)
    a=np.argwhere(g>0);return g[a[:,0].min():a[:,0].max()+1,a[:,1].min():a[:,1].max()+1],z[0]
if __name__=='__main__':
    im=Image.fromarray(np.uint8(SRC));W_=Image.new('RGB',(1900,1000),(120,168,200))
    x=0
    for w,bx in(('b',FB),('g',FG)):
        W_.paste(im.crop(bx).resize(((bx[2]-bx[0])*2,(bx[3]-bx[1])*2)),(x,0));x+=430
        for p in(4.65,5.0):
            g,pu=big(w,p);print(w,p,round(pu,3),g.shape);W_.paste(Image.fromarray(np.array(BOY if w=='b' else GIRL,np.uint8)[g]).resize((g.shape[1]*6,g.shape[0]*6),0),(x,p>4.7 and 0 or 500)) if p>4.7 else W_.paste(Image.fromarray(np.array(BOY if w=='b' else GIRL,np.uint8)[g]).resize((g.shape[1]*6,g.shape[0]*6),0),(x+250,0))
        x+=510
    W_.save('/tmp/fr/f2.png')
