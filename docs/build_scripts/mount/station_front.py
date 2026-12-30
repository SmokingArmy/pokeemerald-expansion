# the station's ground floor, behind the pillars of the canopy: painted into the ground layer
_n=12*16;_i=Image.new('RGB',(_n,48));_d=ImageDraw.Draw(_i);K,CR,CD,CS,GR,DG,GL,GD,GH=[C(q) for q in('202020','f8e8c0','d0b098','a88870','a8a098','605850','3888b0','287088','78a8d0')]
_d.rectangle((0,0,_n,47),fill=CD);_d.rectangle((0,0,_n,7),fill=CS);_d.line((0,8,_n,8),fill=DG)
for x in range(0,_n,16):                                  # windows with cream frames, then stone
    _d.rectangle((x+1,11,x+14,30),fill=DG);_d.rectangle((x+2,12,x+13,29),fill=CR);_d.rectangle((x+4,14,x+11,27),fill=GL);_d.rectangle((x+4,14,x+11,16),fill=GD);_d.line((x+4,20,x+11,20),fill=CR);_d.line((x+5,24,x+7,22),fill=GH);_d.line((x+8,18,x+10,18),fill=GH)
_d.rectangle((0,33,_n,46),fill=GR);_d.line((0,33,_n,33),fill=C('d0d8e0'));_d.line((0,39,_n,39),fill=DG);_d.line((0,47,_n,47),fill=K);_d.line((0,46,_n,46),fill=DG)
for x in range(0,_n,16):_d.line((x+7,34,x+7,38),fill=DG);_d.line((x+15,40,x+15,45),fill=DG)
x0=5*16;_d.rectangle((x0,9,x0+31,47),fill=K);_d.rectangle((x0+1,10,x0+30,17),fill=GL);_d.line((x0+1,10,x0+30,10),fill=GH)
for q in(0,1,2):                                            # three small dots of light on the sign
    X=x0+8+q*8 if q!=1 else x0+15
    _d.rectangle((X-1 if q!=1 else X,13,X if q!=1 else X+1,14),fill=CR)
_d.rectangle((x0+2,19,x0+29,46),fill=CR);_d.rectangle((x0+4,21,x0+14,45),fill=GD);_d.rectangle((x0+17,21,x0+27,45),fill=GD);_d.rectangle((x0+15,19,x0+16,46),fill=K)
for a_,b_ in((x0+4,1),(x0+27,-1)):
    for j_ in range(5):_d.line((a_+b_*(2+j_),30-j_,a_+b_*(2+j_)+0,31-j_),fill=GH)
_d.rectangle((x0+13,33,x0+14,37),fill=GR);_d.rectangle((x0+17,33,x0+18,37),fill=GR)
_a=np.array(_i);_a[:,x0+16:x0+32]=_a[:,x0:x0+16][:,::-1]
_z=k.enc(_a,np.ones(_a.shape[:2],bool),7)
for j_ in range(6):
    for i_ in range(24):k.L[0,13*2+j_,58*2+i_]=k.tile(_z[j_*8:j_*8+8,i_*8:i_*8+8],7)
k.col[13:16,58:70]=1;k.col[16:18,58:70]=0;k.col[14,57]=1;k.col[16:18,62]=1;k.col[16:18,65]=1;tk(57,12,70,17)
