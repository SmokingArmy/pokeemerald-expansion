# every tile you can stand on: picture, picture with over-the-player pixels in pink, id, count, behaviour sides
import sys;args=sys.argv[1:];sys.argv=['x']
exec(open('/home/claude/w/walk.py').read().split("if __name__=='__main__'")[0])
def over(m,i):
    i=int(i);t=m.P if i<512 else m.S;k=i%512;o=np.zeros((16,16),bool)
    ty=(int(t.attr[k])>>12)&15
    for q,v in enumerate(t.meta[k*12:k*12+12]):
        if q<8:continue
        v=int(v);ti=v&1023;T=m.P.tiles if ti<512 else m.S.tiles;ti%=512
        if ti>=len(T):continue
        c=T[ti];c=c[:,::-1] if v&1024 else c;c=c[::-1] if v&2048 else c
        y,x=(q%4)//2*8,(q%4)%2*8;o[y:y+8,x:x+8]|=c>0
    return o
for grp in args:
    U_={};ms=grp.split(',')
    for n in ms:
        d,b,el,seen,bl=solve(n);m=Map(J[n]['layout'])
        for x,y in seen:U_.setdefault(int(d[y,x])&1023,[b[y,x],0,(n,x,y)])[1]+=1
    K=sorted(U_);C=16;rows=-(-len(K)//C);W=Image.new('RGB',(C*98,rows*66),(30,30,30));g=ImageDraw.Draw(W)
    for k,i in enumerate(K):
        X,Y=k%C*98,k//C*66;a=m.metat(i).copy();W.paste(Image.fromarray(a).resize((48,48),0),(X,Y+12));a[over(m,i)]=(255,0,255);W.paste(Image.fromarray(a).resize((48,48),0),(X+48,Y+12))
        g.text((X+1,Y),f'{i} x{U_[i][1]} '+(sides(U_[i][0]) or ('' if U_[i][0]=='MB_NORMAL' else U_[i][0][3:9])),fill=(255,255,0))
    W.save(f'/tmp/fr/u_{ms[0]}.png');print(ms,len(K),W.size)
