"""Rift Runner: one glowing crack down the middle of the back, the same in all four frames; the belt keeps its colour in the throw"""
import pickle,numpy as np
from PIL import Image
CR=["....m...","...mcm..","...cwm..","..mcc...",".mcwm...","..mcwcm.","....mwcm","...mcwm.","...cwm..","mm.cc...",".cmwc...","..mcm...","...cm...","...m...."]
V=dict(m=10,c=11,w=15)
AT=dict(male=[(23,40),(31,41),(27,41),(15,41)],female=[(28,42),(31,41),(27,41),(17,41)])   # left, top of the drawing in each frame
BELT=dict(male=[None,lambda x,y:y>=58,lambda x,y:(y>=58)&(x<34)|(y>=62),lambda x,y:(y>=58)&(x>=12)],female=[None,lambda x,y:y>=56,lambda x,y:(y>=56)&(x<35)|(y>=61),lambda x,y:(y>=56)&(x>=11)])
def run(b):
    Y,X=np.mgrid[0:64,0:64]
    for g in AT:
        f,k,p=b['rift',g];out=[]
        for i,a in enumerate(k):
            a=np.array(a).copy();old=(a==11)&(Y>=40 if i or g=='female' else Y>=40)&(X>=18 if i<3 else X>=14)&(Y<54);a[old]=7
            x0,y0=AT[g][i];cloth=np.isin(a,(6,7,8))
            for r,l in enumerate(CR):
                for c,h in enumerate(l):
                    if h!='.' and cloth[y0+r,x0+c]:a[y0+r,x0+c]=V[h]
            if BELT[g][i] is not None:
                m=BELT[g][i](X,Y);s=a.copy();a[m&np.isin(s,(7,8))]=3;a[m&(s==6)]=2
            out.append(a)
        b['rift',g]=(f,out,p)
if __name__=='__main__':
    b=pickle.load(open('/home/claude/w/outfits/battle.pkl','rb'));run(b);pickle.dump(b,open('/home/claude/w/outfits/battle.pkl','wb'))
    W=Image.new('RGB',(1924,964))
    for r,g in enumerate(AT):
        f,k,p=b['rift',g]
        for c,a in enumerate(k):W.paste(Image.fromarray(np.where((a>0)[...,None],np.array(p)[a],(120,168,200)).astype(np.uint8)).resize((480,480),0),(c*481,r*482))
    W.save('/tmp/m.png')
