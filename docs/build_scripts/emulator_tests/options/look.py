import sys;sys.path.insert(0,"/home/claude/emu")
import os,sys;os.chdir('/home/claude/emu')
os.environ.setdefault('ROMX','/home/claude/emu/bot.gba');os.environ.setdefault('SYMX','/home/claude/emu/bot.sym')
from bot import *
from PIL import Image
def load(f):
    b=Bot(os.environ['ROMX']);b.step(5);d=open(f,'rb').read();b.h.retro_unserialize(d,len(d));b.step(10);return b
def sheet(I,p='/tmp/fr/d.png',c=4,z=2):
    W=Image.new('RGB',(c*240*z,160*z*-(-len(I)//c)))
    for i,k in enumerate(I):W.paste(k.resize((240*z,160*z),0),(i%c*240*z,i//c*160*z))
    W.save(p)
def keys(b,q,I,gap=30):
    for k in q.split():
        b.tap(k,4,gap);I.append(b.img())
