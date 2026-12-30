import sys;sys.path.insert(0,'/home/claude/w')
from act import *
from PIL import ImageFont
F=ImageFont.load_default(24);O2=build();S=5
def prot(g):
    im=Image.open(P.replace('male_',g+'_')+'normal.png') if g=='male' else Image.open(P.replace('multiverse_male_','multiverse_female_')+'normal.png')
    a=np.array(im);r=np.array(im.convert('RGBA'));r[a==0]=0;return Image.fromarray(r[:,:32])
W=Image.new('RGB',(1010,2*400),(28,32,48));D=ImageDraw.Draw(W)
for r,g in enumerate(('male','female')):
    y=r*400
    D.text((16,y+8),('Him' if r==0 else 'Her')+': normal look, then Nexus Cape front / back / side / run / bike',fill='white',font=F)
    L=[prot(g)]+[img(f,g) for f in(O2['normal'][0],O2['normal'][1],O2['normal'][2],O2['normal'][16],O2['machbike'][2])]
    for i,f in enumerate(L):
        x=10+i*166;D.rectangle((x,y+48,x+158,y+206),fill=(120,170,120));f=f.resize((160,160),0);W.paste(f,(x,y+46),f)
    D.text((16,y+212),'Surf / field move / fishing',fill='white',font=F)
    L=[img(f,g) for f in(O2['surfing'][0],O2['surfing'][4],O2['fieldmove'][4],O2['fishing'][3],O2['fishing'][8],O2['fishing'][11])]
    for i,f in enumerate(L):
        x=10+i*166;D.rectangle((x,y+242,x+158,y+392),fill=(120,170,120));f=f.crop((0,1,32,31)).resize((160,150),0);W.paste(f,(x,y+242),f)
W.save('/mnt/user-data/outputs/nexus_cape_costume.png')
