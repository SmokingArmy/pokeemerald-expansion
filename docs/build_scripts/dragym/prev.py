import pickle,json,sys
from PIL import Image
z=pickle.load(open('tower.pkl','rb'));LV=json.load(open('level.json'));S=Image.open('/tmp/fr/mb_tower.png').convert('RGB');P=z['PIECE'];N4=((0,-1),(1,0),(0,1),(-1,0))
def dirs(p,i):
    f=lambda a,b:N4.index((b[0]-a[0],b[1]-a[1]));return (f(p[i],p[i-1]) if i else None,f(p[i],p[i+1]) if i<len(p)-1 else None)
def name(p,i):
    a,b=dirs(p,i)
    if a is None:return 'T'+'NESW'[b]
    if b is None:return 'H'+'NESW'[(a+2)%4]
    return {(0,2):'NS',(1,3):'EW',(0,1):'NE',(1,2):'ES',(2,3):'SW',(0,3):'NW'}[tuple(sorted((a,b)))]
if __name__=='__main__':
    W=Image.new('RGB',(416*4,640))
    for k,p in enumerate(LV['B']):
        T=S.copy()
        for i,(x,y) in enumerate(p):q=P[name(p,i)];T.paste(S.crop((q[0]*16,q[1]*16,q[0]*16+32,q[1]*16+32)),(x*32,y*32))
        W.paste(T.crop((0,0,416,640)),(k*416,0))
        if k==2:T.crop((200,120,416,330)).resize((1080,1050),0).save('/tmp/fr/c2.png')
    W.save('/tmp/fr/c.png')
