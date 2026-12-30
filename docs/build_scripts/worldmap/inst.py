"""Puts the home world map and the star chart into every place that shows a map"""
import re,json,sys;sys.path.insert(0,'/home/claude/w/wmap')
from draw import *
R='/home/claude/repo/';RG='graphics/pokenav/region_map/';DX='graphics/pokedex/'
import region;from region import home,PLACES as ALL,NEXT as SOON
NOTYET=('ROUTE_104','WILLOWMERE')                       # on the picture, but the map itself is not built
HOME={k:v for k,v in ALL.items() if k not in NOTYET}
h,L,kk,road,sw=home();h=fit(h);s=fit(star())
def write(a,pngs,blank):
    cols=[tuple(c) for c in np.unique(a.reshape(-1,3),axis=0)];assert len(cols)<=47
    ix={c:112+i+1 for i,c in enumerate(cols)};idx=np.array([[ix[tuple(p)] for p in r] for r in a],np.uint8)
    pal=[(0,0,0)]+[tuple(int(v)&0xf8 for v in c) for c in cols];pal+=[(0,0,0)]*(48-len(pal))
    T=[idx[blank[1]*8:blank[1]*8+8,blank[0]*8:blank[0]*8+8]];seen={T[0].tobytes():0};M=np.zeros((20,30),int)
    for y in range(20):
        for x in range(30):
            t=idx[y*8:y*8+8,x*8:x*8+8];k=t.tobytes()
            if k not in seen:seen[k]=len(T);T.append(t)
            M[y,x]=seen[k]
    n=len(T);assert n<=256;print(n,'tiles');T+=[np.full((8,8),112,np.uint8)]*(-n%16)
    sh=np.array(T).reshape(-1,16,8,8).swapaxes(1,2).reshape(-1,128)
    im=Image.fromarray(sh,'P');P=[0]*768
    for i,c in enumerate(pal):P[(112+i)*3:(112+i)*3+3]=c
    im.putpalette(P)
    for base in pngs:
        im.save(R+base+'.png');open(R+base+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n48\r\n'+''.join('%d %d %d\r\n'%c for c in pal))
        if 'pokedex' in base:m=np.zeros((32,32),'<u2');m[:20,:30]=M
        else:m=np.zeros((64,64),np.uint8);m[:20,:30]=M
        m.tofile(R+base+'.bin')
write(h,(RG+'map',DX+'region_map'),(0,18));write(s,(RG+'map_kanto',DX+'region_map_kanto'),next((x,y) for y in range(20) for x in range(30) if (s[y*8:y*8+8,x*8:x*8+8]==C('0c0c24')).all()))
f=R+'src/region_map.c';t=open(f).read()
t=re.sub(r', "-num_tiles 23[23] -Wnum_tiles"','',t);open(f,'w').write(t)
# ---- Nexus menu: the same two maps in the menu's own colours (11 sea or space, 5 dark, 6 middle, 2 bright, 10 gold, 15 white, 12 black)
crop=lambda a:a[OY:OY+120,OX:OX+224]
def nav_home():
    a=np.full((120,224),11);l,v=crop(L),crop(kk);a[l]=5;a[l&(v>=2)]=6;a[l&(v>=5)]=2
    g=crop(road);a[g]=2;w=crop(sw);yy,xx=np.mgrid[:120,:224];a[w&((yy//2+xx//2)%2==0)]=6
    for X,Y,W_,H_,_ in SOON:a[Y*8:(Y+H_)*8,X*8:(X+W_)*8]=6;a[Y*8+1:(Y+H_)*8-1,X*8+1:(X+W_)*8-1]=5;a[Y*8+3:(Y+H_)*8-3,X*8+3:(X+W_)*8-3]=2
    return a
def nav_star():
    a=np.full((120,224),11);q=crop(s)
    for nm,c in(('20184c',5),('342060',5),('502c78',5),('b8c4e8',6),('ffffff',2),('184880',5),('2c78c0',6),('4ca4e4',6),('90d4f8',2),('58b050',2),('246038',5),('582848',5),('702c48',5),('8c3c50',5),('c4685c',6),('d88868',6),('f0a878',2),('f4d8a0',2),('a87c6c',5),('284858',5),('447c84',6),('74b8ac',6),('b8f0d8',2),('40306c',5),('6850a4',6),('9880d4',6),('d0c0f8',2),('3c50a8',6),('6c98f0',2),('b8f0ff',15),('fcd880',2)):a[(q==C(nm)).all(2)]=c
    return a
def mark(a,P,z):
    for n,(X,Y,W_,H_) in P.items():
        if n.startswith('ROUTE') or n=='GALAXY_ROUTE':continue
        x0,y0,x1,y1=int(X*z),int(Y*z),int((X+W_)*z),int((Y+H_)*z)
        if z==8:
            q=s if P is STAR else h;p_=q[OY+y0:OY+y1,OX+x0:OX+x1];ou=(p_==C('302028')).all(2);b_=p_.astype(int).sum(2)
            if P is STAR:in_=nd.binary_fill_holes(ou);v=a[y0:y1,x0:x1];v[in_]=10;v[in_&(b_>560)]=15;v[ou]=12;continue
            a[y0:y1,x0:x1]=12;a[y0+1:y1-1,x0+1:x1-1]=10;a[y0+1:y0+3,x0+1:x0+3]=15;a[[y0,y0,y1-1,y1-1],[x0,x1-1,x0,x1-1]]=5;continue
        if P is STAR:                                                      # small: a gold star
            for j,r_ in enumerate(('....a....','...aba...','...aba...','.aabbbaa.','abbbcbbba','.aabbbaa.','...aba...','...aba...','....a....')):
                for i_,ch in enumerate(r_):
                    if ch!='.':a[y0+j,x0+i_]={'a':12,'b':10,'c':15}[ch]
            continue
        a[y0:y1,x0:x1]=12;a[y0+1:y1-1,x0+1:x1-1]=10;a[y0+1,x0+1:x0+1+max(1,z//4)]=15
        if z>5:
            for yy,xx in((y0,x0),(y0,x1-1),(y1-1,x0),(y1-1,x1-1)):a[yy,xx]=6
    return a
def enc(t):t=t.reshape(8,8);return (t[:,0::2]|t[:,1::2]<<4).ravel()
def sub(txt,name,vals):
    m=re.search(r'('+re.escape(name)+r'(?:\[[^\]]*\])?[^=;]*=\s*\{)[^;}]*(\})',txt);assert m,name;return txt[:m.end(1)]+','.join(str(int(v)) for v in vals)+txt[m.start(2):]
def arr(txt,name):return np.array([int(v) for v in re.search(re.escape(name)+r'(?:\[[^\]]*\])?[^=;]*=\s*\{([^;}]*)\}',txt).group(1).replace('\n','').strip(',').split(',')])
def dec(a):a=a.reshape(-1,32);o=np.zeros((len(a),8,8),int);o[:,:,0::2]=(a&15).reshape(-1,8,4);o[:,:,1::2]=(a>>4).reshape(-1,8,4);return o
N=R+'graphics/multiverse/navigation/navigation_assets.inc';Z=R+'graphics/multiverse/navigation/zoom_assets.inc';import subprocess;git=lambda p:subprocess.run(['git','-C',R,'show','backup-before-hero-battle-art:'+p[len(R):]],capture_output=True,text=True).stdout;nt=git(N);zt=git(Z);cnt=[int(v) for v in arr(nt,'gNexusNavCounts')]
views=[]
for k,(big,P) in enumerate(((nav_home(),HOME),(nav_star(),STAR))):
    z=mark(big.copy(),P,8);u={};cells=[]
    for y in range(15):
        for x in range(28):cells.append(u.setdefault(z[y*8:y*8+8,x*8:x*8+8].tobytes(),len(u)))
    assert len(u)<=256;zt=sub(zt,f'sNexusNavZoom{k}Tiles',np.concatenate([enc(np.frombuffer(b,z.dtype)) for b in u]));zt=sub(zt,f'sNexusNavZoom{k}Cells',cells)
    yy=(np.arange(75)*8+4)//5;xx=(np.arange(140)*8+4)//5;o=np.zeros((75,140),int)
    for j in range(75):                                    # 5/8 size: the colour most of the little square has, bright details first
        for i in range(140):
            q=big[j*8//5:(j*8+12)//5,i*8//5:(i*8+12)//5].ravel();o[j,i]=np.bincount(q,weights=np.where(q==2,1.3,1)).argmax()
    o=mark(o,P,5)
    T=dec(arr(nt,f'sNexusNav{k}Tiles'));M=arr(nt,f'sNexusNav{k}Map').reshape(32,32);F=np.block([[T[v&1023] for v in r] for r in M])
    F[48:123,50:190]=o;box=np.zeros((32,32),bool);box[6:16,6:24]=True          # the logo and the frame keep their tile numbers
    keep=set((M[~box]&1023).tolist());logo=[v for v in range(len(T)) if v not in set((M&1023).ravel().tolist())];keep|=set(logo)
    u={T[v].tobytes():v for v in sorted(keep)};free=[v for v in range(len(T)+400) if v not in keep];m=M.copy()
    for y,x in np.argwhere(box):
        b=F[y*8:y*8+8,x*8:x*8+8].tobytes()
        if b not in u:u[b]=free.pop(0)
        m[y,x]=0xD000|u[b]
    m=m.ravel();n=max(u.values())+1;TT=np.zeros((n,8,8),F.dtype)
    for v in keep:TT[v]=T[v] if v<n else 0
    for b,v in u.items():TT[v]=np.frombuffer(b,F.dtype).reshape(8,8)
    print('unused before',logo)
    print('menu page',k,n,'tiles, was',cnt[k]);cnt[k]=n
    nt=sub(nt,f'sNexusNav{k}Tiles',np.concatenate([enc(t_) for t_ in TT]));nt=sub(nt,f'sNexusNav{k}Map',m);views.append((z,o))
nt=sub(nt,'gNexusNavCounts',cnt);open(N,'w').write(nt);open(Z,'w').write(zt)
# ---- the thumbnail in the corner of the menu
A=R+'graphics/multiverse/start_menu/menu_assets.inc';at=git(A);i=at.index('gMultiverseMiniMapTiles');i=at.index('{',at.index('=',i))+1
for k,(big,P) in enumerate(((views[0][0],HOME),(views[1][0],STAR))):
    j0=at.index('{',i);j1=at.index('}',j0);v=np.array([int(q) for q in at[j0+1:j1].replace('\n','').strip(',').split(',')]);T=dec(v);F=np.block([[T[y*4+x] for x in range(4)] for y in range(4)])
    for y in range(15):
        for x in range(28):
            q=big[y*8:y*8+8,x*8:x*8+8].ravel();c=np.bincount(q,minlength=16);F[8+y,2+x]=7 if c[10]>8 else 5 if c[2]>20 else 4 if c[6]>24 else 3 if c[6]+c[5]+c[2]>22 else 1
    v=np.concatenate([enc(F[y*8:y*8+8,x*8:x*8+8]) for y in range(4) for x in range(4)]);at=at[:j0+1]+','.join(map(str,v))+at[j1:];i=at.index('}',j0)+1
open(A,'w').write(at)
# ---- where each place is
J=R+'src/data/region_map/region_map_sections.json';d=json.load(open(J))
pos={**HOME,**STAR,'PETALBURG_CITY':HOME['DRESCO_CITY']}
for e in d['map_sections']:
    if e['id'][7:] in pos:e['x'],e['y'],e['width'],e['height']=pos[e['id'][7:]]
    if e['id']=='MAPSEC_ROUTE_1':e['name']='HOME WORLD'
open(J,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
for fn,P in(('region_map_layout.h',HOME),('region_map_layout_kanto.h',STAR)):
    g=[['MAPSEC_NONE']*28 for _ in range(15)]
    for n,(x,y,w,hh) in P.items():
        for j in range(hh):
            for i in range(w):g[y+j][x+i]='MAPSEC_'+n
    p=R+'src/data/region_map/'+fn;head=open(p).read().split('\n')[0];open(p,'w').write(head+'\n'+''.join('    {'+', '.join(r)+'},\n' for r in g)+'};\n')
