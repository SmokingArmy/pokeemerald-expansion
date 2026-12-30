# finds rails in the tile pictures and every open edge that crosses one
import sys;args=sys.argv[1:];sys.argv=['x']
exec(open('/home/claude/w/tiles_used.py').read().split("for grp in args")[0].replace("args=sys.argv[1:];",""))
WOOD={'EvermereOutdoors':{116:'W',118:'E',604:'W',606:'E',612:'W',614:'E',620:'W',622:'E',450:'W'},'BellinOutdoors':{186:'W',188:'E'}}
def rail(m,i):
    t=m.P.name[9:]
    if t in WOOD:return WOOD[t].get(i,'')
    if t not in('NebulaneBase','GalaxyRoute','CorruptedWorld'):return ''
    a=m.metat(i).astype(int);o=over(m,i);r=''
    bars=(a.min(2)>150)
    dark=lambda c:(a[:,c].sum(1)<190)
    if bars.sum()>60 and bars[:,4:12].any():     # metal stairs and bridges
        rowsb=bars.any(1).sum()
        if dark(1).all() and not bars[:,0:2].any() and rowsb<14:r+='W'
        if dark(14).all() and not bars[:,14:].any() and rowsb<14:r+='E'
    if o[11:].sum()>30 and not o[:9].any():r+='S'
    if not o.any() and (a[11:,2:14].sum(2)<230).sum()>25 and (a[:9].sum(2)>200).sum()>100 and i<1000 and not r:r+='S?'
    return r
if __name__=='__main__':
    for n in args:
        d,b,el,seen,bl=solve(n);m=Map(J[n]['layout']);R_={};c=[]
        for x,y in seen:
            i=int(d[y,x])&1023
            if i not in R_:R_[i]=rail(m,i)
            for k in R_[i].replace('?',''):
                X,Y=x+D[k][0],y+D[k][1]
                if (X,Y) in seen and (x,y,k) not in bl:c.append((x,y,k,i,int(d[Y,X])&1023))
        print(n,{i:v for i,v in R_.items() if v});print('   CROSS',sorted(c))
