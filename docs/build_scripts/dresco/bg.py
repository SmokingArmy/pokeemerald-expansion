"""Battle background: the streets of Dresco"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w','/home/claude/w/signal'];sys.argv=['x']
from arenas import *
import env,re
c8=lambda h:tuple(v//8*8 for v in C(h))
def street():
    I=Image.new('RGB',(W,H),c8('88c0e8'));d=ImageDraw.Draw(I)
    for y,c in((10,'98c8f0'),(22,'a8d4f0')):d.rectangle((0,y,W,60),fill=c8(c))
    for bx in(-256,0,256):
        for X,w,t in((6,20,16),(34,14,8),(58,24,20),(96,16,4),(120,22,14),(152,14,9),(176,26,18),(214,16,7),(238,16,15)):      # far towers
            d.rectangle((bx+X,t,bx+X+w,54),fill=c8('90a8c8'));[d.point((bx+X+q,yy),fill=c8('a8c0d8')) for q in range(3,w-1,4) for yy in range(t+3,50,5)]
        for X,w,t,k in((0,46,22,0),(50,38,30,1),(92,44,18,0),(140,36,28,1),(180,46,24,0),(230,26,31,1)):   # the block
            K=c8('403838')
            if k:                                         # brown stone
                d.rectangle((bx+X,t,bx+X+w-2,53),fill=K);d.rectangle((bx+X+1,t+1,bx+X+w-3,53),fill=c8('80685c'));d.rectangle((bx+X+1,t+1,bx+X+w-3,t+3),fill=c8('a08878'));d.line((bx+X+1,t+4,bx+X+w-3,t+4),fill=c8('5c4840'))
                for q in range(4,w-8,9):
                    for yy in range(t+7,48,9):d.rectangle((bx+X+q,yy,bx+X+q+4,yy+5),fill=K);d.rectangle((bx+X+q+1,yy+1,bx+X+q+3,yy+4),fill=c8('8890f0'))
            else:                                         # white with a shop below
                d.rectangle((bx+X,t,bx+X+w-2,53),fill=K);d.rectangle((bx+X+1,t+1,bx+X+w-3,53),fill=c8('d8e0e8'));d.rectangle((bx+X+3,t+3,bx+X+w-5,t+8),fill=c8('687888'));d.rectangle((bx+X+3,t+11,bx+X+w-5,t+16),fill=c8('485868'));d.rectangle((bx+X+4,t+12,bx+X+w-6,t+15),fill=c8('60a8e0'));[d.line((bx+X+q,t+15,bx+X+q+3,t+12),fill=c8('b8e0f8')) for q in range(8,w-10,9)]
                for q in range(2,w-5,4):d.rectangle((bx+X+q,40,bx+X+q+1,44),fill=c8('e87848'));d.rectangle((bx+X+q+2,40,bx+X+q+3,44),fill=c8('f0f0f0'))
                d.rectangle((bx+X+3,45,bx+X+w-5,52),fill=c8('485868'));d.rectangle((bx+X+4,46,bx+X+w-6,51),fill=c8('60a8e0'))
        d.rectangle((bx,54,bx+255,58),fill=c8('a8a8a0'));d.line((bx,54,bx+255,54),fill=c8('c8c8c0'));d.line((bx,59,bx+255,59),fill=c8('e8f0f0'))
        for X in(48,176):                                 # street lamps
            d.rectangle((bx+X,26,bx+X+1,57),fill=c8('403838'));ell(d,bx+X+1,24,3,3,c8('403838'));ell(d,bx+X+1,24,2,2,c8('f0f0f0'))
        for X in(90,228):ell(d,bx+X,48,8,6,c8('305838'));ell(d,bx+X-1,47,6,4,c8('58a050'));d.rectangle((bx+X-1,53,bx+X,57),fill=c8('5c4840'))
    a=np.array(I);r=np.random.RandomState(4)
    for y in range(60,H):
        for x in range(256):
            v=r.rand();a[y,x]=a[y,x+256]=c8('686868' if v<.93 else '606060' if v<.98 else '787878')
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for bx in(-256,0,256):
        for k in range(0,256,64):d.polygon([(bx+k,86),(bx+k+30,86),(bx+k+27,89),(bx+k-3,89)],fill=c8('d8d8d0'))
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):
        ell(d,cx,cy,rx,ry,c8('505050'));ell(d,cx,cy,rx-1,ry-1,c8('f0e8c8'));ell(d,cx,cy,rx-3,ry-2,c8('787878'));ell(d,cx,cy,rx-20,ry-5,c8('f0e8c8'));ell(d,cx,cy,rx-22,ry-6,c8('808080'))
    return np.array(I)
if __name__=='__main__':
    save(street(),'dresco_street');Image.fromarray(env.rd('dresco_street')[:112]).resize((1536,336),0).save('/tmp/fr/env.png')
    R='/home/claude/repo/';p='src/data/battle_environment.h';s=open(R+p).read()
    if 'DRESCO_STREET' not in s:
        m=re.search(r'    \[BATTLE_ENVIRONMENT_SIGNAL_SEA\] =.*?\n    \},\n',s,re.S)[0];n=m.replace('SIGNAL_SEA','DRESCO_STREET').replace('Signal Sea','Dresco Street').replace('SignalSea','DrescoStreet').replace('MOVE_HYDRO_PUMP','MOVE_TRI_ATTACK').replace('TYPE_WATER','TYPE_NORMAL');open(R+p,'w').write(s.replace(m,m+n))
        for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
            s=open(R+f).read();b='\n'.join(l for l in s.split('\n') if 'SignalSea' in l);assert b in s,f;open(R+f,'w').write(s.replace(b,b+'\n'+b.replace('SignalSea','DrescoStreet').replace('signal_sea','dresco_street')))
        f='include/constants/battle.h';s=open(R+f).read();open(R+f,'w').write(s.replace('    BATTLE_ENVIRONMENT_SIGNAL_SEA,\n','    BATTLE_ENVIRONMENT_SIGNAL_SEA,\n    BATTLE_ENVIRONMENT_DRESCO_STREET,\n',1))
        f='src/battle_setup.c';s=open(R+f).read();s=s.replace('        return BATTLE_ENVIRONMENT_SIGNAL_SEA;\n','        return BATTLE_ENVIRONMENT_SIGNAL_SEA;\n    if (gMapHeader.mapLayoutId == LAYOUT_DRESCO_CITY)\n        return BATTLE_ENVIRONMENT_DRESCO_STREET;\n',1);open(R+f,'w').write(s)
