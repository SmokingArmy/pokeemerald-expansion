import sys;sys.path.insert(0,'/home/claude/w/f')
import battle as BT
from battle import *
S=np.array(Image.open('/mnt/user-data/uploads/123af61d-image.jpg').convert('RGB')).astype(float);BT.S=S
XX=[(180,335),(380,515),(572,730),(772,905),(940,1130),(1132,1325)];YY=[(160,336),(355,535),(550,740)]
K='di ds ui us li ls'.split()
def fig(s,k):
    (x0,x1),(y0,y1)=XX[K.index(k)],YY[s];return cut((x0,y0,x1,y1))
if __name__=='__main__':
    for s in range(3):
        for k in K:c,m=fig(s,k);print(s,k,m.shape,end='; ')
        print()
    # pixel size of the sheet: spacing of strong horizontal edges
    c,m=fig(2,'di');g=np.abs(np.diff(c.mean(2),axis=1)).sum(0);f=np.abs(np.fft.rfft(g-g.mean()));fr=np.fft.rfftfreq(len(g));i=np.argsort(-f)[:6];print([(round(1/fr[j],2),int(f[j])) for j in i if fr[j]>0])
    Image.fromarray(S[545:745,180:340].astype(np.uint8)).resize((960,1200),0).save('/tmp/fr/z1.png')
