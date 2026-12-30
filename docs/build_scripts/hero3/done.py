from fin2 import *
D={c:i for i,c in enumerate(CH)}
def holes(g):
    l,n=nd.label(g==0);n0=g.copy();edge=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1])
    for i in range(1,n+1):
        m=l==i
        if i not in edge and m.sum()<=7:n0[m]=C3
    return n0
def patch(g,R):
    for y,(i,s) in R.items():
        for k,c in enumerate(s):
            if c!=' ':g[y,14+i+k]=D[c]
def front(w):
    g=pickle.load(open(w+'f.pkl','rb'));lim=16 if w=='b' else 18
    for y in range(64):
        for x in range(64):
            if y<lim and x>28:g[y,x]=HR.get(g[y,x],g[y,x])
            elif y>=lim:g[y,x]=CL.get(g[y,x],g[y,x])
    if w=='b':patch(g,{8:(18,'332'),9:(16,'231322z2'),10:(12,'11y12Hh12z21z0'),11:(12,'01h00HHH00hz0'),12:(13,'1hW0HHH0Wh0'),13:(13,'0hWxHHHxWh0'),14:(13,'0hHHHHHHHh0'),15:(14,'.0hHhhHh0')})
    else:patch(g,{12:(14,'200h2Hh002'),13:(14,'1W0HHHH0W2'),14:(14,'1WxHHHHxW2'),15:(14,'2hHHHHHHh2'),16:(14,'12hHhhHh1')})
    return holes(specks(g,lambda x,y:y>=57 or 20<=y<=27))
if __name__=='__main__':
    BK={w:[holes(g) for g in build(w)] for w in 'bg'};FR={w:front(w) for w in 'bg'}
    g=BK['g'][2];
    for y in range(0,20):
        for x in range(64):
            if x<26 and x>12 and g[y,x]==W:g[y,x]=0
    W_=Image.new('RGB',(1500,800),(120,168,200));PL={'b':BOY,'g':GIRL}
    def put(g,x,y,z,p):W_.paste(Image.fromarray(np.array(p,np.uint8)[g]).resize((64*z,64*z),0),(x,y))
    for r,w in enumerate('bg'):
        put(FR[w],0,r*400+8,6,PL[w])
        for i,g in enumerate(BK[w]):put(g,390+i*275,r*400+90,4,PL[w])
    W_.save('/mnt/user-data/outputs/protagonist_battle_sprites.png')
    R_='/home/claude/repo/graphics/trainers/'
    def save(g,pal,p):
        im=Image.fromarray(g.astype(np.uint8),'P');im.putpalette(sum(map(list,pal),[])+[0]*720);im.save(p,bits=4)
    for n,w in(('brendan','b'),('may','g')):
        save(np.concatenate(BK[w]),PL[w],R_+f'back_pics/{n}.png');save(FR[w],PL[w],R_+f'front_pics/{n}.png')
        open(R_+f'palettes/{n}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in PL[w]))
