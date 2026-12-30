# pink / blue tips on the hair of the portraits, like the battle sprites
from PIL import Image
import numpy as np,subprocess,io
N=['neutral','happy','surprised','angry','sad','determined']
y,x=np.mgrid[:64,:64]
z=np.array([0,2,3,1])[y%4]
R={'girl':((x+z//2<=11)&(y>=29+(x//3))&(y<=43)&((y<40)|(x<=8)),(x>=12)&(x<=19)&(y>=48-(x%3)*2+(x>16)*2)&(y<=58),(x>=3)&(x<=10-(y-20)//2)&(y>=20)&(y<=25)),
   'boy':((x+z<=11)&(y>=17)&(y<=22),(x+z<=11)&(y>=27)&(y<=33),(x+(12-y)<=18)&(x>=12)&(x<=17-(y%2))&(y>=8)&(y<=12))}
M={'girl':{9:12,8:10,4:7},'boy':{8:12,7:10,5:10}}
for g in R:
    for n in N:
        p=f'graphics/mugshots/{g}_{n}.png';im=Image.open(io.BytesIO(subprocess.run(['git','show','afe8a2c1b:'+p],capture_output=True).stdout));a=np.array(im)
        m=R[g][0]|R[g][1]|R[g][2];b=a.copy()
        for s,t in M[g].items():b[m&(a==s)]=t
        o=Image.fromarray(b,'P');o.putpalette(im.getpalette());o.save(p,bits=4)
