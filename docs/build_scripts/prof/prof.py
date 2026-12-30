from PIL import Image
import numpy as np
a=np.array(Image.open('/mnt/user-data/uploads/585fca70-image.png').convert('RGBA'))[...,:3].astype(int)
PAL=[(112,160,136),(16,8,24),(64,64,96),(104,108,144),(152,160,192),(112,72,64),(216,152,112),(248,208,184),(144,140,184),(204,204,228),(240,240,252),(24,120,144),(40,208,224),(200,32,104),(32,36,56),(60,68,96)]
OUT,H1,H2,H3,S0,S1,S2,C1,C2,C3,T,C,M,N1,N2=range(1,16)
def cell(r,c):
    q=a[1+32*r:32+32*r,1+25*c:25+25*c];g=np.zeros((31,24),int)
    top=np.where((abs(q-np.array([88,144,88])).sum(2)>20).any(1))[0][0]
    for y in range(31):
        for x in range(24):
            p=tuple(q[y,x]);R,G,B=p
            if abs(R-88)+abs(G-144)+abs(B-88)<20:continue
            head=y-top<15 if r in(0,) else y-top<16
            if sum(p)<30:v=OUT
            elif p==(47,46,47):v=H1
            elif abs(R-G)<9 and G-B in range(4,20):v={176:H3,144:H2,112:H1}.get(R,H2)
            elif B>=R and sum(p)>400:v=C3 if R>=230 else C2 if R>=200 else C1
            elif G<60 and R>80:v=M
            elif R-G>60 and G<100 and B<100 and R>140:v=M
            elif R>=240:v=S2
            elif R in(216,208,207):v=S1
            elif R>140 and B<100:v=N2 if R>180 else N1
            else:v=S0
            if not head:
                if v in(H1,H2,H3):v=C1
                if v==S0 and y>=27:v=N1
            g[y,x]=v
    # coat hem in teal
    for x in range(24):
        ys=[y for y in range(20,31) if g[y,x] in(C1,C2,C3)]
        if ys and ys[-1]>=24 and g[ys[-1],x]==C1:g[ys[-1],x]=T
    # cyan forelock
    if r==1:L=[(6,2),(7,3),(8,4),(8,5),(9,6),(9,7)]
    elif r==2:L=[(9,2),(8,3),(7,4),(7,5),(6,6),(6,7)]
    elif r==3:L=[(14,2),(15,3),(16,4),(16,5),(17,6),(17,7)]
    else:L=[]
    for x,dy in L:
        for k,v in((0,C),(1 if r!=3 else -1,T)):
            if g[top+dy,x+k] in(H1,H2,H3):g[top+dy,x+k]=v
    return g
def frame(r,c):
    f=np.zeros((32,32),int);f[1:32,4:28]=cell(r,c);return f
F=[frame(1,0),frame(0,0),frame(2,0),frame(1,1),frame(1,2),frame(0,1),frame(0,2),frame(2,1),frame(2,2)]
S=np.concatenate(F,1)
if __name__=='__main__':
    im=Image.fromarray(S.astype(np.uint8),'P');im.putpalette(sum(map(list,PAL),[])+[0]*720);im.save('professor.png',bits=4)
    q=np.array(PAL,np.uint8);q[0]=(120,150,170)
    W=Image.new('RGB',(1600,560),(120,150,170));W.paste(Image.fromarray(q[S[:,:160]]).resize((1600,320),0),(0,0))
    g=Image.open('/home/claude/repo/graphics/object_events/pics/people/multiverse_test/multiverse_male_normal.png').crop((0,0,96,32)).convert('RGB');W.paste(g.resize((576,192),0),(0,340))
    g=Image.open('/home/claude/repo/graphics/object_events/pics/people/scientist_1.png').crop((0,0,48,32)).convert('RGB');W.paste(g.resize((288,192),0),(600,340))
    W.paste(Image.fromarray(q[S[:,:96]]).resize((576,192),0),(920,340));W.save('/tmp/fr/pr.png')
