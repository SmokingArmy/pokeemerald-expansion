from audit import *
from PIL import Image
def full(n):
    M=Map(J[n]['layout']);d,b=load(n);return M.render(d&1023).convert('RGB')
if __name__=='__main__':
    im=full('NebulaneBase')
    c=lambda x,y,w=9,h=6:im.crop((x*16,y*16,(x+w)*16,(y+h)*16)).resize((w*64,h*64),0)
    P=[(22,16),(25,20),(59,13),(51,22),(28,34),(51,34),(28,40),(27,46),(14,53),(38,41),(53,36),(54,46)]
    W=Image.new('RGB',(3*586,4*394))
    for i,p in enumerate(P):W.paste(c(*p),(i%3*586,i//3*394))
    W.save('/tmp/fr/r.png')
    im=full('GalaxyRoute')
    W=Image.new('RGB',(4*330,3*330))
    for i,w in enumerate(J['GalaxyRoute']['warp_events']):x,y=w['x'],w['y'];W.paste(im.crop(((x-2)*16,(y-2)*16,(x+3)*16,(y+3)*16)).resize((320,320),0),(i%4*330,i//4*330))
    W.save('/tmp/fr/gp.png')
