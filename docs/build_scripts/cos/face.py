from lib import *
import pickle
def put(a,x0,y0,rows,mir=False):
    for j,r in enumerate(rows):
        for i,c in enumerate(r[::-1] if mir else r):
            if c!='.' and 0<=y0+j<a.shape[0] and 0<=x0+i<a.shape[1]:a[y0+j,x0+i]=int(c,16)
def wipe(a,x0,y0,x1,y1,also=()):
    q=a[y0:y1,x0:x1];q[np.isin(q,(8,9,10)+tuple(also))]=3
R4=[".a9.","a339","9339",".99."];R5=[".a99.","a3339","93339",".999."];R5t=[".a99.","a3339","a3339","93339",".999."]
EL=["11..","a911","97a1",".99."];ES=[".11","17a",".99"]
RB=["..a9.",".a339","a3339","a3339","9339.",".99.."];EB=["...11","..1a9","1a7a9",".a99."];GEM=["..9..",".979.","97a99",".999.","..8.."]
RI=[".a9.","a339","a339","9339",".99."];EI=["..1",".1a","a79",".99"]
def shift(a,b,H):   # where head of a sits in b
    best=None
    for dy in range(-4,5):
        for dx in range(-7,8):
            s=0
            for y in range(H):
                for x in range(a.shape[1]):
                    if a[y,x] and 0<=y+dy<b.shape[0] and 0<=x+dx<b.shape[1]:s+=(a[y,x]==b[y+dy,x+dx])+.3*(b[y+dy,x+dx]>0)
            if best is None or s>best[0]:best=(s,dx,dy)
    return best[1:]
D=[((7,6,R4),(3,10),(11,10)),((10,6,R5),(7,10),(14,10)),((12,9,R5t),(9,13),(16,13))]
L=[((2,6),(3,11)),((2,6),(3,10)),((2,8),(4,13))]
def faces(R):
    for s in range(3):
        o=[a.copy() for a in R[s]['ow']]
        for t in(0,1):
            dx,dy=(0,0) if t==0 else shift(R[s]['ow'][0],R[s]['ow'][1],16);a=o[t];(rx,ry,P),l,r=D[s];wipe(a,max(l[0]-1+dx,0),max(ry-2+dy,0),r[0]+5+dx,l[1]+4+dy)
            put(a,rx+dx,ry+dy,P);put(a,l[0]+dx,l[1]+dy,EL);put(a,r[0]+dx,r[1]+dy,EL,True);print(s,t,dx,dy)
            dx,dy=(0,0) if t==0 else shift(R[s]['ow'][4],R[s]['ow'][5],16);a=o[4+t];r,e=L[s];wipe(a,1+dx,r[1]-1+dy,7+dx,e[1]+4+dy)
            q=a[e[1]+dy-1:e[1]+3+dy,e[0]+dx-1:e[0]+dx+3];q[np.isin(q,(5,6,7))]=3
            put(a,r[0]+dx,r[1]+dy,["a9","a3","93","99"] if s<2 else [".9","a3","a3","93",".9"]);put(a,e[0]+dx,e[1]+dy,ES);print(' ',dx,dy)
        R[s]['ow']=o;f=R[s]['front']
        if s:
            x,y=((9,8),(15,10))[s-1];ex,ey=((14,12),(19,13))[s-1];wipe(f,x-1,y-1,ex+6,ey+5);put(f,x,y,RB);put(f,ex,ey,EB);gx,gy=((11,21),(17,25))[s-1];wipe(f,gx-1,gy-1,gx+6,gy+6);q=f[gy-1:gy+6,gx-1:gx+6];q[q==3]=6;put(f,gx,gy,GEM)
        for t in(0,1):
            a=R[s]['icon'][t];dx,dy=(0,0) if t==0 else shift(R[s]['icon'][0],a,12);x,y=((3,5),(6,5),(7,5))[s];ex,ey=((7,9),(10,8),(11,9))[s];wipe(a,max(x-1+dx,0),max(y-1+dy,0),ex+4+dx,ey+4+dy);put(a,x+dx,y+dy,RI);put(a,ex+dx,ey+dy,EI);print('  i',dx,dy)
    return R
if __name__=='__main__':
    R=faces(pickle.load(open('r.pkl','rb')));pickle.dump(R,open('f.pkl','wb'));W=Image.new('RGB',(1950,1330),(120,176,120))
    for s in range(3):
        x=0
        W.paste(img(R[s]['front'],7),(0,s*440))
        for i,a in enumerate(R[s]['ow']):W.paste(img(a,7 if 0 else 6),(450+(i%4)*240 if i<4 else 450+(i-4)*240,s*440+(i//4)*0+(0 if i<4 else 200 if s==0 else 220 if s==1 else 0))) if s<2 else W.paste(img(a,5),(450+i*195,s*440))
        for i,a in enumerate(R[s]['icon']):W.paste(img(a,6),(1450+i*230,s*440+230))
    W.save('/tmp/fr/c4.png')
