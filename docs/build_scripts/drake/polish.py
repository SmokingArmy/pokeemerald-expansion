from dump import *
def st(z,y,x,s):
    for i,c in enumerate(s):
        if c!='~':z[y,x+i]=INV[c]
def rim(z,skip=()):
    """light falls from the upper left: top rims of the body catch it"""
    H,W=z.shape;P=np.pad(z,3);t=np.zeros(z.shape,bool)
    for y in range(H):
        for x in range(W):
            if z[y,x]!=I('b') or any(a<=y<b and c<=x<d for a,b,c,d in skip):continue
            Y,X=y+3,x+3
            up=P[Y-1,X]==I('ink') and P[Y-2,X]==0;lf=P[Y,X-1]==I('ink') and P[Y,X-2]==0 and P[Y-1,X]!=I('ink') or (P[Y,X-1]==I('ink') and P[Y,X-2]==0)
            if up or lf:t[y,x]=1
    l,n=label(t,np.ones((3,3)))
    for j in range(1,n+1):
        if (l==j).sum()>=3:z[l==j]=I('bh')
def flame(z,m):
    P=np.pad(z,1);c=edt(np.pad(m&np.isin(z,[I('o'),I('oh')]),1))[1:-1,1:-1]
    for y,x in zip(*np.where(m)):
        dn,rt,up,lf=P[y+2,x+1]==0,P[y+1,x+2]==0,P[y,x+1]==0,P[y+1,x]==0
        if z[y,x] in(I('r'),I('rh'),I('rl')):z[y,x]=I('rl') if (dn or rt) and not lf else I('rh') if up and lf else I('r')
        elif z[y,x]==I('o') and c[y,x]>=2:z[y,x]=I('oh')
def solo(z):                                                  # highlight specks smaller than 2 px go
    for q,b in(('bh','b'),('rh','r'),('oh','o')):
        l,n=label(z==I(q),np.ones((3,3)))
        for j in range(1,n+1):
            if (l==j).sum()<2:z[l==j]=I(b)
def p3():
    z=np.load('z3.npy').copy();m=flood_flame(z,47,46);m[45]=0
    rim(z,[(10,20,12,34)]);flame(z,m)
    st(z,10,14,'lrrl##rrr###BBBB###');st(z,11,14,'lrr#B#rBBBBbbbbbll#')
    st(z,12,13,'lrrrBBbb##Bbb##');st(z,13,13,'lrrBBb##WWBb#')
    st(z,14,13,'lrBb##r#WBbbb##');st(z,15,13,'l#bbb#rW#Bbbbbbb#')
    st(z,16,12,'#BBBbbb##bbbbbbbb#');st(z,17,12,'#b####bbbbbbd###');st(z,18,12,'#bbbbb##dddbbb')
    for y,x,s in((39,8,'C'),(40,8,'C'),(39,11,'C'),(40,11,'C'),(39,14,'#'),
        (40,24,'C#C#C'),(41,24,'C#C#C'),
        (60,6,'CC'),(60,10,'#CC'),(61,11,'C'),(59,33,'#'),(60,33,'#'),(59,36,'b#'),(60,37,'#'),(60,30,'C'),(61,30,'C'),(60,35,'C'),(61,34,'CCC'),(60,39,'C'),(61,40,'C')):st(z,y,x,s)
    solo(z);return z
if __name__=='__main__':
    z=p3();np.save('p3.npy',z);show([z],'/tmp/fr/t4.png',14);show([z],'/tmp/fr/t4s.png',3)
