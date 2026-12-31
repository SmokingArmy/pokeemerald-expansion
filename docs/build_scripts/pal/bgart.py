"""battle backgrounds of the palace: each room's own wall and floor"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w']
import numpy as np
from PIL import Image
import arenas,env
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
WW,HH=512,112;Y,X=np.mgrid[0:HH,0:WW];x=X%256
def pads(a,cs):
    for cx,cy,rx,ry in((176,73,62,11),(62,108,72,15)):
        for o in(-WW,0,WW):
            for k,c in((0,3),(1,0),(3,1)):a[np.hypot((X-cx-o)/(rx-k*1.8),(Y-cy)/(ry-k*.8))<1]=cs[c]
            q=np.hypot((X-cx-o)/(rx-5),(Y-cy)/(ry-2.4))<1;a[q&((Y-cy)%5==0)]=cs[2];a[q&((X+((Y-cy)//5%2)*8)%16==0)]=cs[2]
for m in('stone','dojo','books','stage','garden'):
    z=np.load('/home/claude/w/pal/wall_%s.npz'%m);W,f,w,t=z['wall'],z['f'],z['w'],z['t'];a=np.zeros((HH,WW,3),np.uint8)
    a[:14]=w[4] if m!='garden' else C('88d0f0');a[14:62]=W[:,8:264][:,x[0]]
    if m=='garden':a[:14]=W[4][8:264][x[0]];a[:14][(X[:14]%32<2)]=w[0];a[(Y==6)]=w[0];a[Y==7]=w[3]
    elif m=='stage':
        s=9+4*np.abs(np.sin(X/16.*np.pi*.5));q=Y<s;a[(Y<14)]=w[2];a[(Y<14)&(X%8<2)]=w[3];a[q]=t[1];a[q&(Y<3)]=t[0];a[(Y>=s)&(Y<s+1.5)]=t[3]
    elif m=='dojo':a[(Y<14)&(X%64<6)]=w[2];a[(Y>=3)&(Y<7)]=w[3];a[Y==7]=w[4];a[Y==3]=w[2]
    elif m=='stone':
        a[:14]=C('88c8e8');a[(Y<14)&(Y>6+3*np.sin(X*2*np.pi/64)+2*np.sin(X*2*np.pi/25.6))]=w[1];e=(Y<14)&(np.abs(Y-7-3*np.sin(X*2*np.pi/64)-2*np.sin(X*2*np.pi/25.6))<.7);a[e]=w[0]
    else:a[(Y<14)&((X+Y)%16<1)]=w[2];a[Y==12]=t[1];a[Y==13]=t[3]
    a[(Y>=62)&(Y<64)]=w[4];a[Y>=64]=f[1]
    if m in('dojo','stage'):
        for i,y in enumerate((67,71,76,82,89,97,106)):a[Y==y]=f[2]
        for i,(y0,y1) in enumerate(((64,67),(68,71),(72,76),(77,82),(83,89),(90,97),(98,106),(107,112))):a[(Y>=y0)&(Y<y1)&((X+i*37)%64==0)]=f[3]
    elif m=='books':
        z_=(x-128)/(1+(Y-60)*.045);v=np.log(np.maximum(Y-58,1))*9;c=((np.floor((z_+240)/11)+np.floor(v))%2==0)&(Y>=64);a[(Y>=64)]=f[2];a[c]=f[3]
    else:
        q=np.random.RandomState(4)
        for _ in range(170):y=q.randint(66,111);x0=q.randint(0,256);n=2+(y-64)//14;a[y,[(x0+k)%256 for k in range(n)]]=f[2];a[y,[(x0+k)%256+256 for k in range(n)]]=f[2]
        for _ in range(60):y=q.randint(66,111);x0=q.randint(0,256);a[y,x0]=a[y,x0+256]=f[0]
    c={'stone':(f[0],f[0]*0+C('e0b880'),f[2],f[3]),'dojo':(C('d84840'),C('c8d090'),C('a8b870'),C('501820')),'books':(t[1],f[2],f[1],f[4]),'stage':(t[1],C('e8b078'),f[1],f[4]),'garden':(C('c8a070'),C('f0dcb0'),C('d8b888'),C('886040'))}[m];pads(a,[c[0],c[1],c[2],c[3]])
    arenas.save(a,'pal_'+m,extra={})
o=Image.new('RGB',(1440,680))
for i,n in enumerate(('stone','dojo','books','stage','garden')):o.paste(Image.fromarray(env.rd('pal_'+n)[:112,:240]).resize((480,224),0),(i%3*480,i//3*230))
o.save('/tmp/fr/c.png')
