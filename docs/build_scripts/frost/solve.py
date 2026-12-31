"""can every snowball reach its crack, and how many pushes does it take?"""
import pickle,sys
from collections import deque
z=pickle.load(open('/home/claude/w/frost/pass.pkl','rb'));g=z['g'];W,H=z['W'],z['H']
fr=lambda x,y:0<=x<W and 0<=y<H and (int(g[y,x])>>10&3)==0 and int(g[y,x])>>12==3
CR={57:0,43:1,25:2}
def region(p,ball,done):
    S={p};q=[p]
    while q:
        x,y=q.pop()
        for c in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if c not in S and c!=ball and (fr(*c) or c in done):S.add(c);q.append(c)
    return S
done=set();start=(28,70)
for i,(b0,cy) in enumerate(zip(((30,61),(22,50),(40,34)),(57,43,25))):
    print('ball',i,b0,'free',fr(*b0));st=(b0,min(region(start,b0,done)));D={st:[]};q=deque([st]);win=None;stuck=0
    while q:
        b,p=q.popleft();R=region(p,b,done)
        for dx,dy,n in((1,0,'E'),(-1,0,'W'),(0,1,'S'),(0,-1,'N')):
            if (b[0]-dx,b[1]-dy) not in R:continue
            x,y=b
            while fr(x+dx,y+dy):x+=dx;y+=dy
            if y+dy==cy and dy==-1:
                path=D[b,p]+[n];win=win or (path,(x+dx,cy));continue
            if (x,y)==b:continue
            s=((x,y),min(region((b[0]-dx,b[1]-dy),(x,y),done)))
            if s not in D:D[s]=D[b,p]+[n];q.append(s)
    print(' win',win,'states',len(D))
    if win:done.add(win[1]);start=win[1]
print('north exit',(28,5) in region(start,None,done),'south part reaches crack without ball',(28,5) in region((28,70),None,set()))
