from art import *;import fin
A,W=pickle.load(open('art.pkl','rb'))
V={'A  Deep sea':dict(ink=(16,16,40),b=(48,56,120),bh=(88,104,184),bl=(32,36,84),g=(232,88,120),gl=(176,48,96),w=(255,208,192),wl=(248,160,152),wd=(224,112,120),wo=(136,40,80),e=(255,240,160)),
'B  Eclipse':dict(ink=(16,12,28),b=(56,48,80),bh=(104,88,136),bl=(36,30,56),g=(240,112,40),gl=(176,64,32),w=(255,240,184),wl=(255,200,96),wd=(232,144,48),wo=(136,64,16),e=(136,240,255)),
'C  Tide':dict(ink=(8,16,40),b=(32,64,128),bh=(64,120,192),bl=(20,40,88),g=(56,184,216),gl=(32,120,168),w=(224,248,255),wl=(152,224,248),wd=(96,176,224),wo=(24,80,136),e=(255,216,96))}
if __name__=='__main__':
    from PIL import ImageFont,ImageDraw
    I=Image.new('RGB',(1240,3*330),(26,24,40));d=ImageDraw.Draw(I);F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
    for k,(n,c) in enumerate(V.items()):
        p=[GREEN]+[C5(c[q]) for q in CAN[1]];d.rounded_rectangle((10,k*330+6,1230,k*330+324),14,fill=(150,190,140));d.text((26,k*330+12),n,font=F,fill=(20,20,40));x=20
        for s in range(3):
            for j in(0,2):
                a=A[1,s][j];q=np.array([tuple(v)+(255,) for v in p],np.uint8);q[0]=0;m=Image.fromarray(q[a]).resize((256,256),0);w=[150,190,250][s];bb=m.getbbox();m=m.crop(bb);I.paste(m,(x,k*330+310-m.height),m);x+=m.width+18
    I.save('/tmp/fr/rift.png')
