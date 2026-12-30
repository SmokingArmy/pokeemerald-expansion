import sys;sys.path.insert(0,'/home/claude/w')
from lake import *
im=T.render(out.astype('<u2'));im.resize((im.width*2,im.height*2),0).save('/home/claude/w/lk.png')

print(len(sprites),(out<0).sum())
