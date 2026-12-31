import pickle,numpy as np,sys
from PIL import Image
sys.argv=['x'];exec(open('/home/claude/w/outfits/hover.py').read())
out,PALS=pickle.load(open('/home/claude/w/outfits/out.pkl','rb'))
# the Nexus Cape joins the same system
s=open('/home/claude/repo/docs/build_scripts/nexus_cape.py').read();ns={'__name__':'q'};exec(s[:s.index("S=[]\nfor g in PAL:")],ns)
for (g,k),f in ns['out'].items():out['cape',g,k]=f
for g in ns['PAL']:PALS['cape',g]=ns['PAL'][g]
for g in('male','female'):
    PALS['cape',g]=list(PALS['cape',g]);PALS['cape',g][2:4]=[(112,80,120),(80,56,88)]
    if g=='female':PALS['cape',g][10]=(144,112,152)
ORD=[0,2,4,0,0,2,2,4,4,1,3,5]
names=['cape','casual','rift','star','frost','agent'];ST=['normal','machbike','surfing','fieldmove','fishing','jet','hover']
tot=0;res={}
for g in('male','female'):
    pool={bytes(32):0};tiles=[np.zeros((8,8),int)];maps={}
    for n in names:
        out[n,g,'hover']=riding(g,out[n,g,'normal'],out[n,g,'surfing'],PALS[n,g],(2,3,8,9,10))
        for k in ST:
            fs=out[n,g,k];fs=[fs[i] for i in ORD] if k in('surfing','jet') else fs
            if len(fs)<1:continue
            m=[]
            for f in fs:
                f=np.array(f).astype(np.uint8)
                for y in range(0,f.shape[0],8):
                    for x in range(0,f.shape[1],8):
                        t=f[y:y+8,x:x+8];b=(t[:,::2]|t[:,1::2]<<4).astype(np.uint8).tobytes()
                        if b not in pool:pool[b]=len(tiles);tiles.append(t)
                        m.append(pool[b])
            maps[n,k]=m
        print(g,n,len(tiles)*32)
    mb=sum(len(m) for m in maps.values())*2;tot+=len(tiles)*32+mb;print(g,'tiles',len(tiles),'maps',mb);res[g]=(tiles,maps)
print('total',tot);pickle.dump((res,out,PALS,names,ST),open('/home/claude/w/outfits/cut.pkl','wb'))
z=3;W=Image.new('RGB',(27*48*2//1,6*2*48*1),(110,165,105))
W=Image.new('RGB',(9*48*4,12*40*2),(110,165,105))
r=0
for n in names:
    for g in('male','female'):
        p=np.array(PALS[n,g]);p[0]=(110,165,105)
        for c,i in enumerate((0,1,2,7,9,18,20,13,26)):
            a=p[np.array(out[n,g,'hover'][i])[24:64,8:56+8]].astype(np.uint8);W.paste(Image.fromarray(a).resize((a.shape[1]*2,a.shape[0]*2),0),(c*4*48//1,r*80))
        r+=1
W.save('/tmp/fr/d.png')
