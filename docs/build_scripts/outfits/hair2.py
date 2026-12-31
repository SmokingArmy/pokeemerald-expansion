import numpy as np,pickle
from PIL import Image,ImageDraw,ImageFont
from hair import N,P
R=pickle.load(open('hair.pkl','rb'))
CUT=[45,52,48,47,55,50,46,53]
def put(r,body=N,x0=20,x1=50):
    """hair and head from the picture, body from the game, legs shortened so that he fits"""
    r=r.copy();r[:,:x0]=0;r[:,x1:]=0;H=r[:12+17]
    for k,v in {6:2,7:3,8:4,15:4,12:13,5:4}.items():H[H==k]=v       # only hair colours up here
    top=np.nonzero(H.any(1))[0][0]-12;over=max(0,-top)
    face=np.zeros((64,64),bool);o=np.vstack([np.zeros((12,64),int),body]).copy()
    # keep his own face: only what is not skin or eyes changes above the chin
    Y,X=np.mgrid[-12:64,0:64];skin=np.zeros((76,64),bool);skin[12:]=np.isin(body,(12,13,14,15,1))&(np.mgrid[0:64,0:64][0]>=9)
    inner=(Y>=10)&(X>=31)&(X<=42)
    h=(Y<12)|((Y<16)&((X<30)|(X>44)))
    h&=~inner
    o[(Y<13)&~inner&(X>=20)&(X<50)]=0
    o[h&(X>=20)&(X<50)]=np.where(H.shape and True,0,0) if 0 else 0
    q=np.vstack([H,np.zeros((76-H.shape[0],64),int)])
    m=h&(X>=20)&(X<50);o[m]=q[m]
    b0=np.vstack([np.zeros((12,64),int),body]);hole=(o==0)&(Y>=9)&(Y<17)&(X>=27)&(X<=44)&(b0>0);o[hole]=b0[hole]
    e=(np.isin(b0,(15,))&(Y>=10)&(Y<=13)&(X>=28)&(X<=43));o[e]=b0[e]
    o=o[12-over:]
    c=[v+over for v in CUT[:over]]
    return np.delete(o,c,0) if over else o
def choose(body):return put(R[4],body)
if __name__=='__main__':
    bat=pickle.load(open('battle.pkl','rb'));F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
    L=[('Training Suit',choose(N),P)]+[(t,choose(bat[n,'male'][0]),np.array(bat[n,'male'][2])) for n,t in(('casual','Everyday'),('frost','Frost Nova'),('rift','Rift Runner'),('agent','Dark Agent'),('star','Star Walker'))]
    W=Image.new('RGB',(3*600+20,2*640+10),(18,20,36));d=ImageDraw.Draw(W)
    for k,(t,a,p) in enumerate(L):
        p=np.array(p).copy();p[0]=(110,165,105);W.paste(Image.fromarray(p[a].astype(np.uint8)).resize((576,576),0),(20+k%3*600,50+k//3*640));d.text((20+k%3*600,12+k//3*640),t,font=F(26),fill=(255,255,255))
    W.save('/mnt/user-data/outputs/Boy_New_Hair.png')
