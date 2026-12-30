"""Every town has a road of its own; the sand of the routes only runs up to the edge of town, so the borders still match.
Works on the finished maps: sand tiles in a town are swapped for tiles with the same outline and another surface."""
import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
import numpy as np,json,subprocess,os
from PIL import ImageDraw
from scipy.cluster.vq import kmeans2
A=np.array(Image.open('/mnt/user-data/uploads/b4c0dd78-image.png').convert('RGB'))
TEX=lambda x,y:A[940+y:956+y,200+x:216+x].astype(int)
git=lambda p:subprocess.run(['git','-C',R,'show','backup-before-town-paths:'+p],capture_output=True).stdout
SANDC=[(222,197,139),(213,189,123),(197,172,106)]
T=dict(
 Evermere=dict(lay='LAYOUT_LITTLEROOT_TOWN',tex=TEX(307,253),near=[('LAYOUT_ROUTE101','S'),('LAYOUT_EVERMERE_LAKESIDE','N')]),
 Bellin=dict(lay='LAYOUT_OLDALE_TOWN',tex=TEX(307,406),near=[('LAYOUT_ROUTE101','N'),('LAYOUT_ROUTE102','S')]),
 Tidehaven=dict(lay='LAYOUT_TIDEHAVEN',tex=TEX(472,49),near=[('LAYOUT_ROUTE103_COAST','S')]),
 Willowmere=dict(lay='LAYOUT_WILLOWMERE',tex=TEX(224,457),near=[('LAYOUT_RIVER_ROAD','E')]))
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='look':
    W=Image.new('RGB',(1500,420));
    for k,(n,t) in enumerate(T.items()):
        W.paste(Image.fromarray(np.tile(t['tex'],(6,6,1)).astype(np.uint8)).resize((288,288),0),(k*300,0))
    W.save('/tmp/fr/tx.png')
    for n,t in T.items():
        m=Map(t['lay']);i=m.render().convert('RGB');D=ImageDraw.Draw(i)
        for x in range(0,m.w,4):D.text((x*16+1,0),str(x),fill='red');D.line((x*16,0,x*16,m.h*16),fill=(120,120,60))
        for y in range(0,m.h,4):D.text((0,y*16+1),str(y),fill='red');D.line((0,y*16,m.w*16,y*16),fill=(120,120,60))
        i.save(f'/tmp/fr/pp_{n}.png')
        P_=m.P.meta.reshape(-1,12);S_=m.S.meta.reshape(-1,12);ids={int(v)&1023 for v in m.d.ravel()}
        for l,s in t['near']:
            q=Map(l);e=q.d if s=='A' else q.d[-9:] if s=='S' else q.d[:9] if s=='N' else q.d[:,-9:]
            if s!='A':ids|={int(v)&1023 for v in e.ravel()}
        U={}
        for i_ in ids:
            for v in (P_ if i_<512 else S_)[i_%512]:
                v=int(v);tt=v&1023
                if tt:
                    z=np.asarray((m.P if tt<512 else m.S).tiles);U.setdefault(v>>12,set()).update(np.unique(z[tt%512]).tolist() if tt%512<len(z) else [])
        print(n,{p:[k for k in range(1,16) if k not in U.get(p,())] for p in range(0,13)})

def region(n,x,y):
    if n=='Evermere':return 15<=y<=40
    if n=='Bellin':return 9<=y<=40
    if n=='Tidehaven':return 13<=y<=35 and x<=51 and not(x<19 and y>31) or 13<=y<=24 and x<=58
    if n=='Willowmere':return x>=10
def ts(name):
    H=open(R+'src/data/tilesets/graphics.h').read();k=re.search(r'gTilesetTiles_'+name+r'\[\] = INCGFX_U32\("(.*?)/tiles\.png"',H);return k[1]
def readpng(b):
    import io;i=Image.open(io.BytesIO(b));a=np.array(i);h,w=a.shape;return a.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8)
def writepng(t,p):
    n=len(t);h=(n+15)//16;a=np.zeros((h*8,128),np.uint8)
    for i,q in enumerate(t):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=q
    im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(p,bits=4)
ANIM=set(range(152,240)) # the mill's sails
LJ=json.load(open(R+'data/layouts/layouts.json'))['layouts'];LL={l['id']:l for l in LJ if 'id' in l}
import glob
MJ=[]
for f in glob.glob(R+'data/maps/*/map.json'):
    q=json.load(open(f));p=f[:-8]+'scripts.inc';MJ.append((q['name'],q['layout'],{int(v) for v in re.findall(r'setmetatile [^,]+, [^,]+, (\d+)',open(p,errors='ignore').read()) if int(v)<1024} if os.path.exists(p) else set()))
