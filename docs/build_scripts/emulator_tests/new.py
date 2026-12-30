from story import *
exec(open('shoot2.py').read().split("NB=json")[0].replace("Film('bot.gba','u.sav')","Bot('bot.gba','u.sav')").replace('from film import *',''))
import numpy as np,pickle,re
t=open('/home/claude/repo/include/constants/species.h').read()
import subprocess
N='CINDRITE CINDEROID OBSIDINOVA DEWLUNE TIDALUNE ABYSLUNE ASTROBUD FLORASTRA VERDASTRA'.split()
open('/tmp/sp.c','w').write('#include "constants/global.h"\n#include "constants/species.h"\nint a=SPECIES_CINDRITE;\n')
r=subprocess.run('cd /home/claude/repo && arm-none-eabi-gcc -Iinclude -include include/config/general.h -S -o - /tmp/sp.c | grep -A1 "^a:"',shell=True,capture_output=True,text=True);print(r.stdout,r.stderr[-300:])
BASE=int(re.search(r'\.word\s+(\d+)',r.stdout)[1]);SP={n:BASE+i for i,n in enumerate(N)};print(SP)
def cmd(c,*a):b.wr(SYM['gTestBox'],struct.pack('<5H',c,*(list(a)+[0]*4)[:4]));b.step(20)
o=[];cap=lambda:o.append(np.array(b.img().convert('RGB')))
