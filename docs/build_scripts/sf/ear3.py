exec(open('/home/claude/w/sf/art/ear2.py').read().split("import pickle;pickle")[0])
nb0=G('iz4umx',64);nb0=nb0.crop(nb0.getbbox());print(nb0.size)
a_=np.array(nb0).astype(int);d_=a_[:,:,:3].max(2)-a_[:,:,:3].min(2);nb=np.roll(fix(nb0),-1,0)
H_,W_=a_.shape[:2]
for y in range(H_):
    for x in range(W_):
        p=a_[y,x];Y,X=64-H_+y-1,(64-W_)//2+x
        if p[3]>127 and p[2]<130 and p[0]>8 and d_[y,x]<48 and nb[Y,X] in(1,2,3,4):nb[Y,X]=3 if p[2]>100 else 2 if p[2]>34 else 1
import pickle;pickle.dump(dict(nx=nx,lx=lx,om=om,nb=nb,lb=lb,ob=ob,PAL=PAL),open('/home/claude/w/sf/star.pkl','wb'))
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26);K=(40,44,60);V=(130,40,200)
exec(open('/home/claude/w/sf/art/sheet3.py').read().split("K=(40,44,60)\n")[1].split("\no=Image")[0])
o=Image.new('RGB',(1080,820),(238,243,246))
for i,(t,a,b_) in enumerate((('NEXSPARK',nx,nb),('LUMINEX',lx,lb),('OMNEXION',om,ob))):c(o,show(a,PAL),10+i*355,10,350,t,V,5,330);c(o,show(b_,PAL),10+i*355,410,350,'back',K,5,340)
o.save('/mnt/user-data/outputs/Star_Line_Final.png');o.save('/tmp/fr/a.png')
