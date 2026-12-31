from ow_make import *
def png(p,fr):
    ix=np.concatenate(fr,1);im=Image.fromarray(ix.astype(np.uint8),'P');im.putpalette([v for c in P for v in c]+[0]*(720));im.save(p,bits=4)
for n,f in(('nexspark',NX),('luminex',LX),('omnexion',OM)):
    png(R+n+'/overworld.png',f)
    for s,Q in(('normal',P),('shiny',SH)):
        open(R+n+f'/overworld_{s}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in Q))
# line-up beside hero and native pokemon
def nat(n,i=0,h=32):
    p=R+n+'/overworld.png';im=Image.open(p);a=np.array(im);h=im.height;a=a[:,i*h:i*h+h]
    pal=rp(R+n+'/overworld_normal.pal') if os.path.exists(R+n+'/overworld_normal.pal') else [tuple(im.getpalette()[k*3:k*3+3]) for k in range(16)]
    return img(np.where(a==a[0,0],0,a),pal)
import os
W=Image.new('RGBA',(400,130),(120,190,110,255))
hero=Image.open('/home/claude/repo/graphics/object_events/pics/people/brendan/walking.png')
ha=np.array(hero)[:32,:32];hp=[tuple(hero.getpalette()[k*3:k*3+3]) for k in range(16)]
H=img(np.where(ha==ha[0,0],0,ha),hp)
def at(s,cx,by):
    b=s.getbbox();s=s.crop(b);W.alpha_composite(s,(cx-s.width//2,by-s.height))
for k,(s,x) in enumerate([(H,18),(img(NX[0]),46),(img(LX[0]),82),(img(OM[0]),132),(nat('umbreon'),180),(nat('dialga'),222),(nat('solgaleo'),268),(nat('rayquaza'),318)]):at(s,x,58)
for s,x in [(img(NX[2]),46),(img(LX[2]),82),(img(OM[3]),132),(img(NX[4]),190),(img(LX[4]),228),(img(OM[6]),280),(img(OM[0],SH),340)]:at(s,x,120)
W.resize((1600,520),0).save('/mnt/user-data/outputs/Star_Line_Overworld.png')
