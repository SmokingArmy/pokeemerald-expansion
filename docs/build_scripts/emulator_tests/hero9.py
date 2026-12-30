exec(open('tide2.py').read().split("b.warp('Tidehaven_Gym',8,20,240)")[0])
sb=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='gSaveBlock2Ptr'][0]
vc=0x405B
b.flag(F_('FLAG_NEXUS_DEVICE'),1)
for g,x in((0,31),(1,31)):
    b.wr(b.u32(sb)+8,bytes([g]));b.var(vc,0);b.var(0x40A1,0);b.warp('Route103Coast',x,19,240);go('DOWN',2);b.step(60)
    for k in range(80):
        if not b.ow:break
        b.tap('A',4,30)
    for k in range(500):                       # until the Pokemon goes out
        b.step(2)
        if k>120 and k%4==0:b.tap('A',2,2)
        if k in(300,) :cap()
        if k%3==0:o.append(None);o[-1]=np.array(b.img().convert('RGB'))
        if F(0) in ACT:break
    L=len(o)
    for k in range(400):
        if b.ow and not b.lock:break
        b.tap('A',4,24)
    b.warp('Tidehaven',30,20,200);b.tap('START',4,90)
    for q in(0,0x1312 if 0 else 0x0213):
        b.var(vc,q)
        if q:b.tap('START',4,90)
        for _ in range(2):b.tap('DOWN',4,14)
        b.tap('A',4,200);cap();[b.tap('B',4,80) for _ in range(3)]
        b.step(60)
# only pictures that differ from the one before
P=[o[0]]
for q in o[1:]:
    if np.abs(q[60:112,:140].astype(int)-P[-1][60:112,:140]).mean()>4:P.append(q)
print(len(o),len(P));import pickle;pickle.dump(P,open('/tmp/hp.pkl','wb'))
W=Image.new('RGB',(6*242,((len(P[:48])+5)//6)*162))
for i,q in enumerate(P[:48]):W.paste(Image.fromarray(q),(i%6*242,i//6*162))
W.save('/tmp/fr/he.png')
