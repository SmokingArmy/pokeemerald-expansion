from ow import *
def put(p,x0,y0,rows,fl=False):
    for j,r in enumerate(rows):
        r=r[::-1] if fl else r
        for i,ch in enumerate(r):
            if ch!='.' and 0<=x0+i<p.shape[1]:p[y0+j,x0+i]=int(ch,16)
ORB=["....1111......","...199881.111.","..19aa99811de1","..1aa7a98811e1",".119a777981ee1","1de17f7981ee1.","1ee9a7998ee1..","17eee88eee1...",".1177eee11....","...11111......"]
def battle(b):
    p=sprite(front(12,False,b,True))
    if not b:
        q=p[11:18,17:24];q[np.isin(q,(11,12,14))]=3
        put(p,18,12,[".cbb.","cb3bb","cbebb","cb3bb",".bbb."])
        put(p,13,17,["114333333333331113","111333333333111e13","1e1113333311eeee13","1ee7113311ee71ee13",".1e711331ee711ed33",".1dd133331ddeed333","..1133333333113222"])
        q=p[40:51,21:31];q[np.isin(q,(11,12))]=3;put(p,24,43,[".cb.","c33b","c33b","c33b",".bb."]);put(p,17,34,["99a99","9c7c9","97f79","8c7c8"])
    p[15:29,46:64]=0;put(p,45,16,ORB);put(p,47,25,["111981",".18a81",".19a81"]);put(p,46,28,[".19981"])
    for y in range(1,63):
        for x in range(1,63):
            if p[y,x] and (p[y-1:y+2,x-1:x+2]>0).sum()<=2:p[y,x]=0
    return p[:,::-1] if b else p
MINI=["..111.....",".19a81.11.","19a7a811e1","1e7f7a1ee1","1ee9a1ee1.",".1eeeee1..","..11111..."]
def ow(a,kind,st):
    p=render(a);b=1 if st else 0
    if kind=='d':p[17:29-b,36:]=0;put(p,35,21-b,MINI)
    if kind=='l':p[17:28-b,35:]=0;put(p,34,20-b,MINI)
    if kind=='u':
        q=p[15:32,:17];q[np.isin(q,(13,14,7))]=1;p[17:29-b,:11]=0;put(p,3,21-b,MINI,True)
    g=(28,27)[kind=='l']-b;sl=slice(0,11) if kind=='u' else slice(36,48)
    for y in(g,g+1):p[y,sl]=np.where(p[g+2,sl]>0,p[g+2,sl],p[y,sl])
    q=p.copy()
    for y in range(46):   # soften one pixel ear tips
        for x in range(1,47):
            if p[y,x]==1 and y<16 and (p[max(y-1,0):y+2,x-1:x+2]>0).sum()<=3 and (y==0 or p[y-1,x]==0) and p[y,x-1]==0 and p[y,x+1]==0:q[y,x]=0
    return q
def icon(step):
    A=down(0);n=next(i for i,(g,c) in enumerate(A.L) if False) if 0 else None
    B=down(1 if step else 0);L=[]
    lo=blob
    H=Art(10)
    # tail and orb, short legs, then mane and head from the walking sprite
    f=ow(down(0),'d',0);o=np.zeros((48,48),np.uint8)
    leg=render(down(1))if step else f
    o[4:]=0
    t=np.zeros_like(f);put(t,36,23,["11981","11981","11981","119a1","119a1","11981","1981.","981..","11..."])
    b=np.zeros_like(o);b[29:37,16:32]=leg[(39 if not step else 38):(47 if not step else 46),16:32]
    o=t;b2=b;o=np.where(b2>0,b2,o)
    h=f.copy();h[31:]=0;h[29:31,:16]=0;h[29:31,33:]=0;h[17:,35:]=0;o=np.where(h>0,h,o);put(o,33,17,MINI)
    o[36]=np.where(o[36]>0,1,0)
    ys,xs=np.where(o>0);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];print('icon',o.shape);return o
