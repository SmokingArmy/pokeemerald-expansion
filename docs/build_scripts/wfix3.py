import sys;sys.argv=['x']
exec(open('/home/claude/w/walk.py').read().split("if __name__=='__main__'")[0])
FX={'Route101':[40,43],'DrescoCity':[458],'NebulaneBase':[510],'OldaleTown':[514]}
for n,I in FX.items():
    d,b,el,seen,bl=solve(n);l=LAY[J[n]['layout']];d=d.copy();k=[]
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            i=int(d[y,x])&1023
            if i in I and (x,y) not in seen and any((x+a,y+c) in seen for a,c in D.values()):d[y,x]=i|0x3000;k.append((x,y))
    d.astype('<u2').tofile(R+l['blockdata_filepath']);print(n,k)
