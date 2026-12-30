from hx import show,edge,sh,poly,bez
from cc import *
OUT,H1,H2,H3,R,C1,C2,C3,T1,T2,T3,S0,S1,S2,W=range(1,16)
BOY=[(0,255,0),(16,0,0),(40,32,48),(72,48,64),(104,72,88),(216,56,64),(40,44,56),(60,66,80),(88,92,108),(24,88,112),(16,136,152),(40,208,224),(120,64,64),(216,160,120),(248,208,184),(240,240,248)]
GIRL=list(BOY);GIRL[9]=(112,24,72);GIRL[10]=(200,32,104);GIRL[11]=(248,104,168)
def cls(layer,c):
    r,g,b=c;s=r+g+b
    if s==0 or c==(16,16,16):return OUT
    if layer=='hair':return H1 if s<140 else H2 if s<206 else H3
    if layer in('hood','jean'):
        if c in((57,74,74),(16,56,64)):return T1
        if c in((57,115,115),(24,88,96)):return T1 if c==(24,88,96) else T2
        if c in((72,149,135),(56,144,128)):return T3 if layer=='hood' and c==(72,149,135) else T2
        if layer=='jean' and b-r>25:return {(49,57,82):T1,(74,90,156):T2,(98,139,213):T3}.get(c,W)
        if c==(40,40,48):return C1
        if s<200:return C2
        if s<270:return C3
        if layer=='hood':return T2 if s<450 else T3
        return C3 if s<450 else W   # zip line in the accent colour, white kept for the tab
    if c==(222,90,57) or c==(222,82,90):return R
    if c==(156,41,49):return S0
    if c==(80,24,24):return S0
    if (r-b)>10 and s<330:return S0
    if c==(189,123,98):return S0
    if c in((222,164,123),(216,160,120)):return S1
    if c in((255,213,189),(248,208,184)):return S2
    if s>540:return W
    if b>r+20:return T1
    return C1 if s<150 else C2
def build(k):
    fn,ls=LAY[k];kinds=['base','hood','hair'] if len(ls)==3 else ['base','jean','hood','hair']
    out=None
    for kd,l in zip(kinds,ls):
        X=fn(l);X=X if isinstance(X,list) else [X]
        if out is None:out=[np.zeros(x.shape[:2],int) for x in X];H=[np.zeros(x.shape[:2],bool) for x in X]
        for i,x in enumerate(X):
            for y,xx in zip(*np.where(x[...,3]>0)):
                out[i][y,xx]=cls(kd,tuple(x[y,xx,:3].tolist()));H[i][y,xx]=kd=='hair'
    return out,H
