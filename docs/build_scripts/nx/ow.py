from front import *
def orb(A,x,y,s=.5):tail_star(A,x,y,s)
def E(A,pts,c):   # exact game pixels, laid over the drawing
    A.px=getattr(A,'px',[])+[(x,y,c) for x,y in pts]
def pxmap(A,x0,y0,rows):
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch!='.':E(A,[(x0+i,y0+j)],int(ch,16))
EAR='M 184 190 C 160 160 128 118 118 54 C 164 74 214 116 232 164 Z'
def legs(A,step,back,cx=240):
    for s in(-1,1):
        up=(step==1 and s<0) or (step==2 and s>0);dy=-20 if up else 0;x=cx+s*24
        A.part(limb([(x,362,25),(x+s*9,405+dy*.6,20),(x+s*8,432+dy,14)]),BODY,10)
        galaxy(A,limb([(x+s*8,438+dy,15),(x+s*10,456+dy,18)]),9);A.raw(strip(x+s*8,430+dy,10,0,17),11)
def down(step=0,back=False):
    A=Art(10);b=-8 if step else 0;sw={0:0,1:1,2:-1}[step]
    def tail():
        m=-1 if back else 1
        A.part(limb([(240+m*16,368,17),(240+m*82,392+b,17),(240+m*128,350+b,13),(240+m*134,296+b,9)]),BODY,9)
        galaxy(A,limb([(240+m*120,362+b,13),(240+m*129,340+b,13),(240+m*134,296+b,9)]),8);n=len(A.L);orb(A,240+m*138,250+b,.52)
        if m<0:A.L[n:]=[(AF.scale(g,-1,1,origin=(102,250)),c) for g,c in A.L[n:]]
    if not back:tail()
    legs(A,step,back)
    n=len(A.L)
    A.part(blob([(204,290),(276,290),(272,340),(276,376),(240,392),(204,376),(208,340)]),BODY,14)
    if not back:A.raw(ell(240,360,15,20),4)
    for s in(-1,1):
        d=s*sw*12;a=limb([(240+s*62,288,18),(240+s*90,322+d*.4,16),(240+s*88,350+d,13)]);A.part(a,BODY,9);galaxy(A,limb([(240+s*88,356+d,14),(240+s*82,378+d,10)]),8);A.raw(strip(240+s*88,346+d,10,0,15),11)
    if not back:core(A,240,326,17)
    m=bez('M 240 246 C 290 244 326 246 344 214 C 360 246 352 272 332 288 C 316 312 288 306 272 318 C 258 330 222 330 208 318 C 192 306 164 312 148 288 C 128 272 120 246 136 214 C 154 246 190 244 240 246 Z') if not back else bez('M 240 236 C 290 236 326 242 344 210 C 362 246 352 276 334 290 C 322 316 296 316 284 336 C 268 350 256 352 240 372 C 224 352 212 350 196 336 C 184 316 158 316 146 290 C 128 276 118 246 136 210 C 154 242 190 236 240 236 Z')
    galaxy(A,m,18)
    for s in(-1,1):
        e=bez(EAR);i=bez('M 188 170 C 170 146 148 114 138 82 C 168 98 198 124 212 156 Z')
        if s>0:e,i=(AF.scale(g,-1,1,origin=(240,0)) for g in(e,i))
        A.part(e,BODY,12)
        if back:A.raw(strip(240+s*78,118,12,s*38,40).intersection(e),11)
        else:A.raw(i,8);A.raw(i.buffer(-6),9)
    A.part(bez('M 170 200 C 168 156 200 138 240 138 C 280 138 312 156 310 200 C 310 236 276 262 240 268 C 204 262 170 236 170 200 Z'),BODY,15)
    if not back:A.raw(bez('M 196 246 C 214 258 228 264 240 266 C 252 264 266 258 284 246 C 260 252 220 252 196 246 Z'),4)
    if back:tail()
    A.L[n:]=[(AF.translate(g,0,b),c) for g,c in A.L[n:]] if not back else [(AF.translate(g,0,b),c) for g,c in A.L[n:]]
    o=int(b/10*1.01) if b else 0
    A.px=[]
    if not back:pxmap(A,18,16+(-1 if b else 0),[".....cb.....","....c33b....","....beeb....","1....bb....1",".11......11.",".ee1....1ee.",".e7e1..1e7e.","..ede11ede.."])
    else:pxmap(A,23,29+(-1 if b else 0),["7.","..",".."])
    return A
