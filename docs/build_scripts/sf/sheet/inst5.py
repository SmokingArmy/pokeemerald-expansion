from h5 import *
G='/home/claude/repo/graphics/trainers/'
def png(p,a,P_):
    im=Image.fromarray(a.astype(np.uint8),'P');im.putpalette([v for c in P_ for v in c]+[0]*720);im.save(p,bits=4)
for n in('brendan','may'):
    png(G+f'front_pics/{n}.png',front(n),PAL[n]);png(G+f'back_pics/{n}.png',back2(n),PAL[n])
    open(G+f'palettes/{n}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in PAL[n]))