TOL=16
def run(n):
    t=T[n];l=LL[t['lay']];pn,sn=l['primary_tileset'][9:],l['secondary_tileset'][9:];pd,sd=ts(pn),ts(sn);W_,H_=l['width'],l['height']
    if n=='Tidehaven':W_,H_=68,56
    TI=[readpng(git(pd+'/tiles.png')).astype(np.uint8).copy(),readpng(git(sd+'/tiles.png')).astype(np.uint8).copy()]
    for k in(0,1):
        if len(TI[k])<512:TI[k]=np.concatenate([TI[k],np.zeros((512-len(TI[k]),8,8),np.uint8)])
    ME=[np.frombuffer(git(d+'/metatiles.bin'),'<u2').reshape(-1,12).copy() for d in(pd,sd)];AT=[np.frombuffer(git(d+'/metatile_attributes.bin'),'<u2').copy() for d in(pd,sd)]
    for k in(0,1):
        q=512-len(ME[k]);
        if q>0:ME[k]=np.vstack([ME[k],np.zeros((q,12),'<u2')]);AT[k]=np.r_[AT[k],np.zeros(q,'<u2')]
    d=np.frombuffer(git(l['blockdata_filepath']),'<u2').reshape(H_,W_).copy();d0=d.copy()
    # who needs which tile and block: every map on these tilesets, and what shows across borders
    ids=set();ext=set()
    for q in LJ:
        sp=q.get('primary_tileset')==l['primary_tileset'];ss=q.get('secondary_tileset')==l['secondary_tileset']
        if not(sp or ss):continue
        u={int(v)&1023 for f in('blockdata_filepath','border_filepath') for v in (np.frombuffer(git(q[f]),'<u2') if q['id'] in {t_['lay'] for t_ in T.values()} else np.fromfile(R+q[f],'<u2'))}
        for mj in MJ:
            if mj[1]==q['id']:u|=mj[2]
        ids|={v for v in u if (sp if v<512 else ss)}
        if sp and ss:continue
        for k,(nm,same) in enumerate(((q['primary_tileset'],sp),(q['secondary_tileset'],ss))):
            M=np.fromfile(R+ts(nm[9:])+'/metatiles.bin','<u2').reshape(-1,12)
            for v in u:
                if v//512==k and v%512<len(M):ext|={int(e)&1023 for e in M[v%512] if (sp if int(e)&1023<512 else ss)}
    for a,s in t['near']:
        b=np.fromfile(R+LL[a]['blockdata_filepath'],'<u2').reshape(LL[a]['height'],LL[a]['width'])&1023;e=b if s=='A' else b[-9:] if s=='S' else b[:9] if s=='N' else b[:,-9:];ids|={int(v) for v in e.ravel()}
    alone=n!='Evermere'
    ref={int(v)&1023 for i in (ids if alone else range(1024)) for v in ME[i//512][i%512]}|ext
    free=[k for k in list(range(513,1024))+list(range(1,512)) if k not in ref and (alone or not TI[k//512][k%512].any())]
    keep=set(range(1008,1024))|(ANIM if n=='Willowmere' else set());free=[k for k in free if k not in keep];free.sort(key=lambda k:bool(TI[k//512][k%512].any()))
    if not alone:free=[k for k in free if not TI[k//512][k%512].any()]
    fm=[k for k in(list(range(513,1024)) if n!='Tidehaven' else [])+(list(range(1,512)) if n!='Evermere' else []) if k not in ids and not ME[k//512][k%512].any()]
    # colours
    tx=t['tex'].reshape(-1,3).astype(float);u,c=np.unique(tx,axis=0,return_counts=True);np.random.seed(1);K=5
    cc=u if len(u)<=K else kmeans2(np.repeat(u,np.minimum(c,60),0),K,minit='++',seed=2,iter=60)[0];cc=np.round(cc/8).clip(0,31)*8;ix=((t['tex'][:,:,None]-cc[None,None])**2).sum(3).argmin(2)+10
    edge=(cc[cc.sum(1).argmin()]*.72)//8*8;pal=np.array([[int(v) for v in q.split()] for q in git(sd+'/palettes/08.pal').decode().replace('\r','').split('\n')[3:19]]);
    pal[10:10+len(cc)]=cc;pal[15]=edge
    made={};stat=[0,0]
    def path(e):p,tt=e>>12,e&1023;z=TI[tt//512][tt%512];s=set(np.unique(z).tolist());return p==8 and tt and s<={0,1,2,3} and s!={0}
    def px(e):z=TI[(e&1023)//512][(e&1023)%512];z=z[:,::-1] if e>>10&1 else z;return z[::-1] if e>>11&1 else z
    def put(z):
        if not z.any():return 0
        for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
            if v.tobytes() in made:return made[v.tobytes()]|f|8<<12
        if n=='Tidehaven' and made:
            for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
                for b_,k_ in made.items():
                    o_=np.frombuffer(b_,np.uint8).reshape(8,8)
                    if not v.all() and not o_.all() and ((o_>0)!=(v>0)).sum()<=6 and (o_!=v).sum()<=TOL+8:return k_|f|8<<12
        k=free.pop(0);TI[k//512][k%512]=z;made[z.tobytes()]=k;stat[0]+=1;return k|8<<12
    def skin(e,q):
        z=px(e);o=z>0;tex=ix[q//2*8:q//2*8+8,q%2*8:q%2*8+8];r=np.where(o,tex,0)
        if not o.all():
            g=np.pad(o,1,mode='edge');near=~(g[:-2,1:-1]&g[2:,1:-1]&g[1:-1,:-2]&g[1:-1,2:]);r[o&near]=15
        return put(r.astype(np.uint8))
    # broken edge of the paving: whole near the town, single stones further out
    rq=np.random.RandomState(5);TH=rq.permutation(np.linspace(.06,.94,30)).reshape(5,6)
    def loose(q,vert=1,flip=0):                         # vert: the town lies above or below; flip: above, or to the left
        Y,X=np.mgrid[:16,:16];u=(Y if vert else X)+.5;u=16-u if flip else u;c=TH[Y//4%5,(X+(Y//4%2)*2)//4%6] if vert else TH[X//4%5,(Y+(X//4%2)*2)//4%6];m=(u/16)**1.15>c;m[:1 if 0 else 0]=0
        z=np.where(m,ix,0);g=np.pad(m,1,mode='edge');near=m&~(g[:-2,1:-1]&g[2:,1:-1]&g[1:-1,:-2]&g[1:-1,2:]);z[near&(np.add.outer(np.arange(16),np.arange(16))%3>0)]=10+int(cc.sum(1).argmin());return put(z[q//2*8:q//2*8+8,q%2*8:q%2*8+8].astype(np.uint8))
    # trodden earth has no stones to scatter: its rim wanders into the sand from the right, with crumbs in front
    YY,XX=np.mgrid[:32,:16];rim=8+3.2*np.sin(YY/32*2*np.pi)+2.2*np.sin(YY/32*6*np.pi+1)+1.2*np.sin(YY/32*10*np.pi+2);earth=XX>=rim
    for a,b in((3,2),(7,5),(2,13),(5,19),(8,24),(1,27),(4,30)):earth[b:b+2,a:a+2]=True
    lip=earth&~np.pad(earth,((0,0),(1,0)),mode='edge')[:,:-1]
    def crumb(q,y,m=1):
        t=np.where(earth,np.tile(ix,(2,1)),0);t[lip]=10+int(cc.sum(1).argmin());return put((t[y%2*16:][:16][q//2*8:q//2*8+8,q%2*8:q%2*8+8]*m).astype(np.uint8))
    def WAY(x,y):
        for dx,dy,w in((0,1,(1,0)),(0,-1,(1,1)),(1,0,(0,0)),(-1,0,(0,1))):
            if region(n,x+dx,y+dy):return w
        return (1,0)
    bl={}
    def newblock(e,a):
        k=(tuple(e),a)
        if k not in bl:i=fm.pop(0);ME[i//512][i%512]=e;AT[i//512][i%512]=a;bl[k]=i;stat[1]+=1
        return bl[k]
    full=lambda i:[bool(path(int(v))) and px(int(v)).all() for v in ME[i//512][i%512][4:8]]
    for y in range(H_):
        for x in range(W_):
            i=int(d0[y,x])&1023;e=[int(v) for v in ME[i//512][i%512]]
            if n=='Evermere' and e[7]==9|5<<12:e[3]=int(ME[0][16][7]);e[7]=394 # a lamp foot with sand painted into it
            hit=[k for k in range(12) if path(e[k])]
            if not hit:continue
            if region(n,x,y):
                f=[skin(v,k%4) if k in hit else v for k,v in enumerate(e)]
                if n=='Evermere' and e[7]==394 and e[3]>>12==8:z=px(f[3]);f[3]=put(np.where(z>0,z,15).astype(np.uint8))
            elif any(region(n,x+a,y+b) for a in(-1,0,1) for b in(-1,0,1)) and all(full(i)) and not any(e[8:]):
                f=e[4:8]+[crumb(k,y) if n=='Willowmere' else loose(k,*WAY(x,y)) for k in range(4)]+[0]*4
            elif n=='Willowmere' and x==9 and 24<=y<=31 and not any(e[8:]):
                f=e[:8]+[crumb(k,y,px(e[4+k])>0) if path(e[4+k]) else 0 for k in range(4)]
            else:continue
            d[y,x]=newblock(f,int(AT[i//512][i%512]))|(int(d0[y,x])&~1023)
    # ---- bridges and steps in the stuff of the road
    order=sorted(range(10,10+len(cc)),key=lambda i:-pal[i].sum());lit,md,dk,ed_=order[0],order[len(order)//2],order[-1],15
    def cellput(x,y,z):                                 # a whole cell in the road's colours
        i=int(d0[y,x])&1023;d[y,x]=newblock([put(z[q//2*8:q//2*8+8,q%2*8:q%2*8+8].astype(np.uint8)) for q in range(4)]+[0]*8,int(AT[i//512][i%512]))|(int(d0[y,x])&~1023)
    def stairs_(l,r):
        z=np.zeros((16,16),int)
        for j in range(16):z[j]=[lit,md,md,ed_ if n!='Willowmere' else dk][j%4]
        if l:z[:,:4]=md;z[:,0]=ed_;z[:,3]=ed_;z[:,1]=lit
        if r:z[:,12:]=md;z[:,15]=ed_;z[:,12]=ed_;z[:,13]=lit
        return z
    if n!='Tidehaven':
        for y in range(H_):
            for x in range(W_):
                i=int(d0[y,x])&1023
                if i in(116,117,118):cellput(x,y,stairs_(i==116,i==118))
    if n=='Evermere':
        for y0,y1 in((13,15),(40,45)):
            for y in range(y0,y1+1):
                post=y in(y0,y1) or (y1-y0>3 and y==y0+3)
                for x in(28,29,30):
                    z=ix.copy()
                    if y==y1:z[14]=dk;z[15]=ed_
                    if y==y0:z[0]=ed_;z[1]=lit
                    if x!=29:                           # a low stone wall along the water
                        w=np.zeros((16,8),int);w[:]=md;w[:,0]=ed_;w[:,1]=lit;w[:,2]=lit;w[:,5]=dk;w[:,6]=ed_;w[:,7]=dk;w[7,1:6]=dk
                        if post:w[2:14]=lit;w[2]=ed_;w[13]=ed_;w[2:14,0]=ed_;w[2:14,7]=ed_;w[9:13,1:7]=md;w[8,1:7]=dk
                        if x==28:z[:,:8]=w
                        else:z[:,8:]=w[:,::-1]
                    cellput(x,y,z)
    if n=='Evermere':
        for y,fl_ in((12,0),(46,1)):
            for x in(28,29,30):
                i=int(d0[y,x])&1023;e=[int(v) for v in ME[i//512][i%512]];ov=[loose(q,1,fl_) for q in range(4)]
                sand=[path(e[4+q]) and px(e[4+q]).all() for q in range(4)]
                if any(e[8:]):continue
                f=[e[4+q] if sand[q] else e[q] for q in range(4)]+[ov[q] if sand[q] else e[4+q] for q in range(4)]+[0]*4;d[y,x]=newblock(f,int(AT[i//512][i%512]))|(int(d0[y,x])&~1023)
    if n=='Tidehaven':                                  # bands of pale slabs: around the fountain, along the street and the quay
        z=np.full((8,8),1);z[7]=3;z[:,7]=3;z[6,1:6]=2;z[1:6,6]=2;slab=put(z.astype(np.uint8));z=z.copy();z[2,2]=3;z[3,3]=dk;z[4,3]=3;z[4,4]=dk;z[5,5]=3;worn=put(z.astype(np.uint8));ln=set()
        cx,cy=65,51                                      # middle of the fountain, in halves of a cell
        for ty in range(26,72):
            for tx in range(24,112):
                dx,dy=abs(tx+.5-cx),abs(ty+.5-cy);o=max(dx,dy,(dx+dy)*.72)
                if 7.4<=o<8.4:ln.add((tx,ty))
                if ty in(36,41) and 28<=tx<108:ln.add((tx,ty))
                if ty==66 and 42<=tx<102:ln.add((tx,ty))
                if tx in(40,45) and (28<=ty<36 or 42<=ty<62):ln.add((tx,ty))
                if tx in(103,106) and 42<=ty<48:ln.add((tx,ty))
        cl={}
        for tx,ty in ln:cl.setdefault((tx//2,ty//2),[]).append((ty%2)*2+tx%2)
        for (x,y),qs in cl.items():
            if not region(n,x,y):continue
            i=int(d[y,x])&1023;e=[int(v) for v in ME[i//512][i%512]];ch=0
            for q in qs:
                for L in(1,0):
                    v=e[L*4+q]
                    if v&1023 and v>>12==8 and px(v).all() and (v&1023) in set(made.values()) and not(L==0 and e[4+q]):
                        e[L*4+q]=worn if (x*7+y*3+q)%11==0 else slab;ch=1
            if ch:d[y,x]=newblock(e,int(AT[i//512][i%512]))|(int(d0[y,x])&~1023)
    if n=='Willowmere':
        gp=np.array([[int(v) for v in q.split()] for q in git(pd+'/palettes/01.pal').decode().replace('\r','').split('\n')[3:19]]);green=[i for i in range(1,16) if gp[i][1]>gp[i][0]];br=[i for i in range(1,16) if gp[i][0]>gp[i][2]+24 and gp[i][0]>=gp[i][1]+16];print('greens',[(i,gp[i].tolist()) for i in green],'browns',[(i,gp[i].tolist()) for i in br])
        br=sorted(br,key=lambda i:gp[i].sum());mk={};mp_={g_:min(br,key=lambda i:abs(gp[i].sum()-gp[g_].sum()*.8)) for g_ in green}
        def brown(e):
            if e>>12!=1 or not e&1023:return e
            k=e&1023                                    # in place: only the bridge uses these pictures
            if k not in mk:
                users={i_ for i_ in ids if any(int(v)&1023==k for v in ME[i_//512][i_%512])};assert users<=own,(k,users-own)
                z=TI[k//512][k%512].copy();o_=z.copy()
                for a_,b_ in mp_.items():z[o_==a_]=b_
                TI[k//512][k%512]=z;mk[k]=1
            return e
        own={int(d0[y,x])&1023 for y in range(27,31) for x in range(50,55)}
        LW=[0xB001,0xB002,0xB003,0xB004];dry={27:{(50,0),(53,0),(53,1),(54,0),(54,1)},30:{(50,0),(50,1),(51,0),(53,1),(54,0),(54,1),(50,2),(50,3),(51,2),(53,3),(54,2),(54,3)}}
        for y in range(27,31):
            for x in range(50,55):
                i=int(d0[y,x])&1023;e=[brown(int(v)) for v in ME[i//512][i%512]]
                for q in range(4):
                    if (x,q) in dry.get(y,()) and e[q]>>12==2:e[q]=LW[q]
                ME[i//512][i%512]=e                     # these blocks are used by this bridge alone
    print('over old art',sum(1 for k in made.values() if (readpng(git((pd,sd)[k//512]+'/tiles.png'))[k%512].any() if k%512<len(readpng(git((pd,sd)[k//512]+'/tiles.png'))) else 0)));print(n,'free at start',stat[0]+len(free),'tiles',stat[0],'left',len(free),'blocks',stat[1],'left',len(fm),'colours',cc.astype(int).tolist(),edge.tolist())
    return dict(d=d,TI=TI,ME=ME,AT=AT,pal=pal,pd=pd,sd=sd,l=l,W=W_,H=H_)
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1] in('try','install'):
    for n in T:
        r=run(n);m=Map(T[n]['lay']);m.P.tiles=r['TI'][0];m.S.tiles=r['TI'][1];m.P.meta=r['ME'][0].ravel();m.S.meta=r['ME'][1].ravel();m.S.pals[8]=[tuple(int(v) for v in c) for c in r['pal']];m.cache={};m.render(r['d']).convert('RGB').save(f'/tmp/fr/pp_{n}.png')
        if sys.argv[1]=='install':
            r['d'].tofile(R+r['l']['blockdata_filepath']);
            for k,dd in((0,r['pd']),(1,r['sd'])):
                writepng(r['TI'][k],R+dd+'/tiles.png');r['ME'][k].astype('<u2').tofile(R+dd+'/metatiles.bin');r['AT'][k].astype('<u2').tofile(R+dd+'/metatile_attributes.bin')
            for dd in(r['sd'],):open(R+dd+'/palettes/08.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in r['pal']))
