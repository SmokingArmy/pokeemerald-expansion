from ow2 import *
def tight(a):q=np.argwhere(a>0);return a[q.min(0)[0]:q.max(0)[0]+1,q.min(0)[1]:q.max(0)[1]+1]
def sym(a,r0,r1,cols=None,side='L',keep=()):
    """mirror the better half over the best axis in rows r0..r1; keep = box that stays as drawn"""
    best=None;h,w=a.shape
    for c in range(2*(w//2)-8,2*(w//2)+6):                     # axis*2
        n=0;t=0
        for x in range(w):
            X=c-x
            if 0<=X<w and X>x and (cols is None or(cols[0]<=x and X<cols[1])):t+=r1-r0;n+=((a[r0:r1,x]>0)==(a[r0:r1,X]>0)).sum()+(a[r0:r1,x]==a[r0:r1,X]).sum()
        if t>(r1-r0)*8 and (best is None or n/t>best[0]):best=(n/t,c)
    c=best[1];o=a.copy()
    if c>=w:o=np.pad(o,((0,0),(0,c-w+1)));a=o.copy();w=o.shape[1]
    for x in range(w):
        X=c-x
        if 0<=X<w and ((X<x) if side=='L' else (X>x)) and (cols is None or(cols[0]<=min(x,X) and max(x,X)<cols[1])):o[r0:r1,x]=a[r0:r1,X]
    for y0,y1 in keep:
        for x in range(c//2-1,c-c//2+2):o[y0:y1,x]=a[y0:y1,x]
    return o,c
def shine(a,y0,y1,cx,rx,frm=2,to=3):
    cy=(y0+y1)/2;ry=(y1-y0)/2
    for y in range(y0,y1):
        for x in range(a.shape[1]):
            if a[y,x]==frm and ((x-cx)/rx)**2+((y-cy)/ry)**2<1:a[y,x]=to
G=[[one(j,i) for i in range(8)] for j in range(3)]
for j in(1,2):
    for i in(1,3,5):G[j][i]=one(j,i,G[j][i-1])
nx,lx,om=G
om[0],c0=sym(om[0],0,om[0].shape[0]);c1=c0
om[2],c2=sym(om[2],0,20);shine(om[2],8,17,c2/2-1.5,4.5)
lx[0],_=sym(lx[0],0,22,(0,20));lx[2],c3=sym(lx[2],0,lx[2].shape[0]);shine(lx[2],6,14,c3/2-1.5,5)
def gem(a,y,x,rows):
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch!='.':a[y+j,x+i]=int(ch,16)
gem(om[0],8,11,('..78..','..7c..','.77cb.','.7cbb.','77cbba','7cbbaa','fcbbaf','.fbaf.'))
gem(om[0],26,11,('77c8c7','77cbb7','7ccbba','7cbba9','.cbba.','..ba..'))
for x,X in((7,1),(20,-1)):om[0][17,x]=8;om[0][18,x+X]=11;om[0][18,x+2*X]=7;om[0][19,x+2*X]=12
gem(lx[0],7,7,('.78c.','.7cb.','77cbb','7cbba','fcbaf','.fbf.'))
def feet(a):
    for y in range(a.shape[0]-3,a.shape[0]):
        for x in range(a.shape[1]):
            if a[y,x] in(5,12) and (y+1>=a.shape[0] or a[y+1,x]==0) and a[y-1,x]==1:a[y,x]=0
    return a
def flipj(b,l,cut):return join(b,l[:,::-1],cut)
OD=[om[0],join(om[0],om[1],31)];OD.append(join(om[0],om[1][:,::-1],31))
OU=[om[2],join(om[2],om[3],35)];OU.append(join(om[2],om[3][:,::-1],35))
OS=[om[4],join(om[4],om[5],27),join(om[4],om[7][:,::-1],27)]
LD=[lx[0],join(lx[0],lx[1],22)];LU=[lx[2],join(lx[2],lx[3],22)];LS=[lx[4],join(lx[4],lx[5],20)]
for q in OD+OU+OS+LD+LU+LS:feet(q)
for q in OU[1:]:
    r=q[-15:];r[r==4]=1
def sway(a,rows):                               # the smoke leans one pixel, thicker shift at the tip
    o=np.pad(a,((0,0),(1,1)));s=o.copy();tail=np.isin(o,(4,9,10,11,12))
    for y in range(rows):s[y]=np.roll(o[y],1 if y<rows*.6 else 0)
    return s
if __name__=='__main__':
    print([a.shape for a in OD+OU+OS]);show([[*OD,*OU,*OS],[*LD,*LU,*LS,sway(nx[0],10)],[nx[0],nx[2],nx[4]]],6,'/tmp/his.png')
