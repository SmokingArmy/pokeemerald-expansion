"""Battle background for the sea around the Signal Platform"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w'];sys.argv=['x']
from arenas import *
import env,re
c8=lambda h:tuple(v//8*8 for v in C(h))
def plat(d,cx,cy,rx,ry,cols):
    O,side,rim,top,mid=cols;ell(d,cx,cy+6,rx,ry,O);ell(d,cx,cy+4,rx-1,ry-1,side);ell(d,cx,cy,rx,ry,O);ell(d,cx,cy,rx-1,ry-1,rim);ell(d,cx,cy,rx-4,ry-2,top);ell(d,cx,cy,rx-18,ry-5,mid);ell(d,cx,cy,rx-21,ry-6,top)
def sea():
    a=np.zeros((H,W,3),np.uint8);x=np.arange(W)
    sky=[(0,'88b8d0'),(12,'98c4d8'),(24,'a8d0e0'),(34,'c0dce8')]
    for y0,c in sky:a[y0:46]=c8(c)
    for y,c1 in((11,'98c4d8'),(23,'a8d0e0'),(33,'c0dce8')):a[y,(x%2)==0]=c8(c1)
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for bx in(-256,0,256):                               # long banks of fog
        for X,Y,w,h in((20,12,70,3),(120,8,60,2),(196,18,80,4),(66,26,90,4),(210,31,60,3)):ell(d,bx+X,Y,w//2,h,c8('d8ecf0'));ell(d,bx+X+8,Y-1,w//3,max(1,h-2),c8('f0f8f8'))
        k=c8('7898b0');k2=c8('90b0c4')                   # the platform far away, and two rocks
        d.rectangle((bx+88,34,bx+134,37),fill=k);[d.rectangle((bx+q,37,bx+q+2,46),fill=k) for q in(91,104,118,130)];d.line((bx+93,38,bx+104,45),fill=k2);d.line((bx+106,45,bx+118,38),fill=k2);d.line((bx+120,38,bx+130,45),fill=k2)
        d.rectangle((bx+92,28,bx+103,34),fill=k);d.polygon([(bx+116,34),(bx+126,34),(bx+123,17),(bx+119,17)],fill=k);d.line((bx+118,30,bx+124,22),fill=k2);d.line((bx+124,30,bx+118,22),fill=k2)
        ell(d,bx+121,12,11,7,k);ell(d,bx+121,12,8,5,k2);d.rectangle((bx+120,11,bx+121,12),fill=c8('48d8f0'))
        d.polygon([(bx+20,46),(bx+27,37),(bx+33,34),(bx+41,40),(bx+46,46)],fill=k);d.polygon([(bx+27,40),(bx+32,36),(bx+31,46),(bx+24,46)],fill=k2);d.polygon([(bx+222,46),(bx+228,39),(bx+236,42),(bx+240,46)],fill=k)
    a=np.array(I)
    a[45]=c8('d8ecf0')
    for y in range(46,H):
        t=(y-46)/66
        for i in x:
            p=2*np.pi/256;v=np.sin(i*p*round(9-5*t)+2.1*np.sin(y*.8))+np.sin((y-46)**.62*4.4+1.3*np.sin(i*p*2+y*.12))
            a[y,i]=c8(('d8ecf0','90c8dc','58a4c4','4c98bc')[0 if abs(v)<.02+.02*t else 1 if abs(v)<.2 else 2 if abs(v)<1.35 else 3])
    a[46:48]=c8('78b4cc');I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for bx in(0,256):                                    # one buoy that burns
        X=bx+22;ell(d,X,62,7,2,c8('d8ecf0'));d.polygon([(X-5,61),(X+5,61),(X+3,53),(X-3,53)],fill=c8('304050'));d.polygon([(X-4,60),(X+4,60),(X+2,54),(X-2,54)],fill=c8('c84038'));d.rectangle((X-3,57,X+3,58),fill=c8('f0f8f8'));d.rectangle((X-3,45,X+3,53),fill=c8('304050'));d.rectangle((X-2,46,X+2,51),fill=c8('48d8f0'));d.point((X-1,47),fill=c8('f0f8f8'))
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):
        plat(d,cx,cy,rx,ry,[c8(q) for q in('304050','587080','d8ecf0','90a8b0','a8bcc0')])
    return np.array(I)
if __name__=='__main__':
    save(sea(),'signal_sea');Image.fromarray(env.rd('signal_sea')[:112]).resize((1536,336),0).save('/tmp/fr/env.png')
    R='/home/claude/repo/';p='src/data/battle_environment.h';s=open(R+p).read()
    if 'SIGNAL_SEA' not in s:
        m=re.search(r'    \[BATTLE_ENVIRONMENT_TIDE_GYM\] =.*?\n    \},\n',s,re.S)[0];open(R+p,'w').write(s.replace(m,m+m.replace('TIDE_GYM','SIGNAL_SEA').replace('Tide Gym','Signal Sea').replace('TideGym','SignalSea')))
        for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
            s=open(R+f).read();b='\n'.join(l for l in s.split('\n') if 'TideGym' in l);assert b in s,f;open(R+f,'w').write(s.replace(b,b+'\n'+b.replace('TideGym','SignalSea').replace('tide_gym','signal_sea')))
        f='include/constants/battle.h';s=open(R+f).read();open(R+f,'w').write(s.replace('    BATTLE_ENVIRONMENT_GLIMMER_CAVE,\n','    BATTLE_ENVIRONMENT_GLIMMER_CAVE,\n    BATTLE_ENVIRONMENT_SIGNAL_SEA,\n',1))
        f='src/battle_setup.c';s=open(R+f).read();s=s.replace('        return BATTLE_ENVIRONMENT_GLIMMER_CAVE;\n','        return BATTLE_ENVIRONMENT_GLIMMER_CAVE;\n    if (gMapHeader.mapLayoutId == LAYOUT_SIGNAL_PLATFORM)\n        return BATTLE_ENVIRONMENT_SIGNAL_SEA;\n',1).replace(' || gMapHeader.regionMapSectionId == MAPSEC_SIGNAL_PLATFORM ||',' ||').replace('TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING)\n                    || gMapHeader.regionMapSectionId == MAPSEC_SIGNAL_PLATFORM;','TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING);');open(R+f,'w').write(s)
