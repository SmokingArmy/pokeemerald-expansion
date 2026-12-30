from bot import *
import numpy as np
from PIL import Image
b=Bot('bot.gba');b.step(300);b.tap('START',6,150);S=[]
ref=np.array(Image.open('pick.png').convert('RGB').crop((14%8*240,160,14%8*240+240,320))).astype(int)
for i in range(60):
    b.tap('A',6,60);a=np.array(b.img().convert('RGB')).astype(int)
    if abs(a-ref)[:110].mean()<2:print('choice',i);break
b.step(150);S.append(b.img());b.step(4,['DOWN'])
for k in range(18):
    b.step(3)
    S.append(b.img())
b.step(100);S.append(b.img());b.tap('A',6,120);S.append(b.img())
W=Image.new('RGB',(6*240,4*160))
for i,s in enumerate(S[:24]):W.paste(s.convert('RGB'),(i%6*240,i//6*160))
W.save('/tmp/fr/sl.png');G_=S[19].convert('RGB')
src=Image.open('/mnt/user-data/uploads/79ca779a-image.png').convert('RGB')
F=Image.new('RGB',(1450,980),(120,169,200));S[0].convert('RGB').save('/tmp/fr/A.png');G_.save('/tmp/fr/B.png');F.paste(S[0].convert('RGB').resize((720,480),0),(0,0));F.paste(G_.resize((720,480),0),(730,0))
import sys;sys.path.insert(0,'/home/claude/w/hero2')
t=Image.open('/tmp/fr/ta.png')
F.paste(src.crop((105,38,312,422)).resize((259,480)),(60,490));F.paste(t.crop((20,0,420,720)).resize((267,480),0),(380,490))
F.paste(src.crop((82,452,300,862)).resize((255,480)),(790,490));F.paste(t.crop((515,0,915,765)).resize((251,480),0),(1110,490));F.save('/tmp/fr/pk.png');F.save('/mnt/user-data/outputs/protagonist_front_sprites.png')
