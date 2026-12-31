import sys;sys.path.insert(0,'/home/claude/w');sys.path.insert(0,'/home/claude/emu')
from mapr import *;import world
MM={}
def mp(m):
    if m not in MM:
        l=json.load(open(R+f'data/maps/{m}/map.json'))['layout'];a=Map(l);a.b=np.fromfile(R+a.l['border_filepath'],'<u2').reshape(2,2)&1023;MM[m]=a
    return MM[m]
def tile(m,x,y):
    A=mp(m)
    if 0<=x<A.w and 0<=y<A.h:return A.metat(A.d[y,x]&1023)
    for n in world.load(m)['con']:
        o=n['offset'];q=world.ID[n['map']];N=mp(q);d=n['direction']
        if d=='up' and y<0 and 0<=x-o<N.w:return N.metat(N.d[N.h+y,x-o]&1023)
        if d=='down' and y>=A.h and 0<=x-o<N.w:return N.metat(N.d[y-A.h,x-o]&1023)
        if d=='left' and x<0 and 0<=y-o<N.h:return N.metat(N.d[y-o,N.w+x]&1023)
        if d=='right' and x>=A.w and 0<=y-o<N.h:return N.metat(N.d[y-o,x-A.w]&1023)
    return A.metat(A.b[y%2,x%2])
def view(m,cx,cy,w=22,h=14):return Image.fromarray(np.vstack([np.hstack([tile(m,x,y) for x in range(cx-w//2,cx+w//2)]) for y in range(cy-h//2,cy+h//2)]))
if __name__=='__main__':
    L=[('LittlerootTown',9,0),('LittlerootTown',53,0),('LittlerootTown',6,54),('LittlerootTown',49,54),('Route101',36,48),('EvermereLakeside',6,0),('EvermereLakeside',38,0),('EvermereLakeside',5,37),('EvermereLakeside',37,37),('OldaleTown',3,0),('OldaleTown',49,0),('Route103Coast',8,0),('Route103Coast',59,46),('Route103Coast',59,61),('Route102',76,44),('Tidehaven',11,55),('Tidehaven',56,55),('RiverRoad',0,0),('RiverRoad',71,0),('RiverRoad',0,45),('SignalPlatform',2,0),('SignalPlatform',42,0),('Willowmere',74,52),('Route102',26,40)]
    W=Image.new('RGB',(4*360,6*232))
    from PIL import ImageDraw
    for i,(m,x,y) in enumerate(L):
        v=view(m,x,y);W.paste(v,(i%4*360,i//4*232));ImageDraw.Draw(W).text((i%4*360+3,i//4*232+2),'%d %s'%(i,m),fill=(255,0,0))
    W.save('/tmp/fr/seams.png')
