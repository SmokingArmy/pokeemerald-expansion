import sys;sys.path[:0]=['/home/claude/w/cform']
from grid import show
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
G='/home/claude/repo/graphics/pokemon/'
N2=['kindrake','murklume','loomi','synarel','fizli','arcore']
def ld(n,f='anim_front.png'):
    a=np.array(Image.open(G+n+'/'+f))[:64].astype(int);p=[list(map(int,l.split())) for l in open(G+n+'/normal.pal').read().split('\n')[3:19] if l.strip()];return a,np.array(p[1:])
