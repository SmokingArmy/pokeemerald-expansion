from a2 import *
def edge(o,flame):
    p=np.pad(o,1);out=(p[:-2,1:-1]==0)|(p[2:,1:-1]==0)|(p[1:-1,:-2]==0)|(p[1:-1,2:]==0)
    o=o.copy();o[(o>0)&out&~flame]=I('ink');return o
def flood_flame(o,x0,y1):
    m=np.zeros(o.shape,bool);m[:y1,x0:]=True;return m&np.isin(o,[I('r'),I('o'),I('rl')])
def d3():
    P=[(1095,30),(1500,30),(1500,100),(1400,128),(1407,194),(1335,285),(1262,275),(1250,262),(1180,262),(1110,275),(1072,252),(1072,212),(1095,190)]
    a=bighead(con,P,(1215,262),1.17,(1070,30,1500,290))
    k,l,c=classes(a);b=np.isin(l,[i for i in range(1,l.max()+1) if c[i]>60 and not(np.argwhere(l==i).mean(0)[0]<460 and c[i]<700)])
    ys,xs=np.where(~b[:,885:]);o,F=cells(k,b,(885,ys.min(),1754,ys.max()+1),64,64,.40)
    return o
if __name__=='__main__':
    o=d3();fl=flood_flame(o,49,45);o=edge(o,fl);np.save('d3e.npy',o)
    s=finish(o,fl);z=line(s,0,None)
    show([o,z],'/tmp/fr/t3.png',12);print(z.shape)
