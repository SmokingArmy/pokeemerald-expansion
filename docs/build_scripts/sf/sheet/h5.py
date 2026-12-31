from h4 import *
import subprocess,io
PAL={'brendan':[(120,168,200),(16,8,16),(48,32,56),(80,56,88),(112,80,120),(216,48,56),(24,24,32),(48,48,64),(80,88,104),(24,88,112),(16,136,152),(40,208,224),(136,80,64),(200,136,96),(232,176,128),(240,240,248)]}
PAL['may']=PAL['brendan'][:9]+[(120,24,88),(208,56,144),(248,88,184)]+PAL['brendan'][12:]
MB={0:0,1:1,7:2,11:3,10:6,13:6,4:7,9:8,14:9,6:10,2:11,15:12,12:13,3:14,5:5,8:15}
MG={0:0,1:1,8:2,4:3,12:4,14:3,11:6,9:7,7:8,10:8,13:9,2:11,6:12,15:13,3:14,5:15}
def front(n):
    a,_=boy() if n=='brendan' else girl();a=edge(a);M=MB if n=='brendan' else MG;o=np.vectorize(M.get)(a)
    if n=='brendan':
        for y in range(1,15):                    # light on the tips of the hair
            for x in range(1,o.shape[1]-1):
                if o[y,x]==3 and o[y-1,x]==1 and o[y+1,x]==3:o[y,x]=4
    else:
        for y in range(27,42):                   # cloth, not hair, below the face
            for x in range(17,36):
                if o[y,x]==3:o[y,x]=7
    c=np.zeros((64,64),int);x=(64-o.shape[1])//2;c[:,x:x+o.shape[1]]=o[-64:];return c
def back(n):
    raw=subprocess.run(['git','-C','/home/claude/repo','show',f'HEAD:graphics/trainers/back_pics/{n}.png'],capture_output=True).stdout;return np.array(Image.open(io.BytesIO(raw)))
LN={'brendan':[[(32,39,43,49),(46,51,47,45)],[(26,40,18,47),(15,46,11,38),(41,40,53,45)],[(25,40,15,42),(13,40,9,34),(43,41,38,50),(38,56,46,58)],[(16,39,5,50),(5,51,6,56),(33,33,44,29)]],
'may':[[(36,41,45,50),(48,51,49,45)],[(26,40,18,47),(15,46,12,39),(41,40,53,46)],[(25,40,15,42),(13,40,10,33),(43,41,38,50),(38,55,46,57)],[(16,39,5,50),(4,51,4,56),(33,33,44,29)]]}
SEAM={'brendan':[27,35,31,None],'may':[31,36,32,None]}
def back2(n):
    a=back(n).copy()
    for i in range(4):
        f=a[i*64:i*64+64];o=f.copy()
        for x0,y0,x1,y1 in LN[n][i]:
            k=max(abs(x1-x0),abs(y1-y0))
            for t in range(k+1):
                x=round(x0+(x1-x0)*t/k);y=round(y0+(y1-y0)*t/k)
                if o[y,x] in(6,7,8):f[y,x]=11 if o[y,x]!=6 else 10
        if SEAM[n][i]:
            for y in range(42,55,2):
                if o[y,SEAM[n][i]] in(6,7):f[y,SEAM[n][i]]=8
    return a
if __name__=='__main__':
    W=Image.new('RGB',(64*5*7,64*2*7),(200,224,192))
    for j,n in enumerate(('brendan','may')):
        fr=[front(n)]+[back2(n)[i*64:i*64+64] for i in range(4)]
        for i,a in enumerate(fr):r=Image.fromarray(col(a,PAL[n])).resize((448,448),0);W.paste(r,(i*448,j*448),r)
    d=ImageDraw.Draw(W) if 0 else __import__('PIL.ImageDraw',fromlist=['x']).Draw(W)
    for i in range(1,5):
        for t in range(0,64,8):d.text((i*448+t*7,0),str(t),fill=(200,0,0));d.text((i*448,t*7),str(t),fill=(200,0,0));d.text((i*448,448+t*7),str(t),fill=(200,0,0))
    W.save('/tmp/z.png')
