from a3 import *
CH={0:'.'};CC=dict(ink='#',b='b',bh='B',bl='d',r='r',rh='R',rl='l',o='o',oh='O',ol='q',ro='x',t='t',w='W',cl='C')
for n in names:CH[I(n)]=CC[n]
INV={v:k for k,v in CH.items()}
def dump(z):
    print('   '+''.join(str(i//10) for i in range(z.shape[1])));print('   '+''.join(str(i%10) for i in range(z.shape[1])))
    for y,r in enumerate(z):print(f'{y:2} '+''.join(CH[v] for v in r))
if __name__=='__main__':
    o=np.load('d3e.npy');z=line(finish(o,flood_flame(o,49,45)),0,None);np.save('z3.npy',z);dump(z)
