# ---- the hall without a floor: marble decks in a sea of clouds
import json
LV=json.load(open('/home/claude/w/flygym/level.json'));DOORS={}
MB=[C(c) for c in('f8f8f8','e8ecf4','d0d8e8','a8b4d0','7080a8')];GO=[C(c) for c in('fff0a8','f0c048','c08828','784818')];KK=C('302848');BL=[C(c) for c in('90c8f0','4890d8','2860a8')];RD=[C(c) for c in('f07058','c83848')]
def fl():
    a=np.zeros((16,16,3),np.uint8);a[:]=MB[1];a[15]=MB[2];a[:,15]=MB[2];a[0,:15]=MB[0];a[:15,0]=MB[0]
    for k in range(5):a[10-k,4+k]=MB[2]
    return a
FL=fl()
def deck(x0,y0,x1,y1,big=0):
    X0,Y0,X1,Y1=x0*16,y0*16,(x1+1)*16,(y1+1)*16;w=X1-X0
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):P.g[y*16:y*16+16,x*16:x*16+16]=FL
    P.ga[Y0:Y1,X0:X1]=1;LAND[Y0:Y1,X0:X1]=1
    def rim(i,c):P.g[Y0+i,X0+i:X1-i]=c;P.g[Y1-1-i,X0+i:X1-i]=c;P.g[Y0+i:Y1-i,X0+i]=c;P.g[Y0+i:Y1-i,X1-1-i]=c
    rim(0,KK);rim(1,GO[1]);rim(2,GO[0]);rim(3,GO[2]);rim(4,MB[3])
    # the hull below, a bowl with golden ribs
    n=26
    for j in range(n):
        ins=int(18*(j/n)**2.2)
        for x in range(X0+ins,X1-ins):
            u=(x-X0)%16;c=GO[1] if u==0 else GO[2] if u==1 else MB[1] if j<5 else MB[2] if j<13 else MB[3] if j<21 else MB[4]
            if j==0:c=KK
            if j in(8,9):c=BL[1] if j==8 else BL[2]
            if x in(X0+ins,X1-ins-1) or j==n-1:c=KK
            P.g[Y1+j,x]=c;P.ga[Y1+j,x]=1;CLIFF[Y1+j,x]=1
    # wings on both sides of the hull
    for s in(-1,1):
        for f,(L,y) in enumerate(((21,2),(17,7),(12,12))):
            for i in range(L):
                h=5 if i<L-6 else max(1,5-(i-L+6))
                for k in range(h):
                    x=(X0-1-i) if s<0 else (X1+i);yy_=Y1+y-3+k-int(i*.28)
                    if 0<=x<WW:
                        c=KK if k in(0,h-1) or i==L-1 else GO[0] if k==1 else GO[1] if i%5 else GO[2]
                        P.g[yy_,x]=c;P.ga[yy_,x]=1;CLIFF[yy_,x]=1
    CLIFF[Y0:Y1,X0:X1]=0
def pad(X,Y,on):
    T=P.g[Y:Y+16,X:X+16];y,x=np.mgrid[0:16,0:16];r=np.hypot(x-7.5,(y-7.5)*1.12)
    T[r<6.6]=KK;T[r<5.9]=GO[1];T[(r<5.9)&(x+y<13)]=GO[0];T[r<4.6]=KK;T[r<4]=C('f8f8f8') if on else BL[2]
    q=(r<4)&((np.degrees(np.arctan2(y-7.5,x-7.5))+r*34)%180<82);T[q]=BL[0] if on else MB[4]
    if on:T[(r>5.9)&(r<7.2)]=BL[0]
def base(X,Y):
    T=P.g[Y:Y+16,X:X+16];y,x=np.mgrid[0:16,0:16];m=(y>=6)&(np.abs(x-7.5)<6.2-(y<9)*1.6);T[m]=KK;m2=(y>=7)&(y<15)&(np.abs(x-7.5)<5.2-(y<9)*1.6);T[m2]=MB[2];T[m2&(x<7)]=MB[0];T[m2&(y>12)]=MB[4];T[(y>=9)&(y<11)&(np.abs(x-7.5)<5)]=GO[1]
    T[:7,6:10]=KK;T[:7,7:9]=GO[1];T[:7,7]=GO[0]
