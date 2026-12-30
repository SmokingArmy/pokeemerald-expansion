from lib import *
def clean(r):
    r=r.copy()
    from scipy.ndimage import label
    nb=lambda y,x:r[max(y-1,0):y+2,max(x-1,0):x+2]
    l,n=label(np.isin(r,(11,12,14,15)),np.ones((3,3)))
    for j in range(1,n+1):     # blue specks in the dark body
        m=l==j
        if m.sum()<9:
            ring=binary_dilation(m)&~m;v=r[ring];
            if (np.isin(v,(1,2,3,4,5))).mean()>.7 and (v==0).mean()<.15:r[m]=2
    l,n=label(np.isin(r,(2,3,4,5)),np.ones((3,3)))
    for j in range(1,n+1):     # body specks in the galaxy
        m=l==j;ring=binary_dilation(m)&~m;v=r[ring];v=v[v>0]
        if m.sum()<16 and len(v) and np.isin(v,(1,11,12,13,14,15)).mean()>.75 and np.isin(v,(11,12,13,14,15)).mean()>.4:r[m]=11
    for v0 in range(2,16):     # lone pixels take the colour around them (stars and eyes stay)
        ys,xs=np.where(r==v0)
        for y,x in zip(ys,xs):
            q=nb(y,x).ravel()
            if (q==v0).sum()==1 and v0 not in(6,7,9,10,13):
                c=np.bincount(q[(q>1)],minlength=16);
                if c.sum()>5:r[y,x]=c.argmax() if c.argmax()!=v0 else r[y,x]
    return r
BB=[[(415,150,545,300),(870,150,1005,300)],[(390,305,590,503),(830,305,1035,503)],[(355,500,625,748),(800,500,1070,748)]]
IB=[[(500,183,640,343),(970,183,1120,343)],[(475,363,670,538),(945,363,1150,538)],[(465,550,675,732),(935,550,1155,732)]]
BH=(40,50,60);OH=(26,32,40);IH=(25,29,32)
def fig(k,box,h=None,s=None,maxw=99):
    c,m=cut(k,box);h=h or int(round(m.shape[0]*s))
    if m.shape[1]*h/m.shape[0]>maxw:h=int(maxw*m.shape[0]/m.shape[1])
    return outline(clean(reduce(c,m,h)))
def crystal(a):
    l,n=label(a>0,np.ones((3,3)));M=np.zeros(a.shape,bool)
    for j in range(1,n+1):
        m=l==j;ys,xs=np.where(m)
        if m.sum()<30 and xs.min()>a.shape[1]*.5 and ys.max()<a.shape[0]*.75:M|=m
    if M.any():
        ys,xs=np.where(M);a=a.copy();a[M]=0;y,x=(ys.min()+ys.max())//2,min((xs.min()+xs.max())//2,a.shape[1]-2)
        for dy,r in enumerate((".1.","1d1","1f1","1e1",".1.")):
            for dx,c in enumerate(r):
                if c!='.' and a[y-2+dy,x-1+dx]==0:a[y-2+dy,x-1+dx]=int(c,16)
    else:print('no crystal')
    return a
CR=(".1.","1d1","1f1","1e1",".1.")
def fixc(a,x,y):
    a=a.copy();q=a[max(y-4,0):y+4,x-2:x+3];q[~np.isin(q,(11,12,13,14))]=0
    for dy,r in enumerate(CR):
        for dx,c in enumerate(r):
            if c!='.' and x-1+dx<a.shape[1]:a[y-2+dy,x-1+dx]=int(c,16)
    return a
def build():
    R={}
    for s in range(3):
        R[s]=dict(front=fig('b',BB[s][0],BH[s],maxw=63),back=fig('b',BB[s][1],BH[s],maxw=63))
        sc=OH[s]/cut('o',(OC[0][0],OR[s][0],OC[0][1],OR[s][1]))[1].shape[0]
        R[s]['ow']=[fig('o',(a,OR[s][0],b,OR[s][1]),s=sc) for a,b in OC]
        if s==2:R[s]['ow']=[crystal(a) for a in R[s]['ow']]
        R[s]['icon']=[fig('i',b,IH[s],maxw=32) for b in IB[s]]
        if s==2:R[s]['icon']=[crystal(a) for a in R[s]['icon']]
    o=R[2]['ow'];o[0]=fixc(o[0],31,17);o[2]=fixc(o[2],30,20);o[5]=fixc(o[5],26,15);i=R[2]['icon'];i[0]=fixc(i[0],27,8);i[1]=fixc(i[1],27,8)
    return R
if __name__=='__main__':
    import pickle;R=build();pickle.dump(R,open('r.pkl','wb'));W=Image.new('RGB',(1950,1500),(120,176,120))
    for s in range(3):
        x=0
        for k in('front','back'):W.paste(img(R[s][k],7),(x,s*440));x+=450
        for i,a in enumerate(R[s]['ow']):W.paste(img(a,5),(900+(i%4)*205,s*440+(i//4)*210));print(s,a.shape,end=' ')
        for i,a in enumerate(R[s]['icon']):W.paste(img(a,5),(1330+i*200,s*440+210));print(a.shape)
    W.save('/tmp/fr/c2.png')
