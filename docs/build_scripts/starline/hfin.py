import sys;sys.path.insert(0,'/home/claude/w')
from hf import *
def tr(i,y,x):return not(0<=y<64 and 0<=x<64) or i[y,x]==0
def make(h):
    n=nat({'brendan':'xaqz7z','may':'ymohby'}[h]);p=newpal(h);i=snapp(n,p);L=lab(np.array(n)[...,:3])[...,0]
    hair=np.isin(i,[2,3,4]);
    for y in range(64):
        for x in range(64):
            v=i[y,x]
            if not v:continue
            H=(y<17) if h=='brendan' else (y<17 or x<28)and y<25
            if v in(2,3,4):
                if H:
                    a,b=((14,24) if h=='may' else (15,29));i[y,x]=2 if L[y,x]<a else 3 if L[y,x]<b else 4
                else:i[y,x]={2:6,3:7,4:7}[v]
            if h=='may' and v in(9,10,11):
                l=L[y,x];i[y,x]=11 if l>54 else 10 if l>40 else 9
    lo=18 if h=='brendan' else 19
    o=i.copy()
    for y in range(lo,64):
        for x in range(64):
            if i[y,x] in(2,3,6,7,8):
                if h=='may' and x<28 and y<25:continue
                if tr(i,y,x+1) or tr(i,y+1,x):o[y,x]=1
                elif tr(i,y,x-1) or tr(i,y-1,x):o[y,x]=6 if i[y,x]!=8 else 1
    i=o
    def S(d):
        for y,xs in d.items():
            for x,v in xs.items():i[y,x]=v
    if h=='brendan':
        S({14:{32:14},15:{33:13,34:13,35:14,36:14},16:{34:14}})
        for y,x0 in {44:32,45:32,46:31,47:30,48:29,49:28,50:27}.items():
            for x in range(x0,33):
                if i[y,x]==8:i[y,x]=7
        S({41:{44:13}, 1:{38:1},10:{27:2},7:{33:2}})
    else:
        S({12:{33:13,34:13,35:14,36:14,39:13},13:{32:11,33:1,34:1,35:11,36:14,37:14,38:11,39:1,40:11},
           14:{32:11,33:15,34:1,35:11,36:10,37:10,38:11,39:15,40:11},15:{32:13,33:10,34:10,35:10,36:14,37:14,38:10,39:10},
           16:{33:13,34:14,35:13,36:14,37:14,38:14,39:13},17:{33:13,34:14,35:12,36:12,37:14,38:13},18:{33:12,34:13,35:14,36:14,37:13},
           11:{36:3},2:{35:1},57:{39:10,38:10},15.0:{}} if 0 else {12:{33:13,34:13,35:14,36:14,39:13},13:{32:11,33:1,34:1,35:11,36:14,37:14,38:11,39:1,40:11},14:{32:11,33:15,34:1,35:11,36:10,37:10,38:11,39:15,40:11},15:{32:13,33:10,34:10,35:10,36:14,37:14,38:10,39:10},16:{33:13,34:14,35:13,36:14,37:14,38:14,39:13},17:{33:13,34:14,35:12,36:12,37:14,38:13},18:{33:12,34:13,35:14,36:14,37:13},11:{36:3},2:{35:1},57:{39:10,38:10}})
    if h=='may': # glasses: lit top rim, sides, bridge, shaded bottom rim
        S({11:{36:3,37:4,38:3},12:{32:13,33:11,34:11,35:13,36:14,37:14,38:13,39:11,40:1},13:{31:9,32:10,33:1,34:1,35:10,36:10,37:10,38:10,39:1,40:10},14:{31:3,32:10,33:15,34:1,35:10,36:14,37:14,38:10,39:15,40:10},15:{32:13,33:9,34:9,35:14,36:14,37:14,38:14,39:9},16:{32:12,33:13,34:14,35:14,36:14,37:13,38:14,39:13},17:{30:2}})
        i[15,41]=3;i[24,25]=3
    return i,p
if __name__=='__main__':
    R='/home/claude/repo/graphics/trainers/'
    W=Image.new('RGB',(1040,1040),(222,232,216));V=Image.new('RGB',(1300,280),(222,232,216));vx=0
    for r,h in enumerate(('brendan','may')):
        i,p=make(h);b=np.array(Image.open(R+f'back_pics/{h}.png'))[:64]
        for k,z in enumerate((im(i,p),im(b,p))):
            j=z.resize((512,512),0);W.paste(j,(k*520,r*520),j)
        j=im(i,p).resize((192,192),0);V.paste(j,(vx,40),j);vx+=160
    for t in('red','leaf','steven','cooltrainer_m','cooltrainer_f'):
        j=rd(T+t+'.png').resize((192,192),0);V.paste(j,(vx,40),j);vx+=190
    W.save('/tmp/hf.png');V.save('/tmp/hv.png')
