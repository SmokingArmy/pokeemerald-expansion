exec(open('/home/claude/w/col/an.py').read())
from PIL import Image,ImageDraw
fr,RC=pickle.load(open('/tmp/fr.pkl','rb'))
out={}
for m in names:
    M=load(m);w,h=M['w'],M['h'];r=RC[m]
    c=collections.Counter(pic(m,x,y).tobytes() for x,y in r)
    if not c:continue
    top=[np.frombuffer(k,np.uint8).reshape(16,16,3) for k,_ in c.most_common(40)]
    top=np.stack(top);L=[];cc={}
    wat={inv.get(0)}
    for y in range(h):
        for x in range(w):
            if not M['d'][y*w+x]>>10&3 or (x,y) in M['warp']:continue
            if not any((x+a,y+b) in r for a,b in DV.values()):continue
            p=pic(m,x,y);k=p.tobytes()
            if k not in cc:cc[k]=float((top==p).all(3).mean((1,2)).max())
            if cc[k]>=.6:L.append((x,y,round(cc[k],2)))
    out[m]=L
pickle.dump(out,open('/tmp/S.pkl','wb'))
T=0
for m in sorted(out,key=lambda m:-len(out[m])):
    if out[m]:print(m,len(out[m]),end=' | ');T+=len(out[m])
print(T)
