from paint import *
KEEP={1,2,3,4,5,6,8,9,10,12,13,16,17,18,20,21,24,25,26,56,57,210,319,639}
def make():
    t=Map('LAYOUT_LITTLEROOT_TOWN');W,H=t.w,t.h;p=Paint(W,H,t.d);z=np.zeros((H,W),bool)
    TR=trees_in(t);TR=[q for q in TR if not(6<=q[0]<=52 and (q[1]<=9 or q in((22,10),(26,10))))]
    TR+=[(x,0) for x in list(range(10,25,2))+list(range(34,52,2))]+[(x,2) for x in list(range(9,26,2))+list(range(33,52,2))]+[(x,4) for x in list(range(16,26,2))+list(range(34,52,2))]+[(x,6) for x in range(35,52,2)]+[(x,8) for x in range(36,52,2)]+[(x,9) for x in range(16,27,2)]
    TR+=[(7,1)]
    p.tree(*TR)
    z[0:11,6:53]=1;z[0:10,28:31]=1;z[49:55,:]=1;z[0:3,0:6]=1;z[0:10,52:55]=1
    for x,y in((4,45),(4,46),(4,47),(4,48),(53,10),(52,10),(4,3),(5,3),(46,48),(52,47),(52,48)):z[y,x]=1
    for y in range(H):
        for x in range(W):
            i=int(t.d[y,x])&1023
            if y>=11 and i in KEEP or (y>=40 and i in KEEP):p.put(x,y,i,int(t.d[y,x])>>10&3)
    m=np.zeros((H,W),bool);m[0:14,28:31]=1;p.path(m)
    for y in range(10,14):
        for x in(28,29,30):z[y,x]=0
    p.grass([(x,y) for y,a,b in((6,17,26),(7,15,24),(8,13,16)) for x in range(a,b+1)])
    for x,y,i in((12,4,4),(13,5,6),(6,4,3),(7,8,5),(12,8,6),(14,9,3),(9,9,4),(32,8,5),(32,3,3),(27,3,6),(27,5,4),(33,9,6),(31,5,4),(31,3,3)):p.put(x,y,i,0)
    for x,y in((6,3),(14,4),(5,8),(11,9),(31,8),(27,4),(32,5)):p.put(x,y,2,1)
    p.bake(z);return p,t
if __name__=='__main__':
    p,t=make();i=walkpic(p.d);i.crop((0,0,i.width,480)).save('/tmp/fr/tn.png');i.crop((0,1380,i.width,i.height)).save('/tmp/fr/ts.png')