def left(step=0):
    A=Art(10);b=-8 if step else 0
    sp={0:((-4,0),(10,0)),1:((-34,0),(38,-8)),2:((26,-10),(-24,0))}[step]
    def leg(dx,dy,far):
        x=236+(8 if far else 0);R=(1,2,3,4) if far else BODY
        A.part(limb([(x,364,25),(x+dx*.45-4,404,19),(x+dx+8,434+dy,14)]),R,10);galaxy(A,limb([(x+dx+8,438+dy,14),(x+dx+2,454+dy,17),(x+dx-20,460+dy,12)]),9);A.raw(strip(x+dx+8,430+dy,10,0,17),11)
    A.part(limb([(262,366,18),(322,396+b,17),(364,352+b,13),(378,290+b,9)]),BODY,9);galaxy(A,limb([(357,364+b,13),(366,340+b,13),(378,290+b,9)]),8);orb(A,388,240+b,.52)
    leg(*sp[1],True)
    n=len(A.L)
    s=(0,18,-18)[step];a=limb([(214,292,16),(186+s*.5,326,14),(170+s,344,12)]);A.part(a,(1,2,3,4),9);galaxy(A,limb([(166+s,346,13),(146+s,340,9)]),8)
    A.part(blob([(204,288),(262,288),(270,335),(274,374),(240,390),(210,374),(214,335)]),BODY,14);k=len(A.L)
    A.L[n:]=[(AF.translate(g,0,b),c) for g,c in A.L[n:]];leg(*sp[0],False);n=len(A.L)
    core(A,207,326,16);A.line(ringp(250,366,15,18,8),0)
    a=limb([(252,296,18),(268-s*.5,332,16),(254-s,356,13)]);A.part(a,BODY,9);galaxy(A,limb([(252-s,360,14),(236-s,376,10)]),8);A.raw(strip(255-s,352,10,-12,15),11)
    galaxy(A,bez('M 182 258 C 214 260 250 250 272 232 C 292 218 306 206 310 190 C 322 214 318 236 306 250 C 320 252 332 250 344 242 C 336 274 314 292 288 294 C 274 308 252 302 238 314 C 220 322 196 314 190 300 C 176 292 174 272 182 258 Z'),18)
    A.part(bez('M 196 164 C 200 126 236 78 300 58 C 300 112 276 152 238 186 Z'),(1,2,3,4),12)
    A.part(bez('M 226 170 C 244 128 288 92 352 84 C 344 136 312 176 262 206 Z'),BODY,14);i=bez('M 246 172 C 262 142 296 114 332 102 C 322 136 298 164 264 190 Z');A.raw(i,8);A.raw(i.buffer(-6),9)
    A.part(bez('M 160 200 C 158 160 188 138 222 138 C 262 138 286 166 282 200 C 278 228 254 246 226 254 C 204 264 178 270 160 262 C 146 256 142 240 148 226 C 154 216 160 210 160 200 Z'),BODY,16)
    A.raw(bez('M 146 240 C 150 262 176 268 204 260 C 226 254 246 246 258 234 C 226 246 176 252 146 240 Z'),4)
    A.L[n:]=[(AF.translate(g,0,b),c) for g,c in A.L[n:]]
    A.px=[];pxmap(A,17,15+(-1 if b else 0),[".cb..","cbbb.","beeb.","beeb.",".bb..","1...1",".111.","1eee.","17ee.",".1d.."])
    return A
W0={0:.92,1:.95,11:1.3,14:1.35,7:1.4,15:1.7}
def render(A):
    a=A.draw(48*16,48*16,1.6,0,0);p=pixel(a,16,W0)
    for x,y,c in A.px:p[y,x]=c
    for y in range(1,47):
        for x in range(1,47):
            if p[y,x] and (p[y-1:y+2,x-1:x+2]>0).sum()<=2:p[y,x]=0
    return p
def img(p,z,bg=(255,255,255)):
    P=np.array(PAL,np.uint8);P[0]=bg;return Image.fromarray(P[p]).resize((p.shape[1]*z,p.shape[0]*z),0)
if __name__=='__main__':
    F=[down(0),down(1),down(2),down(0,True),down(1,True),down(2,True),left(0),left(1),left(2)]
    L=[render(a) for a in F];np.save('ow.npy',np.array(L));W=Image.new('RGB',(1440,1350),(255,255,255))
    for i,p in enumerate(L):W.paste(img(p,10 if 0 else 9),((i%3)*480,(i//3)*440))
    W.save('/tmp/fr/nxo.png')
