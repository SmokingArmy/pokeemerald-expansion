import sys
from PIL import Image
f,nx,ny=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);a=Image.open(f'/tmp/fr/walk_{f}.png');W,H=a.size
for j in range(ny):
    for i in range(nx):
        x0=max(0,W*i//nx//32*32-32);y0=max(0,H*j//ny//32*32-32);a.crop((x0,y0,min(W,W*(i+1)//nx+32),min(H,H*(j+1)//ny+32))).save(f'/tmp/fr/c_{f}_{j}{i}.png');print(f,j,i,'tile origin',x0//32,y0//32)
