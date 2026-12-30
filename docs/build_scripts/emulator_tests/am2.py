exec(open('new.py').read())
import sys;q=sys.argv[1]
def save(c=6,box=None,z=1):
    w,h=(240,160) if not box else (box[2]-box[0],box[3]-box[1])
    W=Image.new('RGB',(c*w*z,(len(o)+c-1)//c*h*z))
    for i,s in enumerate(o):
        im=Image.fromarray(s);im=im.crop(box) if box else im;W.paste(im.resize((w*z,h*z),0),(i%c*w*z,i//c*h*z))
    W.save(f'/tmp/fr/am2{q}.png')
if q=='star':
    cmd(0xBEE3);b.warp('GalaxyRoute',20,55,150);b.settle()
    J=json.load(open('/home/claude/w/vr/cw.json'))
    b.warp('CorruptedWorld',25,59,150);b.settle();b.step(120);n=0
    for t in range(500):
        b.wr(SYM['sFallingTimer'],struct.pack('<H',1)) if t%60==0 else 0
        b.step(1)
        if t%60 in(8,14,20,26,32,38) and len(o)<24:cap()
    save()
if q=='feet':
    for sp in(1584,1573,1575):
        cmd(0xBEE3);cmd(0xBEE1,sp,100);b.warp('LittlerootTown',30,34,150);b.settle();b.move('DOWN')
        for k in('LEFT','LEFT','LEFT','DOWN','DOWN','RIGHT','RIGHT','UP'):
            for _ in range(2):b.step(8,(k,));cap()
    save(8,(72,28,168,124),2)
if q=='peck':
    cmd(0xBEE3);got=0
    for m,x,y in(('Route101',20,25),('Route102',34,12),('LittlerootTown',30,34),('OldaleTown',25,25)):
        b.warp(m,x,y,150);b.settle();b.wr(SYM['sSkyBirdTimer'],struct.pack('<H',9999))
        for i in range(60):
            b.wr(SYM['sGroundBirdTimer'],b'\0\0');b.step(16)
            cnt=sum(1 for k in range(64) if (b.u32(SYM['gSprites']+k*0x44+0x1c)&~1)==(SYM['SpriteCB_GroundBird']&~1) and b.rd(SYM['gSprites']+k*0x44+0x3e,1)[0]&1)
            if cnt:break
        print(m,'birds',cnt,b.pos)
        if cnt:
            k=[k for k in range(64) if (b.u32(SYM['gSprites']+k*0x44+0x1c)&~1)==(SYM['SpriteCB_GroundBird']&~1)][0]
            bx,by=struct.unpack('<hh',b.rd(SYM['gSprites']+k*0x44+0x20,4));ox=struct.unpack('<h',b.rd(SYM['gSpriteCoordOffsetX'],2))[0];oy=struct.unpack('<h',b.rd(SYM['gSpriteCoordOffsetY'],2))[0]
            t=(b.pos[0]+round((bx+ox-120)/16),b.pos[1]+round((by+oy-76)/16));print('target',t)
            for i in range(9):
                r=b.path(t)
                if r:b.step(16,(r[0],))
                cap()
    save()
