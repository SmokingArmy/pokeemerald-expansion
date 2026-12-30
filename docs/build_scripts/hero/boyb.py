from hx import *
S=np.array(Image.open('wb.png'));S=[S[:,64*k:64*k+64].copy() for k in range(5)]
HAIR=(4,5,6)
# locate frame-0 head in the others
def headoff(k):
    A=S[0][3:20,17:51];best=None
    for dy in range(-3,10):
        for dx in range(-18,18):
            B=np.zeros_like(A)
            for y in range(17):
                for x in range(34):
                    Y,X=3+y+dy,17+x+dx
                    if 0<=Y<64 and 0<=X<64:B[y,x]=S[k][Y,X]
            n=((A==B)&(A>0)).sum()
            if best is None or n>best[0]:best=(n,dx,dy)
    return best
OFF=[headoff(k)[1:] for k in range(5)]
print([headoff(k) for k in range(5)],(S[0][3:20,17:51]>0).sum())
def recolor(k):
    f=S[k];g=np.zeros((64,64),int)
    L={1:S2,2:S1,3:S0,4:H3,5:H2,6:H2,7:C2,8:C1,9:T3,10:T2,11:T2,12:T3,13:T1,14:H1,15:OUT}
    for a,b in L.items():g[f==a]=b
    dx,dy=OFF[k]
    # hands: bare skin instead of gloves (13,14 away from the collar/head)
    return f,g
if __name__=='__main__':
    show([recolor(k)[1] for k in range(5)],'/tmp/fr/c0.png',6)