def vane(X,Y,d):                                           # a dial with a needle; it hangs over people
    y,x=np.mgrid[0:16,0:16];r=np.hypot(x-7.5,y-7.5);S=P.o[Y:Y+16,X:X+16];SA=P.oa[Y:Y+16,X:X+16]
    m=r<8;S[m]=KK;SA[m]=1;S[r<7.1]=GO[1];S[(r<7.1)&(x+y<13)]=GO[0];S[(r<7.1)&(x+y>18)]=GO[2];S[r<5.6]=KK;S[r<5]=C('f8f8f8')
    u,v={0:(x-7.5,7.5-y),1:(y-7.5,x-7.5),2:(x-7.5,y-7.5),3:(y-7.5,7.5-x)}[d]        # v runs along the needle
    a=(v>0)&(v<6.6)&(np.abs(u)<(6.6-v)*.62);b=(v<=0)&(v>-4.6)&(np.abs(u)<1.2);S[b]=BL[2];S[a]=RD[1];S[a&(u<0)]=RD[0]
for i,(a,b_,c,d) in enumerate(LV['P']):deck(a,b_,c,d)
# the carpet in front of the LEADER, the door mat at the entrance
x0,y0,x1,y1=LV['P'][-1];X=(x0+x1+1)*8;Y=(y0+1)*16+6
yy2,xx2=np.mgrid[0:HH,0:WW];d_=np.hypot((xx2-X+.5)/40,(yy2-Y-16)/22)
for r,c in((1,KK),(.95,GO[1]),(.86,KK),(.82,BL[1]),(.56,GO[1]),(.5,BL[2])):P.g[d_<r]=c
for s in(-1,1):                                            # a feather on both sides
    for k in range(9):
        x=int(X-.5+s*(3+k*2));yq=int(Y+17-k*.9);P.g[yq:yq+max(2,6-k//2),x:x+2]=MB[0]
x0,y0,x1,y1=LV['P'][0];mx=(x0+x1)//2;Y=(y1+1)*16
P.g[Y-13:Y-1,mx*16-14:mx*16+30]=KK;P.g[Y-12:Y-2,mx*16-13:mx*16+29]=GO[1];P.g[Y-10:Y-2,mx*16-11:mx*16+27]=RD[1];P.g[Y-10,mx*16-11:mx*16+27]=RD[0]
PADS=[(x,y,i) for i,q in enumerate(LV['pads']) for x,y in q];VAN=[((LV['P'][i][0]+LV['P'][i][2])//2,(LV['P'][i][1]+LV['P'][i][3]+1)//2) for i in LV['vanes']]
def kind(x,y,i):a,b_,c,d=LV['P'][i];return (1 if x==c else 0)+(2 if y==d else 0)
EX=45                                                      # looks that are swapped in; nobody ever sees this row
for k in range(4):                                         # lit pad for every kind of corner
    x,y,_=next((q for q in PADS if kind(*q)==k),(None,None,None))
    a,b_,c,d=LV['P'][0];sx,sy=(c if k&1 else a),(d if k&2 else b_)
    P.g[EX*16:EX*16+16,(1+k)*16:(2+k)*16]=P.g[sy*16:sy*16+16,sx*16:sx*16+16];P.ga[EX*16:EX*16+16,(1+k)*16:(2+k)*16]=1;LAND[EX*16:EX*16+16,(1+k)*16:(2+k)*16]=1;pad((1+k)*16,EX*16,1)
for k in range(4):
    X=(6+k)*16;P.g[EX*16:EX*16+16,X:X+16]=FL;P.ga[EX*16:EX*16+16,X:X+16]=1;LAND[EX*16:EX*16+16,X:X+16]=1;vane(X,EX*16,k)
for x,y,i in PADS:pad(x*16,y*16,0)
for x,y in VAN:base(x*16,y*16);P.col[y,x]=1;vane(x*16,y*16-16,LV['w0'])