def text(t,z,col=(255,255,255)):
    from PIL import ImageFont
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',11);w=int(F.getlength(t))+2;I=Image.new('1',(w,13),0);ImageDraw.Draw(I).text((1,0),t,font=F,fill=1);a=np.array(I);ys,xs=np.where(a);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    return Image.fromarray((a*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0)
def bar(W,cx,cy,t,z,pad=10,deco=False):
    m=text(t,z);w,h=m.width+pad*2*z,m.height+7*z;w-=w%z;h-=h%z;D=ImageDraw.Draw(W);x,y=cx-w//2,cy-h//2
    for i,c in ((0,(38,14,82)),(1,(84,28,150))):
        for k in range(3):
            q=(2-k)*z;D.rectangle((x+q+i*z,y+k*z+i*z,x+w-1-q-i*z,y+h-1-k*z-i*z),fill=c)
    W.paste((255,255,255),(cx-m.width//2,cy-m.height//2),m)
    if deco:
        s=pixel(star_im(),16);
def star_im():return np.zeros((16,16),np.uint8)
def place(W,p,z,cx,by,shadow=True):
    ys,xs=np.where(p>0);p=p[ys.min():ys.max()+1,xs.min():xs.max()+1];im=img(p,z);M=Image.fromarray(((p>0)*255).astype(np.uint8)).resize(im.size,0);W.paste(im,(cx-im.width//2,by-im.height),M)
WH=(255,255,255)
if __name__=='__main__':
    O='/mnt/user-data/outputs/';B=[battle(0),battle(1)];F=[ow(a,k,q) for a,k,q in((down(0),'d',0),(down(1),'d',1),(down(0,True),'u',0),(down(1,True),'u',1),(left(0),'l',0),(left(1),'l',1))];IC=[icon(0),icon(1)]
    np.save('battle.npy',np.array(B))
    W=Image.new('RGB',(1200,1200),WH);D=ImageDraw.Draw(W);D.ellipse((330,1080,900,1130),fill=(196,192,208));a=front().draw(3510,3375,3.375,0,0);im=smooth(a,3);k=Image.fromarray(((a>0)*255).astype(np.uint8)).resize(im.size,Image.LANCZOS);W.paste(im,(20,10),k);W.save(O+'Omnexion_1_Artwork.png')
    W=Image.new('RGB',(1600,1040),WH);bar(W,800,70,'OMNEXION - BATTLE',7);bar(W,430,180,'FRONT',5);bar(W,1170,180,'BACK',5)
    for i in(0,1):place(W,B[i],12,(430,1170)[i],1000)
    W.save(O+'Omnexion_2_Battle.png')
    W=Image.new('RGB',(1800,1240),WH);bar(W,900,65,'OMNEXION - OVERWORLD',7)
    for i,t in enumerate(('DOWN IDLE','DOWN STEP','UP IDLE','UP STEP','LEFT IDLE','LEFT STEP')):x,y=(300+(i%3)*600,170+(i//3)*540);bar(W,x,y,t,4);place(W,F[i],10,x,y+480)
    W.save(O+'Omnexion_3_Overworld.png')
    W=Image.new('RGB',(1300,760),WH);bar(W,650,65,'OMNEXION - PARTY ICON',7);D=ImageDraw.Draw(W);D.rectangle((60,130,1240,720),outline=(84,28,150),width=6);D.line((650,130,650,720),fill=(84,28,150),width=6)
    for i in(0,1):bar(W,(355,945)[i],190,('IDLE','STEP')[i],5);place(W,IC[i],13,(355,945)[i],690)
    W.save(O+'Omnexion_4_Party_Icon.png')
    S=Image.new('RGB',(2000,1900),(90,90,90))
    for f,(x,y),w in(('1_Artwork',(0,0),800),('2_Battle',(810,0),1190),('3_Overworld',(0,810),1200),('4_Party_Icon',(1210,810),790)):
        i=Image.open(O+f'Omnexion_{f}.png');S.paste(i.resize((w,i.height*w//i.width),Image.LANCZOS),(x,y))
    S.save('/tmp/fr/all.png')
