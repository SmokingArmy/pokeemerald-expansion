import sys as _s;GO=len(_s.argv)>1
exec(open('/tmp/map.py').read())
import colorsys,subprocess
P['SchoolKidM']=sorted(NUM['057'])[0]
for n in('Cook','Chef'):P[n]='X_cook'
for n in('AquaMemberM','MagmaMemberM'):P[n]='X_agent_m'
for n in('AquaMemberF','MagmaMemberF'):P[n]='X_agent_f'
def cells(k):return [[q.copy() for q in r] for r in OF[k][0]]
def cook():
    c=cells('NPC_033_Sailor')
    for r in c:
        for q in r:
            for y in range(32):
                for x in range(32):
                    if q[y,x,3]<128:continue
                    v=q[y,x,:3]/255;h,s,l=colorsys.rgb_to_hsv(*v)
                    if (.5<h<.75 and s>.18) or ((h>.93 or h<.03) and s>.45 and y>18):   # blue trousers and collar, red tie: whites
                        g=min(1,.45+.6*l);q[y,x,:3]=[int(g*z) for z in(236,236,244)]
    return c
def agent(k):
    c=cells(k)
    for ri,r in enumerate(c):
        for q in r:
            head=[];m=q[...,3]>127;top=np.nonzero(m.any(1))[0][0]
            for y in range(32):
                for x in range(32):
                    if not m[y,x]:continue
                    v=q[y,x,:3].astype(int);R_,G_,B_=v
                    h,s,l=colorsys.rgb_to_hsv(*(v/255))
                    if l>.55 and .02<h<.11 and s>.15:q[y,x,:3]=(56,56,72) if l>.85 else (40,40,54);head.append((y,x))       # skin: mask and gloves
                    elif (h>.9 or h<.04) and s>.45 and l>.4:q[y,x,:3]=(152,88,232)             # the R and the trim: violet
            # two red eyes in the mask
            if ri<3 and head:
                f=[(y,x) for y,x in head if y<top+17];
                if f:
                    ys=sorted({y for y,x in f});ey=ys[len(ys)//2];xs=[x for y,x in f if y==ey];a,b=min(xs),max(xs);mid=(a+b)/2
                    E=[(a+1),(b-1)] if ri==0 else [a+1] if ri==1 else [b-1]
                    for x in E:
                        q[ey,x,:3]=(248,64,64);
                        if m[ey-1,x]:q[ey-1,x,:3]=(152,24,40)
    return c
OF['X_cook']=(cook(),True);OF['X_agent_m']=(agent('NPC_184_Rocket_Grunt_M'),True);OF['X_agent_f']=(agent('NPC_185_Rocket_Grunt_F'),True)
OR=[(0,0),(3,0),(1,0),(0,1),(0,3),(3,1),(3,3),(1,1),(1,3)]
ks=sorted(set(P.values()));SH={}
for k in ks:
    c=OF[k][0];f=[c[a][b_] for a,b_ in OR]
    if 'Nurse' in k:   # the bow
        w=np.zeros_like(f[0]);w[1:]=f[0][:-1];w[29:]=f[0][29:];f.append(w)
    SH[k]=np.concatenate(f,1)
col={k:frozenset(tuple(int(z)>>3 for z in v[:3]) for v in SH[k].reshape(-1,4) if v[3]>127) for k in ks}
assert max(map(len,col.values()))<=15,{k:len(v) for k,v in col.items() if len(v)>15}
# palettes that can hold more than one figure; black and near black count as one
wt={k:collections.Counter(tuple(int(z)>>3 for z in v[:3]) for v in SH[k].reshape(-1,4) if v[3]>127) for k in ks}
cnt_=collections.Counter(c_ for k in ks for c_ in col[k]);SKIN={c_ for c_,n in cnt_.items() if n>30 and max(c_)>14 and c_[0]>c_[2]+3}
print('skin',SKIN)
import functools
@functools.lru_cache(None)
def lab(c_):
    r=[((z/31+.055)/1.055)**2.4 if z/31>.04045 else z/31/12.92 for z in c_];X_=(.4124*r[0]+.3576*r[1]+.1805*r[2])/.9505;Y_=.2126*r[0]+.7152*r[1]+.0722*r[2];Z_=(.0193*r[0]+.1192*r[1]+.9505*r[2])/1.089
    f=lambda t:t**(1/3) if t>.008856 else 7.787*t+16/116
    return 116*f(Y_)-16,500*(f(X_)-f(Y_)),200*(f(Y_)-f(Z_))
@functools.lru_cache(None)
def dist(p,q):
    if (p in SKIN)!=(q in SKIN):return 99
    a_,b_=lab(p),lab(q);return ((a_[0]-b_[0])**2+1.3*(a_[1]-b_[1])**2+1.3*(a_[2]-b_[2])**2)**.5*.5
def absorb(pal,k,tol):
    """what the palette becomes with this figure in it, and what that costs"""
    pal=list(pal);cost=0;mp={}
    for c_,n in sorted(wt[k].items(),key=lambda e:-e[1]):
        j=min(range(len(pal)),key=lambda i:dist(pal[i],c_)) if pal else None
        if j is not None and dist(pal[j],c_)<=tol:mp[c_]=pal[j];cost+=dist(pal[j],c_)*n
        else:pal.append(c_);mp[c_]=c_
    return pal,cost/sum(wt[k].values()),mp
TOL=float(os.environ.get('TOL','7'));G=[]
BUSY={P[n] for n in 'Cook Woman1 Maniac Man4 Girl1 FatMan Boy1 Girl3 LittleBoy Man3 Girl2 NinjaBoy Boy2 BlackBelt Man1'.split()}
T2=float(os.environ.get('T2','13'))
for k in sorted(ks,key=lambda k:(k not in BUSY,-sum(I[n]['n'] for n in I if P[n]==k))):
    TOL=T2 if k in BUSY else float(os.environ.get('TOL','9'))
    best=None
    for g in G:
        pal,cost,mp=absorb(g[0],k,TOL)
        if len(pal)<=15:
            s_=cost+.25*(len(pal)-len(g[0]))
            if best is None or s_<best[0]:best=(s_,g,pal,mp)
    if best:best[1][0]=best[2];best[1][1].append(k);best[1][2][k]=best[3]
    else:
        pal,cost,mp=absorb([],k,.1);G.append([pal,[k],{k:mp}])
for g in G:
    for k in g[1]:
        s_=SH[k]
        for y,x in zip(*np.nonzero(s_[...,3]>127)):s_[y,x,:3]=[z*8 for z in g[2][k][tuple(int(z)>>3 for z in s_[y,x,:3])]]
print(len(ks),'figures',len(G),'palettes (were 81)');PG={k:i for i,g in enumerate(G) for k in g[1]}
# how many palettes can be on the screen at once
def peak(f):
    out=[]
    for n in reach:
        try:o=json.load(open(f'data/maps/{n}/map.json')).get('object_events') or []
        except Exception:continue
        o=[(e['x'],e['y'],ids.get(e.get('graphics_id'),e.get('graphics_id'))) for e in o if isinstance(e.get('x'),int)];b=0
        for x,y,_ in o:
            for ox,oy in((0,0),(8,0),(0,6),(8,6)):
                b=max(b,len({f(g) for a,c_,g in o if x-ox-2<=a<=x-ox+17 and y-oy-2<=c_<=y-oy+14 and g in I}))
        out.append((b,n))
    return sorted(out)[::-1][:6]
print('before',peak(lambda g:I[g]['pal']));print('after',peak(lambda g:PG[P[g]]))
low=lambda k:re.sub(r'[^a-z0-9]+','_',re.sub(r'^NPC_\d+_?','',k).lower().replace('x_','')).strip('_') or 'person'
NM={}
for k in ks:
    num=re.match(r'NPC_(\d+)',k);NM[k]=(('p'+num[1]+'_') if num else 'mv_')+low(k)
F=__import__('PIL.ImageFont',fromlist=['x']).truetype('/home/claude/tr/fonts/orb6.ttf',9)
U=sorted([n for n in I if I[n]['n']],key=lambda n:-I[n]['n']);W=Image.new('RGB',(12*156,7*112),(92,150,104))
from PIL import ImageDraw;d=ImageDraw.Draw(W)
for i,n in enumerate(U):
    X,Y=i%12*156,i//12*112;a=Image.fromarray(game(I[n])[0]).resize((80,80),0);b=Image.fromarray(SH[P[n]][:,:32]).resize((80,80),0);W.paste(a,(X-4,Y+4),a);W.paste(b,(X+66,Y+4),b);d.text((X+4,Y+90),n[:14]+' '+str(PG[P[n]]),font=F,fill=(255,255,255))

W.save('/tmp/fr/d.png')
if GO:
    D='graphics/object_events/pics/people/town/';os.makedirs(D,exist_ok=True);PD='graphics/object_events/palettes/'
    PL=[]
    for i,g in enumerate(G):
        p=sorted(g[0],key=sum);PL.append(p);open(PD+f'people_{i:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n115 197 164\r\n'+''.join('%d %d %d\r\n'%tuple(z*8 for z in c_) for c_ in p)+'0 0 0\r\n'*(15-len(p)))
    for k in ks:
        p=PL[PG[k]];ix={c_:j+1 for j,c_ in enumerate(p)};s=SH[k];a=np.zeros(s.shape[:2],np.uint8)
        for y,x in zip(*np.nonzero(s[...,3]>127)):a[y,x]=ix[tuple(int(z)>>3 for z in s[y,x,:3])]
        im=Image.fromarray(a);im.putpalette([115,197,164]+[z*8 for c_ in p for z in c_]+[0]*(45-3*len(p)));im.save(D+NM[k]+'.png',bits=4)
    cam=lambda k:'Town_'+''.join(w.capitalize() for w in NM[k].split('_'))
    fi='src/data/object_events/object_event_graphics_info.h';tt=open(fi).read()
    def fix(m):
        if m[1] not in P:return m[0]
        k=P[m[1]];b=m[0];b=re.sub(r'\.paletteTag = \w+',f'.paletteTag = OBJ_EVENT_PAL_TAG_PEOPLE_{PG[k]:02d}',b);return re.sub(r'\.images = \w+',f'.images = sPicTable_{cam(k)}',b)
    old=set(re.findall(r'\.images = (\w+)',tt));tt=re.sub(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_(\w+) = \{.*?\n\};',fix,tt,flags=re.S);open(fi,'w').write(tt)
    assert 'UNBOUND' not in tt
    ft='src/data/object_events/object_event_pic_tables.h';pt=open(ft).read();now=set(re.findall(r'\bsPicTable_\w+',tt))
    code=''.join(open(f).read() for f in glob.glob('src/*.c'))
    for x in old-now:
        if x in code:print('still in code',x);continue
        pt=re.sub(r'static const struct SpriteFrameImage '+x+r'\[\] = \{.*?\};\n\n?','',pt,flags=re.S)
    pt='// Everybody who lives in the towns: art of HeartGold, SoulSilver and Platinum, plus our own agents and cook\n'+''.join(f'static const struct SpriteFrameImage sPicTable_{cam(k)}[] = {{\n    overworld_ascending_frames(gObjectEventPic_{cam(k)}, 4, 4),\n}};\n\n' for k in ks)+pt;open(ft,'w').write(pt)
    fg='src/data/object_events/object_event_graphics.h';gt=open(fg).read();gone=[];L=[]
    for l in gt.split('\n'):
        m=re.match(r'const u\d+ (gObjectEvent(?:Pic|Pal)_\w+)\[\] = \w+\("([^"]+)"',l)
        if m and (m[2].startswith('graphics/object_events/pics/people/') or 'unbound_npc' in m[2]):
            if not re.search(r'\b'+m[1]+r'\b',pt+code) or 'UnboundNpc' in m[1]:gone.append(m[2]);continue
        L.append(l)
    gt='\n'.join(L);gt='// Townspeople\n'+''.join(f'const u32 gObjectEventPic_{cam(k)}[] = INCGFX_U32("{D}{NM[k]}.png", ".4bpp", "-mwidth 4 -mheight 4");\n' for k in ks)+''.join(f'const u16 gObjectEventPal_People{i:02d}[] = INCGFX_U16("{PD}people_{i:02d}.pal", ".gbapal");\n' for i in range(len(G)))+gt;open(fg,'w').write(gt)
    fm='src/event_object_movement.c';mt=open(fm).read();rows=re.findall(r'    \{gObjectEventPal_UnboundNpc\w+,.*?\},\n',mt);first=mt.index(rows[0]);
    for x in rows:mt=mt.replace(x,'')
    mt=mt[:first]+''.join(f'    {{gObjectEventPal_People{i:02d}, OBJ_EVENT_PAL_TAG_PEOPLE_{i:02d}}},\n' for i in range(len(G)))+mt[first:];open(fm,'w').write(mt)
    fh='include/constants/event_objects.h';ht=open(fh).read();rows=re.findall(r'#define OBJ_EVENT_PAL_TAG_UNBOUND_\w+.*\n',ht);first=ht.index(rows[0])
    for x in rows:ht=ht.replace(x,'')
    ht=ht[:first]+''.join(f'#define OBJ_EVENT_PAL_TAG_PEOPLE_{i:02d} 0x{0x1A00+i:04X}\n' for i in range(len(G)))+ht[first:];open(fh,'w').write(ht)
    allc=subprocess.run("grep -rhoE 'graphics/object_events/(pics/people|palettes)/[^\"]+' src data --include=*.h --include=*.c --include=*.s --include=*.inc",shell=True,capture_output=True,text=True).stdout
    dead=[g for g in set(gone) if g not in allc];print('old files removed',len(dead));subprocess.run(['git','rm','-q','--']+dead)
    print(len(gone),subprocess.run('grep -rniE "unbound" src/data/object_events src/event_object_movement.c include/constants/event_objects.h | head',shell=True,capture_output=True,text=True).stdout)
if not GO:
    o=json.load(open('data/maps/NeonCity/map.json'))['object_events'];o=[(e['x'],e['y'],ids.get(e['graphics_id'],e['graphics_id'])) for e in o]
    best=[]
    for x,y,_ in o:
        for ox,oy in((0,0),(8,0),(0,6),(8,6)):
            w=[g for a,c_,g in o if x-ox-2<=a<=x-ox+17 and y-oy-2<=c_<=y-oy+14 and g in I];best.append((len({PG[P[g]] for g in w}),len({I[g]['pal'] for g in w}),(x-ox,y-oy),w))
    m=max(best,key=lambda q:q[0]);print(m);print({g:I[g]['pal'][-4:] for g in m[3]})
