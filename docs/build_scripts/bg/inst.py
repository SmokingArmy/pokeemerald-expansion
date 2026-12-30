from bg import *
D=float(sys.argv[1]) if len(sys.argv)>1 else 1
P,a,idx=quant(load(D));BANK=[3,4,5,6,8,9,10,11,12,13];G='/home/claude/repo/graphics/multiverse_intro/'
t=(idx+1).reshape(20,30,8,8).transpose(0,2,1,3).reshape(160,240)
im=Image.fromarray(t.astype(np.uint8),'P');im.putpalette([i*16 for i in range(16) for _ in range(3)]+[0]*720);im.save(G+'choice_bg.png',bits=4)
m=np.zeros((32,32),np.uint16)
for i in range(600):m[i//30,i%30]=i|(BANK[a[i]]<<12)
m.tofile(G+'choice_bg_map.bin')
p=np.zeros((10,16),np.uint16)
for k in range(10):
    for j,c in enumerate(P[k]):r,g,b=(np.array(c)//8).astype(int);p[k,j+1]=r|g<<5|b<<10
p.tofile(G+'choice_bg_pal.bin')
