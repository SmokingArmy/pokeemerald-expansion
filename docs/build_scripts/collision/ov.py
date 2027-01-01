exec(open('/home/claude/w/col/an.py').read().replace("print(len(plan","0 and print(len(plan"))
from PIL import Image,ImageDraw
def over(m,S=(),box=None,z=1,npc=True):
    M=load(m);w,h=M['w'],M['h'];x0,y0,x1,y1=box or(0,0,w,h);x0=max(0,x0);y0=max(0,y0);x1=min(w,x1);y1=min(h,y1)
    I=np.zeros(((y1-y0)*16,(x1-x0)*16,3),np.uint8)
    for y in range(y0,y1):
        for x in range(x0,x1):
            p=pic(m,x,y).copy()
            if M['d'][y*w+x]>>10&3:p=(p*.72+np.array([255,0,0])*.28).astype(np.uint8)
            I[(y-y0)*16:(y-y0)*16+16,(x-x0)*16:(x-x0)*16+16]=p
    I=Image.fromarray(I);D=ImageDraw.Draw(I)
    for s in S:
        x,y=s[:2]
        if x0<=x<x1 and y0<=y<y1:D.rectangle(((x-x0)*16,(y-y0)*16,(x-x0)*16+15,(y-y0)*16+15),outline=(255,255,0),width=2)
    if npc:
        for o in M['j']['object_events']:
            x,y=o['x'],o['y']
            if x0<=x<x1 and y0<=y<y1:D.ellipse(((x-x0)*16+3,(y-y0)*16+3,(x-x0)*16+12,(y-y0)*16+12),fill=(0,80,255))
    return I.resize((I.width*z,I.height*z),0)
if __name__=='__main__':
    S=pickle.load(open('/tmp/Q.pkl','rb'))
    for m in sys.argv[1:]:
        I=over(m,S.get(m,()));I.save(f'/tmp/fr/o_{m}.png');print(m,I.size,len(S.get(m,())))
