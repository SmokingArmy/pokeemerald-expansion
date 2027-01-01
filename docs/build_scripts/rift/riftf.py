import re,sys,random
from bot import *
s=open('/tmp/la_o.s').read();O={m[1]:int(m[2] or 0) for m in re.finditer(r'^((?:o|f)_\w+):\n\s+\.(?:word|space)\s+(\d+)',s,re.M)}
O={k:(0 if re.search(rf'^{k}:\n\s+\.space',s,re.M) else v) for k,v in O.items()};print(O)
b=Bot('bot.gba');b.step(60);skill=float(sys.argv[2]) if len(sys.argv)>2 else .6
for w in sys.argv[1]:
  for trial in range(int(sys.argv[3]) if len(sys.argv)>3 else 1):
    random.seed(trial+7);d=open(f'/tmp/r_{w}.st','rb').read();b.h.retro_unserialize(d,C.c_size_t(len(d)));b.step(5)
    pics=[]
    for _ in range(40):
        b.tap('A',4,30)
        if b.u32(SYM['sArena']):break
    b.step(60);A=b.u32(SYM['sArena']);pics.append(b.img());t=0;mn=999;hist=[]
    f8=lambda o:b.rd(A+o,1)[0];s16=lambda a:struct.unpack('<h',b.rd(a,2))[0];s32=lambda a:struct.unpack('<i',b.rd(a,4))[0]
    while b.u32(SYM['sArena']) and t<9000:
        st=f8(O['o_s'])
        if st==0:b.tap('A',4,10);t+=14;continue
        if st>=3:break
        F=[A+O['o_f']+i*O['f_z'] for i in range(5)];me=(s32(F[0]+O['f_x'])>>8,s32(F[0]+O['f_y'])>>8);hp=s16(F[0]+O['f_hp']);mn=min(mn,hp)
        foes=[((s32(f+O['f_x'])>>8)-me[0],(s32(f+O['f_y'])>>8)-me[1],s16(f+O['f_hp']),b.rd(f+O['f_b'],1)[0]) for f in F[1:] if b.rd(f+O['f_u'],1)[0]]
        k=[]
        if foes:
            dx,dy,_,bo=min(foes,key=lambda q:abs(q[0])+abs(q[1]));far=abs(dx)+abs(dy)
            toward=random.random()<skill
            if abs(dx)>6:k.append('RIGHT' if (dx>0)==(toward or far>60) else 'LEFT')
            elif abs(dy)>6:k.append('DOWN' if (dy>0)==(toward or far>60) else 'UP')
            if far<80:k.append(random.choice('ABLR'))
        b.step(6,k);t+=6
        if t in(300,302,304,306,308,310,600,606,612,1200,1206) or (foes and any(q[3] for q in foes) and len(pics)<5 and t%60<6):pics.append(b.img())
    st=f8(O['o_s']) if b.u32(SYM['sArena']) else -1
    b.step(140);pics.append(b.img());
    print(w,trial,'time',round(t/60,1),'wave',f8(O['o_w']),'hp',s16(A+O['o_f']+O['f_hp']),'of',s16(A+O['o_f']+O['f_mx']),'state',st)
    for _ in range(30):
        b.tap('A',4,40)
        if not b.u32(SYM['sArena']):break
    b.step(200);pics.append(b.img());b.tap('A',4,120);b.tap('A',4,150);pics.append(b.img());b.tap('A',4,120);b.tap('A',4,160);pics.append(b.img())
    if trial==0:
        pics=(pics[:5]+pics[-4:])[:9];S=Image.new('RGB',(3*360,3*240))
        for i,p in enumerate(pics):S.paste(p.resize((360,240),0),(i%3*360,i//3*240))
        S.save(f'/tmp/fr/rf_{w}.png')
