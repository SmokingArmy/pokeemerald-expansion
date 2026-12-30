"""Routes 101 and 103: ridges that come out of the woods, where square hills used to stand"""
import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
import numpy as np,json,subprocess
CL={64,65,66,72,74,80,81,82,116,117,118,227,327,407,316}
def rows(d,H,W):
    m=np.zeros((H,W),bool)
    for y,(a,b) in d.items():m[y,a:b+1]=1
    return m
J=[('LAYOUT_ROUTE101','Route101','data/layouts/Route101/map.bin',[
 ((9,6,18,13),{7:(4,15),8:(4,17),9:(4,18),10:(4,18),11:(4,18),12:(4,17),13:(9,16)},(11,13)),
 ((27,12,34,21),{12:(30,38),13:(28,38),14:(27,38),15:(27,38),16:(27,38),17:(27,38),18:(27,38),19:(26,38),20:(26,38),21:(28,33)},(29,21)),
 ((11,29,19,37),{29:(5,16),30:(5,18),31:(5,19),32:(5,19),33:(5,19),34:(5,19),35:(5,20),36:(5,20),37:(12,18)},(14,37))]),
 ('LAYOUT_ROUTE103_COAST','Route103Coast','data/layouts/Route103Coast/map.bin',[
 ((35,5,46,13),{4:(38,49),5:(37,49),6:(36,49),7:(35,49),8:(35,49),9:(35,49),10:(34,49),11:(34,46),12:(35,46),13:(37,44)},(39,13)),
 ((11,17,20,25),{17:(8,19),18:(8,20),19:(8,20),20:(8,20),21:(8,20),22:(8,21),23:(8,21),24:(8,20),25:(12,18)},(14,25))])]
for lay,mp_,f,B in J:
    m=Map(lay);d=np.frombuffer(subprocess.run(['git','-C',R,'show','HEAD:'+f],capture_output=True).stdout,'<u2').reshape(m.h,m.w).copy();o=d.copy();ev=json.load(open(R+f'data/maps/{mp_}/map.json'));E={(e['x'],e['y']) for k in('object_events','bg_events','coord_events') for e in ev.get(k) or []}
    for (x0,y0,x1,y1),S,st in B:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if int(d[y,x])&1023 in CL:d[y,x]=3<<12
        k=rows(S,m.h,m.w);g=lambda x,y:bool(k[y,x])
        for y,x in np.argwhere(k):
            n,e,s,w=g(x,y-1),g(x+1,y),g(x,y+1),g(x-1,y)
            i=64 if not n and not w else 66 if not n and not e else 80 if not s and not w else 82 if not s and not e else 65 if not n else 81 if not s else 72 if not w else 74 if not e else 407 if not g(x-1,y-1) else TR if (TR:=316) and not g(x+1,y-1) else 227 if not g(x-1,y+1) else 327 if not g(x+1,y+1) else None
            if i is None:continue
            old=int(d[y,x])&1023
            if old not in(0,2,3,4,5,6,319,407,316,227,327) :
                d[y,x]=int(d[y,x])|1<<10                       # a tree stands where the ledge meets the woods
                continue
            if (x,y) in E:print(mp_,'EVENT under cliff',x,y)
            d[y,x]=i|1<<10|3<<12
        for q,i in enumerate((116,117,118)):d[st[1],st[0]+q]=i|3<<12
    d.tofile(R+f);m.d=d;i=m.render().convert('RGB').crop((0,0,m.w*16,49*16));i.resize((i.width*3//2,i.height*3//2)).save(f'/tmp/fr/{mp_}.png')
