exec(open('tide2.py').read().split("b.warp('Tidehaven_Gym',8,20,240)")[0])
sb=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='gSaveBlock2Ptr'][0];g=int(sys.argv[1]);col=int(sys.argv[2],16)
vc=int(re.search(r'^vc=(\w+)',open('hero9.py').read(),re.M)[1],16);b.wr(b.u32(sb)+8,bytes([g]));b.var(vc,col);b.flag(F_('FLAG_NEXUS_DEVICE'),1);b.warp('Route103Coast',31,19,240);go('DOWN',2);b.step(60)
for k in range(80):
    if not b.ow:break
    b.tap('A',4,30)
P=[]
for k in range(560):
    b.step(2)
    if k>120 and k%4==0:b.tap('A',2,2)
    if k%2==0:
        q=np.array(b.img().convert('RGB'))
        if not P or np.abs(q[50:112,:].astype(int)-P[-1][50:112]).mean()>2:P.append(q)
import pickle;pickle.dump(P,open('/tmp/h12_%d_%x.pkl'%(g,col),'wb'));print(len(P))
