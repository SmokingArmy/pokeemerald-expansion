"""Frees ~1.6KB of IWRAM: plain statics land in IWRAM, which is also the stack."""
import sys,subprocess,re
R=sys.argv[1]+'/'
hits=0
import glob
for p in glob.glob(R+'src/*.c')+glob.glob(R+'src/*.inc'):
    t=open(p,newline='').read();n=t
    for a in ('static struct SpriteTemplate sMvHudTemplates[8];','static struct SpriteTemplate sMvIconTemplates[MV_ICON_COUNT];','static struct SpriteTemplate sMvGlassTemplates[MV_GLASS_COUNT];','static struct ObjAttr sOam[128];'):
        if a in n:
            assert n.count(a)==1
            v=a[len('static '):-1];n=n.replace(a,'EWRAM_DATA static '+v+' = {0}; // not IWRAM: that is also the stack');hits+=1;print(p[len(R):],v)
    if n!=t: open(p,'w',newline='').write(n)
assert hits==4,hits
