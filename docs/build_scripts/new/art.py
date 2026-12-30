from PIL import Image
import numpy as np,os,json
S='/home/claude/w/new/start/assets/';G='/home/claude/repo/graphics/pokemon/'
M=json.load(open('/home/claude/w/new/start/manifest.json'))
LINE={'fire':('cindrite','cinderoid','obsidinova'),'water':('dewlune','tidalune','abyslune'),'grass':('astrobud','florastra','verdastra')}
r8=lambda c:tuple(min(248,int(round(v/8))*8) for v in c)
import colorsys
def shiny(e,c):
    h,l,s=colorsys.rgb_to_hls(*[v/255 for v in c])
    if e=='fire':   # blue-white flames, bone-dark armour
        if s>.35 and (h<.17 or h>.95):h=.56-(.17-h if h<.17 else 0)*.35
    elif e=='water': # violet water
        if s>.3:h=(h+.17)%1
    else:           # autumn crimson and gold
        if h>.2:h=.98;s*=.85
        else:h=.11
    return r8([v*255 for v in colorsys.hls_to_rgb(h,l,s)])
def wp(p,P):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P))
def rd(p):
    a=np.array(Image.open(p).convert('RGBA'));return a
def idx(a,src):
    o=np.zeros(a.shape[:2],np.uint8);k={tuple(c):i+1 for i,c in enumerate(src)}
    ys,xs=np.where(a[...,3]>127)
    for y,x in zip(ys,xs):
        c=tuple(int(v) for v in a[y,x,:3])
        if c not in k:c=min(k,key=lambda q:sum(abs(u-v) for u,v in zip(q,c)));BAD.append(c)
        o[y,x]=k[c]
    return o
def sv(p,o,P):
    im=Image.fromarray(o.astype(np.uint8),'P');im.putpalette([v for c in P for v in c]);im.save(p,bits=4)
BAD=[];INFO={}
ICONS=[(8,8,16),(56,48,56),(112,96,112),(200,56,24),(248,120,16),(248,216,72), (16,40,104),(24,104,216),(120,208,248),(240,248,248),(16,64,24),(48,120,32),(128,192,24),(216,248,24),(56,160,248)]
ICONS=[r8(c) for c in ICONS]
for e,names in LINE.items():
    src=[tuple(c) for c in M['elements'][e]['palette']];N=[(0,248,0)]+[r8(c) for c in src];SH=[(0,248,0)]+[shiny(e,c) for c in src]
    N+=[(0,0,0)]*(16-len(N));SH+=[(0,0,0)]*(16-len(SH))
    for k,n in enumerate(names):
        d=G+n+'/';os.makedirs(d,exist_ok=True);q=S+f'{e}/stage_{k+1}/'
        f=idx(rd(q+'battle_front.png'),src);b=idx(rd(q+'battle_back.png'),src)
        sv(d+'anim_front.png',np.concatenate([f,f]),N);sv(d+'back.png',b,N)
        fr=[idx(rd(q+f'ow_{x}.png'),src) for x in('down_idle','down_step','up_idle','up_step','left_idle','left_step')]
        sv(d+'overworld.png',np.concatenate(fr,1),N)
        for s,P in(('normal',N),('shiny',SH)):wp(d+s+'.pal',P);wp(d+f'overworld_{s}.pal',P)
        ic=[]
        for x in('idle','step'):
            a=rd(q+f'icon_{x}.png');o=np.zeros((32,32),np.uint8)
            for y,xx in zip(*np.where(a[...,3]>127)):
                c=a[y,xx,:3].astype(float);w=np.array([2,4,1.5]);A={'fire':[0,1,2,3,4,5],'water':[0,6,7,8,9,14],'grass':[0,10,11,12,13]}[e];o[y,xx]=1+A[int(np.argmin([(w*(c-np.array(ICONS[t]))**2).sum() for t in A]))]
            ic.append(o)
        sv(d+'icon.png',np.concatenate(ic),[(0,248,0)]+ICONS)
        # footprint: small original marks
        fp=np.zeros((16,16),np.uint8)
        for y,x in {'fire':[(4,5),(4,10),(5,5),(5,10),(8,6),(8,7),(8,8),(8,9),(9,6),(9,7),(9,8),(9,9),(10,7),(10,8)],'water':[(4,7),(5,7),(5,8),(6,6),(6,7),(6,8),(6,9),(7,5),(7,10),(8,5),(8,10),(9,6),(9,9),(10,7),(10,8)],'grass':[(3,8),(4,7),(4,8),(5,4),(5,7),(5,8),(5,11),(6,5),(6,10),(7,6),(7,9),(8,7),(8,8),(9,7),(9,8),(11,7),(12,7)]}[e]:fp[y,x]=1
        im=Image.fromarray(fp,'P');im.putpalette([255,255,255,0,0,0]);im.save(d+'footprint.png',bits=1)
        bb=lambda o:(int(np.where(o>0)[0].min()),int(np.where(o>0)[0].max()),int(np.where(o>0)[1].min()),int(np.where(o>0)[1].max()))
        INFO[n]=(e,k,bb(f),bb(b));print(n,bb(f),bb(b))
wp('/home/claude/repo/graphics/pokemon/icon_palettes/pal7.pal',[(0,248,0)]+ICONS)
print('off palette',len(BAD));json.dump(INFO,open('/home/claude/w/new/info.json','w'))
W=Image.new('RGB',(1500,900),(120,150,170))
def paste(o,P,x,y,z):
    im=np.array([P[v] for v in o.ravel()],np.uint8).reshape(o.shape+(3,));m=Image.fromarray(((o>0)*255).astype(np.uint8)).resize((o.shape[1]*z,o.shape[0]*z),0);W.paste(Image.fromarray(im).resize((o.shape[1]*z,o.shape[0]*z),0),(x,y),m)
rp=lambda p:[tuple(map(int,l.split())) for l in open(p).read().replace('\r','').split('\n')[3:19]]
x=0
for i,n in enumerate(INFO):
    r,c=divmod(i,3);X=c*500;Y=r*300;f=np.array(Image.open(G+n+'/anim_front.png'))[:64]
    paste(f,rp(G+n+'/normal.pal'),X,Y,3);paste(f,rp(G+n+'/shiny.pal'),X+180,Y,3)
    ic=np.array(Image.open(G+n+'/icon.png'))[:32];paste(ic,rp(G+'icon_palettes/pal7.pal'),X+370,Y,4)
    paste(np.array(Image.open(S+f'{INFO[n][0]}/stage_{INFO[n][1]+1}/icon_idle.png')) if 0 else ic*0,[(0,0,0)]*16,0,0,1)
    o=Image.open(S+f'{INFO[n][0]}/stage_{INFO[n][1]+1}/icon_idle.png').convert('RGBA').resize((128,128),0);W.paste(o,(X+370,Y+140),o)
W.save('/tmp/fr/st.png')
