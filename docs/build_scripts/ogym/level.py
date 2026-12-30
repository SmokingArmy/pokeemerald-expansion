"""Observatory Gym: the plan. One beam per room; it starts at S, is turned by the mirrors and has to reach the crystal"""
W,H=19,29
ROOMS=[dict(src=(1,26),dir=(1,0),box=(1,24,17,28),mir=[((6,26),1),((6,24),1),((13,24),1),((13,27),0)],goal=(13,23),gate=9),
 dict(src=(13,21),dir=(0,-1),box=(1,17,17,21),mir=[((13,19),0),((9,19),0),((9,17),0),((4,17),0),((16,19),1)],goal=(4,16),gate=14),
 dict(src=(4,14),dir=(0,-1),box=(1,10,17,14),mir=[((4,12),1),((8,12),0),((8,10),1),((12,10),0),((12,14),0),((15,14),1)],goal=(15,9),gate=9)]
# 0 is '/', 1 is '\'
def turn(d,o):x,y=d;return (-y,-x) if o==0 else (y,x)
def trace(r,st):
    R=ROOMS[r];M={p:st[i] for i,(p,_) in enumerate(R['mir'])};p=R['src'];d=R['dir'];x0,y0,x1,y1=R['box'];b=[];n=0
    while n<200:
        n+=1
        if p==R['goal']:return True,b
        if not(x0<=p[0]<=x1 and y0<=p[1]<=y1):return False,b
        b.append((p,d))
        if p in M:d=turn(d,M[p])
        p=(p[0]+d[0],p[1]+d[1])
    return False,b
if __name__=='__main__':
    import itertools
    for r,R in enumerate(ROOMS):
        s0=[o for _,o in R['mir']];n=len(s0);S=[s for s in itertools.product((0,1),repeat=n) if trace(r,s)[0]]
        print(r,'start solves',trace(r,s0)[0],'solutions',len(S),S,'fewest turns',min(sum(a!=b for a,b in zip(s,s0)) for s in S),'crossing',any(len([1 for q,_ in trace(r,s)[1] if q==p])>1 for s in itertools.product((0,1),repeat=n) for p,_ in trace(r,s)[1]))
