import glob,sys
from PIL import Image,ImageDraw
D='/tmp/claude-tool-results/86efd593-85c6-5b64-97e5-d46f3c72b436/'
def sp(c,n):
    f=[x for x in glob.glob(D+'*') if '-'+c+'-' in x][0]
    im=Image.open(f).convert('RGBA'); k=im.width//n
    return im.resize((n,n),0) if 0 else Image.fromarray(__import__('numpy').array(im)[k//2::k,k//2::k])
if __name__=='__main__':
    G={'om_dn':'fz8qri nvuzhb o9p4ei ctqvq3 5npl9c 85kroo jibmdd lysyoi wpsnec','om_up':'cn6r43 3ikfys g1omho mx2pc9 jvm40a 9997vc twbav5 9t49ys iarmbz'}
    L={'lx_sd':'eqgfmj rm2mor mxzb1m hrgwhn f7c41p 8mzny7 c4i0kh b3ap0j 3l539b','lx_dn':'n1xog2 lt11zw fnm0hd brc8f8 bmwrj3 2r8m8s sqf11n r6psid xd64pw','lx_up':'ewkt75 mcgfqe dbhvy4 bd34sw sgq54h 9c2orb q5wuta zuh697 b53ism'}
    for f in glob.glob(D+'*png')[:1]: print(Image.open(f).size)
    print([ (c,Image.open([x for x in glob.glob(D+'*') if '-'+c+'-' in x][0]).size) for c in ('fz8qri','eqgfmj','c9fbt6','lfcxw8','ayq2n3')])
