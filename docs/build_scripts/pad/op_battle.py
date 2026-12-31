"""Battle pictures for the opening: real screens out of the emulator, the Pokemon hidden (emulator_tests/bcap2.py), the message box empty.
The foe's HP bar gets palette entries of its own, two for every two pixels, so the film can drain it by changing colours"""
src=open('/home/claude/repo/docs/build_scripts/pad/op_art.py').read()
exec(src[:src.index("S=[pic(")])
COLS=160;box=Image.open('/tmp/bk/box.png').convert('RGB')
for f,n,foot in(('FI','battle_ice',66),('WA','battle_fire',66),('GR','battle_water',68)):
    im=Image.open(f'/tmp/bk/{f}.png').convert('RGB');im.paste(box.crop((0,112,240,160)),(0,112))
    a=np.array(im)
    # the foe's shadow, as the battle draws it
    Y,X=np.mgrid[0:160,0:240];m=((X-176)/16.)**2+((Y-foot)/4.)**2<1;a[m]=(a[m]*.55).astype(np.uint8)
    im=Image.fromarray(a)
    q=im.quantize(COLS,method=Image.Quantize.MEDIANCUT,kmeans=3,dither=0);_p=q.getpalette()+[0]*800;P=[tuple(_p[i*3:i*3+3]) for i in range(COLS)];z=np.array(q).astype(int)+16
    for i in range(24):
        for j in range(2):z[33+j,52+i*2:54+i*2]=16+COLS+i*2+j
    P+=[(90,210,131),(115,250,172)]*24
    U={bytes(64):0};T=[np.zeros((8,8),np.uint8)];M=np.zeros((32,32),np.uint16)
    for y in range(20):
        for x in range(30):
            t=z[y*8:y*8+8,x*8:x*8+8].astype(np.uint8);hit=None
            for k,v in((0,t),(1,t[:,::-1])):
                if v.tobytes() in U:hit=U[v.tobytes()]|k<<10;break
            if hit is None:U[t.tobytes()]=hit=len(T);T.append(t)
            M[y,x]=hit
    np.array(T).tofile(OUT+n+'_tiles.bin');M.astype('<u2').tofile(OUT+n+'_map.bin');gl.G=OUT;gl.savepal(P,n,208);print(n,len(T),len(T)*64)
    p=np.array([(0,0,0)]*16+P,np.uint8);Image.fromarray(p[z]).save(f'/tmp/fr/{n}.png')
