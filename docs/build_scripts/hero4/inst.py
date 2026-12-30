from tall2 import *
R='/home/claude/repo/graphics/multiverse_intro/'
def save(g,P,p):
    im=Image.fromarray(g.astype(np.uint8),'P');im.putpalette(sum(map(list,[(120,168,200)]+P),[])+[0]*720);im.save(p,bits=4)
    open(p.replace('.png','.pal'),'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in [(120,168,200)]+P))
W_=Image.new('RGB',(1000,790),(120,168,200))
for i,(w,n) in enumerate((('b','boy'),('g','girl'))):
    g=np.load(w+'w.npy');up=27 if w=='b' else 33
    ys=np.where((g>0).any(1))[0];hp,bp=pals(w)
    H=np.zeros((32,64),int);h=g[ys[0]:up];H[32-len(h):]=h;B=np.zeros((96,64),int);b=g[up:ys[-1]+1];B[:len(b)]=b;print(n,len(h),len(b))
    save(H,hp,R+n+'_head.png');save(B,bp,R+n+'_body.png')
    W_.paste(Image.fromarray(rgb2(g,up,w)).resize((448,g.shape[0]*7),0),(i*500,0))
W_.save('/tmp/fr/ta.png')
