from lib import *
import pickle,colorsys,os
R=pickle.load(open('f.pkl','rb'));G='/home/claude/repo/graphics/pokemon/';NM=('nexling','nexion','omnexion')
def shiny(c):   # white-gold nova: dark armour turns deep teal, pink light turns gold, galaxy turns crimson
    h,l,s=colorsys.rgb_to_hls(*[v/255 for v in c])
    i=[tuple(p) for p in PAL.astype(int)].index(tuple(int(v) for v in c))
    if i in(2,3,4,5):h,s=.50,min(1,s*1.9)
    elif i in(8,9,10):h={8:.07,9:.12,10:.15}[i];s=1;l={8:.34,9:.52,10:.74}[i]
    elif i in(11,12,14,15):h=(h+.27)%1
    elif i==13:h=.11;s=1;l=.62
    return tuple(min(248,int(round(v*255/8))*8) for v in colorsys.hls_to_rgb(h,l,s))
N=[tuple(int(v) for v in c) for c in PAL];SHN=[N[0]]+[shiny(c) for c in N[1:]]
def wp(p,P):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P))
def sv(p,o,P=N,bits=4):
    im=Image.fromarray(o.astype(np.uint8),'P');im.putpalette([v for c in P for v in c]);im.save(p,bits=bits)
def feet(a):
    xs=np.where(a[-4:]>0)[1];return int(round((xs.min()+xs.max())/2))
def seat(a,n,by):x=n//2-feet(a);x=max(0,min(x,n-a.shape[1]));return on(n,n,a,by,x)
def legs2(f,st,by,c,h=7,w=7):   # the other foot forward
    o=f.copy();q=st[by-h:by,c-w:c+w][:,::-1];tail=f[by-h:by];o[by-h:by,c-w:c+w]=0;m=q>0;o[by-h:by,c-w:c+w][m]=q[m]
    return o
def glow(a):
    o=a.copy();o[a==9]=10;o[a==8]=9;return o
def sway(a):     # second battle frame: breath in the shoulders, the planet and crystal float, rings flare
    b=a.copy();ys,xs=np.where(a>0);t=ys.min();H=ys.max()-t+1;o=np.zeros_like(a);l,n=label(a>0,np.ones((3,3)));sz=np.bincount(l.ravel());sz[0]=0;main=l==sz.argmax();b[~main]=0
    for y in range(64):
        fr=(y-t)/H;s=1 if fr<.40 else 0
        o[y]=np.roll(b[y],s)
    for j in range(1,n+1):
        if j!=sz.argmax():q=np.roll(np.where(l==j,a,0),-2,0);o=np.where(q>0,q,o)
    return glow(o)
if __name__=='__main__':
    PR=[]
    for s,n in enumerate(NM):
        d=G+n+'/';os.makedirs(d,exist_ok=True);r=R[s];f=on(64,64,r['front'],62 if s else 58);b=on(64,64,r['back'],64)
        sv(d+'anim_front.png',np.concatenate([f,sway(f)]));sv(d+'back.png',b)
        for k,P in(('normal',N),('shiny',SHN)):wp(d+k+'.pal',P);wp(d+f'overworld_{k}.pal',P)
        if s<2:F=[seat(a,32,32) for a in r['ow']]
        else:
            di,ds,ui,us,li,ls=[seat(a,64,62) for a in r['ow']];mi=lambda a:a[:,::-1];L=[li,ls,ls]
            F=[di,ds,legs2(di,ds,62,32),ui,us,legs2(ui,us,62,32)]+L+[mi(a) for a in L]
            def al(a):
                o=glow(a);l,c=label(a>0,np.ones((3,3)))
                for j in range(1,c+1):
                    m=l==j
                    if m.sum()<30:q=np.roll(np.where(m,a,0),-1,0);o[m]=0;o=np.where(q>0,q,o)
                return o
            F+=[al(di),al(ui),al(li),mi(al(li))]
        sv(d+'overworld.png',np.concatenate(F,1));I=[on(32,32,a,31) for a in r['icon']];sv(d+'icon.png',np.concatenate(I))
        fp=np.zeros((16,16),np.uint8)
        for y,x in [(3,4),(3,7),(3,8),(3,11),(4,4),(4,7),(4,8),(4,11),(6,5),(6,10),(7,4),(7,7),(7,8),(7,11),(8,4),(8,7),(8,8),(8,11),(9,5),(9,10),(10,6),(10,9),(11,7),(11,8)]:fp[y,x]=1
        im=Image.fromarray(fp,'P');im.putpalette([255,255,255,0,0,0]);im.save(d+'footprint.png',bits=1)
        ys,xs=np.where(f>0);print(n,ys.min(),ys.max(),np.where(b>0)[0].min());PR.append((f,sway(f),b,F,I))
    wp(G+'icon_palettes/pal6.pal',N)
    W=Image.new('RGB',(1560,1000),(120,176,120))
    for s,(f,g,b,F,I) in enumerate(PR):
        for i,(a,P) in enumerate(((f,N),(g,N),(f,SHN),(b,SHN))):W.paste(img(a,3,P=np.array(P)),(i*195,s*200))
        for i,a in enumerate(F[:6] if s<2 else []):W.paste(img(a,4),(790+i*125,s*200+30))
    for i,a in enumerate(PR[2][3]):W.paste(img(a,3),((i%8)*195,600+(i//8)*200))
    W.save('/tmp/fr/c5.png')
