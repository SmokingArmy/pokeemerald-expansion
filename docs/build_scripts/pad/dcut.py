from cuts import *
D=np.array(Image.open('/mnt/user-data/uploads/202ef6fa-image.png').convert('RGB')).astype(float)
bg=np.abs(D-np.array([151,201,142])).sum(2)<70;l,n=nd.label(bg);k=np.bincount(l.ravel());k[0]=0;solid=~(l==k.argmax());l,n=nd.label(solid);k=np.bincount(l.ravel());k[0]=0;ids=k.argsort()[-4:]
OUT={}
for i in ids:
    y,x=np.nonzero(l==i);b=(x.min(),y.min(),x.max()+1,y.max()+1);nm=('up' if b[1]<600 else 'down')+('left' if b[0]<600 else 'right');OUT[nm]=(b,l==i);print(nm,b,b[2]-b[0],b[3]-b[1])
# pixel pitch of the drawing
g=D.sum(2);d=np.abs(np.diff(g,axis=1)).sum(0);f=np.abs(np.fft.rfft(d-d.mean()));print([(round(len(d)/i,2)) for i in np.argsort(f[100:])[-6:]+100])
