from front import *
R='/home/claude/repo/graphics/trainers/'
B=[boyf()]+[back(k) for k in(3,0,1,2)];G=[girlf()]+[girl(k) for k in(3,0,1,2)]
for L in(B,G):
    for g in L:                                         # nothing may wrap around the edge or float alone
        l,n=nd.label(g>0,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;g[(l>0)&(s[l]<12)]=0
for n,L,p,f in(('brendan',B,PB,'boy.pal'),('may',G,PG,'girl.pal')):
    for a,q in((L[0],'front_pics/'),(np.concatenate(L[1:]),'back_pics/')):
        i=Image.fromarray(a.astype(np.uint8));i=Image.fromarray(a.astype(np.uint8),'P');i.putpalette([v for c in p for v in c]);i.save(R+q+n+'.png',bits=4)
    open(R+'palettes/'+n+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in p))
show(B,'/tmp/fr/s1.png',PB,6);show(G,'/tmp/fr/s2.png',PG,6)
a,b=Image.open('/tmp/fr/s1.png'),Image.open('/tmp/fr/s2.png');w=Image.new('RGB',(1920,768));w.paste(a,(0,0));w.paste(b,(0,384));w.save('/tmp/fr/s.png')
