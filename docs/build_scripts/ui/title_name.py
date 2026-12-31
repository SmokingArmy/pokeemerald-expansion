import numpy as np
from PIL import Image
f='/home/claude/repo/graphics/title_screen_multiverse/background.16bpp'
import subprocess
d=np.frombuffer(subprocess.run(['git','-C','/home/claude/repo','show','a867ad22:graphics/title_screen_multiverse/background.16bpp'],capture_output=True).stdout,'<u2').reshape(160,240).copy()
rgb=np.stack([(d&31)*8,(d>>5&31)*8,(d>>10&31)*8],-1).astype(int)
# behind the old text: carry the wall's own columns through
T,B=144,157
for x in range(77,165):
    for y in range(T,B+1):
        k=(y-T+1)/(B-T+2);a,b=rgb[T-1,x],rgb[B+1,x]
        rgb[y,x]=a if k<.5 else b
Image.fromarray(rgb.astype(np.uint8)).crop((60,130,180,160)).resize((1440,360),0).save('/tmp/t0.png')
G={'©':['.#####.','#.....#','#..##.#','#.#...#','#.#...#','#..##.#','#.....#','.#####.'],
'2':['.####.','##..##','....##','...##.','..##..','.##...','##....','######'],
'0':['.####.','##..##','##..##','##..##','##..##','##..##','##..##','.####.'],
'6':['.####.','##..##','##....','#####.','##..##','##..##','##..##','.####.'],
'A':['..##..','.####.','##..##','##..##','######','##..##','##..##','##..##'],
'l':['##']*8,
'S':['.#####','##....','##....','.####.','....##','....##','....##','#####.'],
'm':['........','........','#######.','##.##.##','##.##.##','##.##.##','##.##.##','##.##.##'],
'o':['......','......','.####.','##..##','##..##','##..##','##..##','.####.'],
'k':['##....','##....','##..##','##.##.','####..','####..','##.##.','##..##'],
'e':['......','......','.####.','##..##','######','##....','##..##','.####.'],' ':['...']*8}
S='© 2026 AllSmoke';w=sum(len(G[c][0])+1 for c in S)-1
m=np.zeros((8,w),bool);x=0;st={}
for i,c in enumerate(S):
    g=G[c]
    for y in range(8):
        for k,v in enumerate(g[y]):m[y,x+k]=v=='#'
    st[i]=x;x+=len(g[0])+1
X=(240-w)//2;Y=145;print('width',w,'x',X)
out=np.zeros((160,240),bool);out[Y:Y+8,X:X+w]=m
o2=out.copy()
for dy in(-1,0,1):
    for dx in(-1,0,1):o2|=np.roll(np.roll(out,dy,0),dx,1)
rgb[o2]=(8,8,24)
nx=X+st[7]
for y,x in np.argwhere(out):
    r=y-Y
    if x<nx:c=(248,248,248) if r<5 else (200,208,240)
    else:
        t=(x-nx)/(X+w-1-nx);a=np.array([96,240,248]);b=np.array([248,120,240]);c=a*(1-t)+b*t
        c=c*.35+np.array([248]*3)*.65 if r<3 else c if r<6 else c*.86
    rgb[y,x]=c
for x in range(76,88):rgb[156,x]=(0,224,240)
for x in range(152,164):rgb[156,x]=(232,48,216)
q=(rgb.clip(0,248)//8);n=(q[...,0]|q[...,1]<<5|q[...,2]<<10).astype('<u2');n.tofile(f)
Image.fromarray(rgb.astype(np.uint8)).resize((1440,960),0).save('/tmp/t.png')
