cd /home/claude/emu; bash mk.sh; python3 t2f.py | tail -2; cp o.png o1.png; python3 t3.py | tail -4; python3 -c "
from PIL import Image
a=Image.open('o1.png');n=a.height//160;W=Image.new('RGB',(960,640));f=lambda k:a.crop((k%6*240,k//6*160,k%6*240+240,k//6*160+160))
for i,k in enumerate(((n*6)-60+16,(n*6)-32,(n*6)-27,(n*6)-14)):W.paste(f(k).resize((480,320),0),(i%2*480,i//2*320))
W.save('c1.png');Image.open('o.png').crop((0,0,960,320)).resize((1440,480),0).save('c2.png')"
