"""Four of the LEAGUE and the CHAMPION: native pictures in clothes of their own"""
import numpy as np,colorsys
from PIL import Image
R='/home/claude/repo/graphics/'
def hue(pal,rules):
    o=[]
    for i,c in enumerate(pal):
        h,s,v=colorsys.rgb_to_hsv(*[q/255 for q in c])
        for a,b,s0,h2,ds,dv in rules:
            if i and (a<=h*360<=b if a<=b else h*360>=a or h*360<=b) and s>=s0:h,s,v=h2/360,min(1,s*ds),min(1,v*dv);break
        o.append(tuple(int(round(q*255))//8*8 for q in colorsys.hsv_to_rgb(h,s,v)))
    return o
WHO=dict(HARLAN=('pyramid_king_brandon','object_events/pics/people/frontier_brains/brandon',[(60,170,.2,28,.75,.95)],[(60,170,.15,28,.8,1)]),
 THORA=('arena_tycoon_greta','object_events/pics/people/frontier_brains/greta',[(190,250,.2,355,1.05,1)],[(180,250,.2,355,1.1,1)]),
 OSRIC=('palace_maven_spenser','object_events/pics/people/frontier_brains/spenser',[(35,60,.42,275,.75,.8)],[(340,20,.4,275,.8,.9)]),
 LUZIA=('dome_ace_tucker','object_events/pics/people/frontier_brains/tucker',[(290,350,.12,262,.8,.72)],[(255,320,.1,262,.9,1)]),
 ELARA=('elite_four_glacia','object_events/pics/people/elite_four/glacia',[(255,325,.12,150,.75,.95)],[(200,330,.1,150,.8,1.1)]))
def make(n):
    a,b,ra,rb=WHO[n];out=[]
    for f,r in((R+f'trainers/front_pics/{a}.png',ra),(R+f'{b}.png',rb)):
        i=Image.open(f);p=np.array(i.getpalette()[:48]).reshape(-1,3).tolist();p+=[[0,0,0]]*(16-len(p));q=hue(p,r);out.append((np.array(i),[tuple(p[0])]+q[1:]))
    return out
def save(a,pal,f):i=Image.fromarray(a.astype(np.uint8),'P');i.putpalette([int(v) for c in pal for v in c]);i.save(f,bits=4)
if __name__=='__main__':
    o=Image.new('RGB',(1500,420),(120,170,120))
    for k,n in enumerate(WHO):
        (a,p),(b,q)=make(n);print(n,a.shape,b.shape,a.max(),b.max())
        save(a,p,'/tmp/fr/x.png');o.paste(Image.open('/tmp/fr/x.png').convert('RGB').resize((256,256),0),(k*300,0));save(b,q,'/tmp/fr/x.png');o.paste(Image.open('/tmp/fr/x.png').convert('RGB').crop((0,0,96,32)).resize((288,96),0),(k*300,280))
    o.save('/tmp/fr/a.png')
