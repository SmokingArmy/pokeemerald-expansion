from bt import *
import os
def nat(n,f='anim_front.png'):
    p=R+n+'/'+f
    if not os.path.exists(p):print('no',p);return np.zeros((1,1,4),np.uint8)
    im=Image.open(p);a=np.array(im)[:64,:64];pal=rp(R+n+'/normal.pal') if os.path.exists(R+n+'/normal.pal') else [tuple(im.getpalette()[k*3:k*3+3]) for k in range(16)]
    r=np.zeros(a.shape+(4,),np.uint8);r[...,:3]=np.array(pal,np.uint8)[a];r[...,3]=(a>0)*255
    q=np.argwhere(a>0);print(n,f,len(np.unique(a))-1,q.max(0)-q.min(0)+1,'outline share %.2f'%(0));return r[q.min(0)[0]:q.max(0)[0]+1,q.min(0)[1]:q.max(0)[1]+1]
def col(a):
    r=np.zeros(a.shape+(4,),np.uint8);r[...,:3]=np.array(P,np.uint8)[a];r[...,3]=(a>0)*255;return r
def rows(L,z,out,w=68,h=68):
    O=Image.new('RGBA',(max(map(len,L))*w,len(L)*h),(200,224,192,255))
    for j,r in enumerate(L):
        for i,a in enumerate(r):O.alpha_composite(Image.fromarray(a),(i*w+(w-a.shape[1])//2,(j+1)*h-2-a.shape[0]))
    O.resize((O.width*z,O.height*z),0).save(out)
if __name__=='__main__':
    T={k:bat(k) for k in BX}
    rows([[col(T['nxf']),col(T['lxf']),col(T['omf'])],[nat(n) for n in('gastly','umbreon','solgaleo')],[nat(n) for n in('cosmog','absol','lunala')],[nat(n) for n in('duskull','zeraora','arceus')]][:3],7,'/tmp/c1.png')
