from bt import *
N4=((0,1),(0,-1),(1,0),(-1,0))
def edge(a,gold=14,white=1):
    a=np.pad(a,1);o=a.copy();h,w=a.shape
    for y in range(h):
        for x in range(w):
            nb=[a[y+i,x+j] for i,j in N4 if 0<=y+i<h and 0<=x+j<w]
            if a[y,x]==0:
                s=[v for v in nb if v in(5,6,7,8,12,13,15)]
                if s:o[y,x]=gold if s[0] in(13,15) else white
            elif 0 in nb or len(nb)<4:
                if a[y,x] in(9,10,11):o[y,x]=4                     # smoke gets a deep edge
    q=np.argwhere(o>0);return o[q.min(0)[0]:q.max(0)[0]+1,q.min(0)[1]:q.max(0)[1]+1]
def solo(a):                                                       # lonely speckles in fur and gold
    o=a.copy();h,w=a.shape
    for y in range(1,h-1):
        for x in range(1,w-1):
            v=a[y,x];n=a[y-1:y+2,x-1:x+2].ravel().tolist();n.pop(4)
            if v and v not in n:
                c=np.bincount(n,minlength=16)
                if v in(1,2,3,5,14) and c.argmax() in(1,2,3,9,10,13) and c.max()>=4:o[y,x]=c.argmax()
    return o
def final(k):
    a=edge(solo(bat(k)));return a
if __name__=='__main__':
    T={k:final(k) for k in BX};print({k:v.shape for k,v in T.items()})
    import cmp as C
    C.rows([[C.col(T['nxf']),C.col(T['lxf']),C.col(T['omf'])],[C.nat('cosmog'),C.nat('umbreon'),C.nat('lunala')]],9,'/tmp/c1.png')
