# window colours that light up at night
from ren import *
L={('primary/aerie',3):[4,6,9],('primary/aerie',4):[5,8],('secondary/aerie_b',9):[4,7],
('primary/northveil',0):[3,6,7,8,12],('primary/northveil',5):[2,6,7],('secondary/northveil_b',8):[3,5,6],
('primary/crownreach',2):[6,7,8,11],('primary/crownreach',3):[5,6,9],('secondary/crownreach_b',10):[10,11]}
if __name__=='__main__':
    import sys
    for m in('Aerie','Northveil','Crownreach'):
        r,pal,ix,d,PA=render(m);o=(r*np.array([.45,.45,.7])).astype(np.uint8)
        for (t,p),I in L.items():
            if any(x.endswith(t) for x in d):
                k=(pal==p)&np.isin(ix,I);o[k]=(255,220,120)
        Image.fromarray(o).save(f'/tmp/l_{m}.png')
    if 'put' in sys.argv:
        for (t,p),I in L.items():open(R+f'tilesets/{t}/palettes/{p:02d}.pla','w').write('# colours that shine at night\n'+''.join(f'{i}\n' for i in I))
