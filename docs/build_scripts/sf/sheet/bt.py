from ow2 import *
BX={'nxf':(325,212,565,428),'lxf':(290,474,640,780),'omf':(222,812,665,1240),'nxb':(785,212,1012,428),'lxb':(715,474,1048,780),'omb':(684,812,1125,1240)}
SZ={'nxf':5.0,'lxf':5.35,'omf':6.75,'nxb':5.0,'lxb':5.35,'omb':6.75}
def bat(k,dark=1.1):
    x0,y0,x1,y1=BX[k];return clean(reduce(B_[y0:y1,x0:x1],SZ[k],None,dark),holes=1)
def cur(n,f):
    a=np.array(Image.open(R+f'{n}/{f}.png'))[:64];q=np.argwhere(a>0);return a[q.min(0)[0]:q.max(0)[0]+1,q.min(0)[1]:q.max(0)[1]+1]
if __name__=='__main__':
    N={'nx':'nexspark','lx':'luminex','om':'omnexion'}
    T={k:bat(k) for k in BX};print({k:v.shape for k,v in T.items()});C={k:cur(N[k[:2]],'anim_front' if k[2]=='f' else 'back') for k in BX};print({k:v.shape for k,v in C.items()})
    show([[T['nxf'],T['lxf'],T['omf'],T['nxb'],T['lxb'],T['omb']],[C['nxf'],C['lxf'],C['omf'],C['nxb'],C['lxb'],C['omb']]],5,'/tmp/his.png')
