"""Mugshot clothes: the picture below the chin for every costume, in the hero's own mugshot palette (two or three colours swapped)"""
import numpy as np,sys,pickle
from PIL import Image,ImageDraw
R='/home/claude/repo/graphics/mugshots/'
def rd(f):i=Image.open(R+f+'.png');return np.array(i)
def poly(a,pts,v,out=1):
    m=Image.new('1',(64,64));ImageDraw.Draw(m).polygon(pts,fill=1);m=np.array(m)
    if out is not None:
        p=np.pad(m,1);e=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]);e[63]=0 if 0 else e[63];a[m]=v
        e[63]&=~(p[62+1,1:-1]&p[64,:-2]&p[64,2:]);a[e]=out
    else:a[m]=v
    return m
def line(a,pts,v,w=1,mask=None):
    m=Image.new('1',(64,64));ImageDraw.Draw(m).line(pts,fill=1,width=w);m=np.array(m)
    if mask is not None:m&=mask
    a[m]=v
# colours by name for each hero: K outline, D dark, S/T streak dark/light, W white, G light grey, 1/2 the costume's own two, 3 a third
IDX={'boy':dict(bg=2,K=1,D=3,D2=4,S=10,T=12,W=15,G=14,X=5,Y=6),'girl':dict(bg=6,K=1,D=3,D2=4,S=10,T=12,W=15,G=14,X=2,Y=5)}
OWN={'casual':{'boy':((80,80,92),(52,52,64)),'girl':((184,136,176),(144,88,128))},'agent':{g:((66,66,82),(152,64,208)) for g in IDX},
'frost':{g:((160,184,204),(80,104,136)) for g in IDX},'star':{g:((48,52,66),(240,192,88)) for g in IDX},'rift':{g:((128,88,104),(100,64,76)) for g in IDX}}
NECK={'boy':[(30,46),(47,46),(45,50),(44,54),(43,59),(40,60),(34,55),(30,51)],'girl':[(35,49),(49,49),(47,53),(47,58),(46,60),(43,59),(36,53)]}
def draw(n,g):
    a=rd(g+'_neutral');C=IDX[g];K,D,D2,S,T,W,G,X,Y=(C[k] for k in('K','D','D2','S','T','W','G','X','Y'));o=a.copy()
    y0=47 if g=='boy' else 49
    skin=np.isin(a,(9,11,13)) if g=='boy' else np.isin(a,(11,13))
    keep=np.zeros((64,64),bool);keep[:y0]=1
    YY,XX=np.mgrid[0:64,0:64]
    if g=='boy':keep|=skin&(YY<59);keep|=(YY<=53)&(XX>=26)&(XX<=46)&(a==1)&(YY<53);cx=39
    else:
        keep|=skin&(YY<60);keep|=(YY<=53)&(XX>=33)&(XX<=49)&(a==1)
        bd={49:31,50:30,51:23,52:22,53:22,54:21,55:20,56:18,57:18,58:18}          # her ponytail and the strands beside the face, up to where the hood began
        for y_,x_ in bd.items():keep[y_,:x_]=a[y_,:x_]!=6
        keep|=(XX>=50)&(YY<=51)&~np.isin(a,(5,6,7,10,12));cx=43
    b=np.full((64,64),C['bg'])
    s=cx-39
    # shoulders
    L=[(8+s,64),(12+s,59),(19+s,54),(27+s,50),(48+s,49),(54+s,52),(59+min(s,2),58),(62,64)]
    m=poly(b,L,X)
    sh=lambda c:[(x+s,y) for x,y in c]
    if n=='casual':
        poly(b,sh([(31,50),(45,50),(47,64),(34,64)]),W if g=='girl' else G);line(b,sh([(37,58),(41,61),(44,58)]),G if g=='girl' else D2)
        poly(b,sh([(27,48),(32,50),(38,64),(26,64),(20,55)]),X);poly(b,sh([(49,48),(46,50),(45,64),(54,64),(55,54)]),X)     # collar and open fronts
        line(b,sh([(26,52),(31,63)]),Y,2);line(b,sh([(52,52),(50,63)]),Y,2)
        line(b,sh([(15,60),(18,63)]),Y,1);line(b,sh([(58-s,58),(57-s,63)]),Y,1)
    if n=='agent':
        poly(b,sh([(30,50),(46,50),(47,64),(34,64)]),D)
        poly(b,sh([(26,47),(31,49),(38,64),(27,64),(20,55)]),X);poly(b,sh([(50,47),(46,50),(45,64),(54,64),(56,54)]),X)
        line(b,sh([(28,50),(35,63)]),Y,2);line(b,sh([(49,50),(47,63)]),Y,2)
        line(b,sh([(15,59),(22,56)]),D);line(b,sh([(17,61),(19,63)]),D)
    if n=='frost':
        line(b,sh([(40,58),(40,63)]),K);poly(b,sh([(41,57),(60,57),(61,64),(41,64)]),X,None);b[(b==X)&(XX>54+s)]=Y;b[(b==X)&(YY>61)]=Y;b[~m]=C['bg']
        f=poly(b,sh([(11,57),(15,52),(20,50),(25,47),(31,51),(39,59),(46,52),(51,47),(57,51),(60,57),(55,60),(48,59),(39,63),(29,61),(19,61)]),W)
        for x,y in((14,57),(18,55),(17,59),(22,53),(24,58),(28,56),(30,59),(33,58),(44,59),(48,57),(52,55),(55,57),(57,54),(36,61),(42,61),(26,51),(20,57)):
            if f[min(63,y),x+s]:line(b,[(x+s,y),(x+1+s,y+1)],G)
        poly(b,sh([(26,49),(31,52),(39,57),(46,53),(50,48),(51,52),(47,57),(39,61),(30,57),(25,53)]),S);line(b,sh([(29,53),(38,59),(47,54)]),T,1)
        poly(b,sh([(43,57),(49,56),(51,64),(44,64)]),S);line(b,sh([(46,59),(47,63)]),T,1)
    if n=='star':
        poly(b,sh([(31,50),(45,50),(47,64),(34,64)]),D)
        poly(b,sh([(26,46),(31,49),(37,64),(25,64),(18,55)]),X);poly(b,sh([(50,46),(47,49),(46,64),(55,64),(57,54)]),X)
        line(b,sh([(26,47),(31,50),(36,63)]),Y,1);line(b,sh([(50,47),(47,50),(47,63)]),Y,1);line(b,sh([(27,47),(32,50),(37,63)]),Y,1)
        for x,y in((51,54),(55,57),(52,61)):b[y,x+s]=Y;b[y-1,x+s]=Y;b[y,x+1+s]=Y
        line(b,sh([(51,54),(55,57),(52,61)]),Y,1);line(b,sh([(15,59),(22,56)]),D);line(b,sh([(20,58),(23,63)]),D)
    if n=='rift':
        poly(b,sh([(32,52),(45,52),(46,64),(35,64)]),D)
        poly(b,sh([(26,52),(33,56),(37,64),(25,64),(18,55)]),X);poly(b,sh([(50,50),(47,55),(46,64),(55,64),(56,54)]),X)
        b[(b==X)&(XX>54+s)]=Y;line(b,sh([(15,60),(18,63)]),Y,2);line(b,sh([(30,58),(33,63)]),Y,2)
        line(b,sh([(53,55),(50,58),(53,59),(50,63)]),T,1)
        poly(b,sh([(23,49),(28,48),(34,53),(41,55),(47,52),(50,48),(53,50),(51,56),(43,61),(33,59),(25,55)]),S);line(b,sh([(26,51),(34,56),(42,57),(50,52)]),T,2)
        line(b,sh([(28,55),(35,58),(42,59)]),C['K'],1)
        poly(b,sh([(51,51),(57,49),(63,52),(63,57),(57,55),(51,56)]),S);line(b,sh([(54,53),(58,52),(62,54)]),T,1)
    # face, neck and hair back in front
    o[:]=b;nk=keep.copy()
    if n in('frost','rift'):nk&=(YY<(53 if g=='boy' else 54))|((XX<=30)&(YY<=58)&(g=='girl')&keep)
    o[nk]=a[nk]
    if n=='agent':                                       # the mask: chin and mouth
        lo,hi=(43,53) if g=='boy' else (44,54)
        q=skin&(YY>=lo+(np.abs(XX-(37 if g=='boy' else 42))<3)*0)&(YY<=hi)
        top=(YY==lo)
        o[q]=D;o[q&(YY<=lo+3)&(XX<(38 if g=='boy' else 43))]=X;o[q&top]=X
        o[q&(YY==lo+6)&(np.abs(XX-(37 if g=='boy' else 42))<6)]=X
    return o
if __name__=='__main__':
    pal={g:np.array([int(v) for v in open(R+g+'.pal').read().split()[3:51]]).reshape(16,3) for g in IDX}
    res={};z=5;W_=Image.new('RGB',(6*66*z,2*66*z))
    for r,g in enumerate(IDX):
        for c,n in enumerate((None,'casual','rift','star','frost','agent')):
            p=pal[g].copy();a=rd(g+'_neutral')
            if n:
                a=draw(n,g);p[IDX[g]['X']],p[IDX[g]['Y']]=OWN[n][g];res[n,g]=(a,p)
            W_.paste(Image.fromarray(p[a].astype(np.uint8)).resize((64*z,64*z),0),(c*66*z,r*66*z))
    W_.save('/tmp/fr/d.png');pickle.dump(res,open('/home/claude/w/outfits/mug.pkl','wb'))
