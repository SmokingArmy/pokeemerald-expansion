import numpy as np
def H(t):return [l+l[::-1] for l in t.split()]
def S(t):
    r=t.split();w=max(map(len,r));return [l.ljust(w,'.') for l in r]
G={}
G['bird']=(H('''.....kkkk ...kkBBBB ..kBBBBBB ..kBBBBBB .kBBcccBB .kBckcccB .kBckcccy .kwcccccy kwwdccccc kwwdccccc kwWkdcccc .kk.kdddc ....kkkkk ......k.. .....kk..'''),
H('''.....kkkk ...kkBBBB ..kBBBBBB ..kBBBBBB .kBBBBBBB .kBBBBBBB .kBBbbbbb .kwBbbbbb kwwbbbbbb kwwWbbbbb kwWkWbbbb .kk.kkWWW ....kkkkW ......kkk .....kk..'''),
S('''....kkkkk ...kBBBBBkk ..kBBBBBBBBk ..kBBkcBBBBk .kkcckccBBBbk kyycccccBbbbbkk .kkcccccwwwwwwwk ..kccccwwwwwwWWWkk ..kcccdwwwwwWWWkWk ..kdccddWWWWWWkkk. ...kddcccddddk .....kddddkkk ......kkkkk .......k..k ......kk.kk'''))
G['crab']=(H('''......kkkk ....kkRRSS ...kRRRRSS ..kRSSRRRS .kRRSSRRRR .kRRRRRRSR kRSRRRSRRR kGGRRRRRRr krgGGrrrrr .kkkkrrrrr ..kLkkkkkk .kLLkFEFFF .kLlkFEFFF .kLkkfFFFF .klkLkffff ..kkLlkkkk ...kkk....'''),
H('''......kkkk ....kkRRSS ...kRRRRSS ..kRSSRRRS .kRRSSRRRR .kRRRRRRRR kRRRRSSRRR kRRRRSSRRr krrRRRrrrr .kkkkrrrrr ..kLkkkkkk .kLLkuuuuu .kLlkkuuuu .kLkLkkuuu .klkLlkkkk ..kkkLk... ....kk....'''),
S('''........kkkkk .....kkkRRSSRkk ....kRRSSRSSRRRk ...kRRRSSRRRRRRRk ..kRSSRRRRRSSRRRRk .kRRSSRRRRRSSRRRSRk .kRRRRRRSRRRRRRSSRRk kRRSRRRRRRGGRRRRRRRk krrRRRRrrGGGGgrRRrrk .kkkkrrrrrggrrrrkkk ...kFFFFkkkkkkkkLk ...kEFEFkLLkLlkLLk ..kLEFEFkLlkLlkkLlk ..kLkfffkLk.kLk.kLk ..kLk.kkLLk.kLk.kLk ...k...kkk...k...k'''))
G['gecko']=(H('''....kkkk ..kkGGHH .kGGHHHH .kHGGGGG kkwGGGGG kkkGGGGG kGGGGGGG .kcccccc ..kkcccc .kykkGcc kyGGkGcc kyykgGcc .kkkgggc ..kyykgg ..kkkkkk'''),
H('''....kkkk ..kkGGHH .kGGHHHH .kHGGGGG kGGGGGGG kGGGGGGG .kgGGGGG ..kkgGGg ..kkGGgg .kykGGGg kyGkGGgg kyykgGGg .kkkgggG ..kyykgg ..kkkkkk'''),
S('''...............kkkk ..kkkkk.......kHHGGk .kGHHGGk.....kHGkkGGk kGHGkwGGk....kGkHkkGk kGGGkkGGk....kGkGGkGk kGGGGGGGGkkk..kGkkkGk kcccccGGGGGGkk.kkkGGk .kccccgGGyGGGGkkGGGk ..kkbccgGGGGyGGGGGgk ...kbccggGGGGGGggkk ..kGkbccggggggggGk .kyGGkkbbkkkkkgkGGk .kyyyk.kyGk..kyGkyyk ..kkk..kyyyk.kyyykkk ........kkk...kkk'''))
G['hare']=(H('''...kk... ..kTTk.. ..kTpk.. ..kTpk.. ..kTpTkk ..kTTTTT .kTTcccc kTTckccc .kTckccc kTTccccD .kkTdccc ..kTTccc ..kctTcc ..kkttcc ..kcckdd ..kcckkk ...kk...'''),
H('''...kk... ..kTTk.. ..kTTk.. ..kTTk.. ..kTTTkk ..kTTTTT .kTTTTTT kTTTTTtT .kTTTTTT kTTtTTTt .kkTTTTT ..kttTTT ..kttttT ..kktttc ..kccktc ..kcckkk ...kk...'''),
S('''......kk...kk .....kTTk.kTTk .....kTpkkTpTk .....kTTkTppk ....kkTTTTTk ...kTTTTTTTkk ..kccccTTTTTTk ..kckccTTTTTk .kDckccTTTTTTk ..kcccdTTTTkk ...kkddTTtk ..kcckcTTttkk ..kkkccTtttttk ...kccctttttkk ...kdccdttkk ...kccckcck ....kkk.kk'''))
G['cairn']=(H('''........k .......kY ......kYy ......kLy .....kLLM .....kLMM .....kMMD ..kk.kkDD .kLLkkkkk kLLMkFEFF kLMMkFEFF kLMDkkFFF kYMDk.kkk .kYDk...k ..kyk..kL ...k...kM ........k'''),
H('''........k .......kY ......kYy ......kLy .....kLLM .....kLMM .....kMMD ..kk.kkDD .kLLkkkkk kLLMkDMMM kLMMkDDMM kLMDkkDDD kYMDk.kkk .kYDk...k ..kyk..kL ...k...kM ........k'''),
S('''.....k ....kYk ...kYyyk ...kLyMk ..kLLMMDk ..kLMMDDk ..kMMDDDk ...kkkkkkk ..kFFFkLLMk ..kEFkLLMMDk ..kEFkLMMDDk ...kkkLMMDk ......kYMDk ...kk.kYyDk ..kLMk.kyk ..kMDk..k ...kk'''))
G['ray']=(H('''........kk ........kD .......kBD .kkk...kBD kBBBkkkBBB kBsBBBBBBB kLBBBsBBBs .kLLBBBBBB ..kLLkBBBB ...kkLLLLL .....kkLLL .......kkk'''),
H('''........kk .......kBD .kkk...kBD kBBBkkkBBD kBsBBBBBBD kBBBBsBBBB .kDBBBBBsB ..kkDDBBBB ....kkkDDD .......kkD ........kT .......kLL ........kL .........k'''),
S('''.........kkk ........kDDk .......kBDk...kkkk ..kkkkkBBDkkkkBBBBk .kBBsBBBBBBBBsBBDLk kBBBBBBsBBBBBBDLLk kBkwBBBBBBBsDDLLk kLkkBBsBBDDDLLkk .kLLBBBBDDLLkk ..kkLLLLLkkkTk ....kkkkk..kTk ............kTkk .............kLLk ..............kLk ...............k'''))
M={'skitwren':('bird',dict(k='4',B='9',b='d',c='2',d='a',w='3',W='f',y='f')),
'novawren':('bird',dict(k='3',B='6',b='a',c='4',d='c',w='b',W='2',y='c')),
'capclaw':('crab',dict(k='c',R='1',r='3',S='4',G='5',g='9',F='6',f='2',L='b',l='7',u='7',E='4')),
'nebclaw':('crab',dict(k='2',R='4',r='8',S='1',G='f',g='5',F='6',f='d',L='9',l='3',u='6',E='e')),
'gecurl':('gecko',dict(k='3',G='4',g='2',D='a',H='9',y='5',c='e',b='f',w='7')),
'starcurl':('gecko',dict(k='d',G='1',g='c',D='b',H='1',y='9',c='4',b='6',w='e')),
'thistlop':('hare',dict(k='1',T='4',t='a',D='5',c='2',d='8',p='7')),
'voidlop':('hare',dict(k='2',T='3',t='7',D='2',c='1',d='e',p='b')),
'cairnlet':('cairn',dict(k='3',L='a',M='9',D='7',Y='1',y='f',F='3',E='b')),
'riftcairn':('cairn',dict(k='8',L='a',M='4',D='f',Y='3',y='9',F='8',E='3')),
'driftray':('ray',dict(k='9',B='8',D='6',L='2',s='b',T='7',w='2')),
'astroray':('ray',dict(k='5',B='3',D='1',L='a',s='4',T='7',w='4'))}
# (view, column, row, picture) in the colours of the Pokemon itself; '.' leaves the pixel, '_' clears it; row 0 = top of the shape
TL='.3333. 399443 343343 343943 344433 .3443.'
def tl(up,m):
    p=''.join(m.get(c,c) for c in TL);return p.upper() if up else p
sc={'3':'d','9':'2','4':'6'}
O={
'gecurl':[(0,11,-4,tl(1,{})),(1,5,-2,tl(0,{})+' ..344. ..344. ...44.')],
'starcurl':[(0,11,-4,tl(1,sc)),(1,5,-1,tl(0,sc)+' ..d66. ..da6. ...6a.'),
  (0,4,-4,'...dd... ..d9ed.. d.d99d.d 9dd99dd9 c994499c'),(0,6,11,'.a a. .a'),(1,3,-3,'.d......d. d9d....d9d d9ed..de9d dc9d..d9cd'),
  (2,8,-2,'..d.... .ded... .d9d... d9e9d.d d999dd9 d499d9d .449d99 ..44944'),(2,17,0,'.... 6622 6..6 .d.6 .6.2 2.66'),(2,11,8,'a...a .a.a. ..a..')],
'novawren':[(0,-5,2,'33..... 3B33... 3DBB33. .3BDBB3 .3BBDBB ..33BBB ....333'),(0,16,2,'.....33 ...33B3 .33BBD3 3BBDB3. BBDBB3. BBB33.. 333....'),(1,-5,2,'33..... 3B33... 3DBB33. .3BDBB3 .3BBDBB ..33BBB ....333'),(1,16,2,'.....33 ...33B3 .33BBD3 3BBDB3. BBDBB3. BBB33.. 333....'),(2,9,-1,'......33 ....33b3 ..33bd3. .3bbdb3. 3bdbb3.. bbdb3... dbbb3...'),(0,5,-2,'..3..3.. .393393. 39f99f93 99ffff99'),(1,5,-2,'..3..3.. .393393. 39f99f93 99ffff99 .999999.'),
  (0,4,5,'8........8 8........8'),(1,8,7,'d... d..d .d.. '),(0,1,8,'d..............d .d............d.'),(1,1,8,'d..............d'),
  (2,3,-2,'..3.3... .39393.. 39f9f93. 3999f9..'),(2,5,3,'8 8'),(2,15,10,'.33 3D3 33.')],
'nebclaw':[(0,14,-3,'..222. .24542 ..222. 22....'),(0,13,2,'.f fef .ff'),(1,1,-3,'.222.. 24542. .222.. ....22'),(1,4,2,'f. fef ff.'),
  (2,15,-3,'..222. .24542 ..222. 22....'),(2,14,2,'.f. fef .f5')],
'voidlop':[(0,10,0,'____ _22_ 2662 _22_ __22 '),(0,6,11,'8b.. b8.. .8..'),(1,2,0,'____ _22_ 2662 _22_ 22__'),(1,6,8,'b... .b8. ..8.'),
  (2,10,0,'____ __22 _262 _22_'),(2,5,11,'8b b8')],
'riftcairn':[(0,5,8,'b555555b 5......5 5......5 b.5555.b'),(0,6,9,'83..38 83..38'),(0,8,3,'.d d. .d'),(0,2,9,'d. .d d.'),(0,14,9,'.d d. .d'),(0,1,3,'.8. 848 .8.'),(0,14,3,'.8. 848 .8.'),
  (1,5,8,'b555555b'),(1,6,11,'b5555b'),(1,8,3,'.d d. .d'),(1,2,9,'d. .d d.'),(1,14,9,'.d d. .d'),(1,1,3,'.8. 848 .8.'),(1,14,3,'.8. 848 .8.'),
  (2,2,7,'.b555 b.... 5.... 5.... .b55'),(2,5,3,'d .d d.'),(2,8,9,'d. .d d.'),(2,0,3,'.8. 848 .8.')],
'driftray':[(0,5,6,'9........9 9........9')],
'astroray':[(0,13,3,'...55. 5588b6 8888b6 .88b67 .8b67. .67...'),(0,5,6,'4........4 4........4'),(1,13,2,'...55. 5588b6 8888b6 .88b67 ..867. .67...'),(1,8,11,'.66. 5bb5 .66.'),
  (2,14,2,'.5555. 58888b5 8888b65 b88b65. 88b65.. 8b65... b65....'),(2,12,10,'.. .b.. ..66 ...6')],
}
def build(n):
    g,c=M[n];R=[]
    for v,rows in enumerate(G[g]):
        a=np.zeros((32,32),int);h,w=len(rows),len(rows[0]);x0,y0=(32-w)//2,30-h+1
        for y,l in enumerate(rows):
            for x,ch in enumerate(l):
                if ch!='.':
                    q=ch
                    if g=='cairn' and v<2 and x>=w//2:q={'L':'M','M':'D','Y':'y'}.get(ch,ch)
                    a[y0+y,x0+x]=int(c[q],16)
        for (vv,cx,cy,p) in O.get(n,[]):
            if vv!=v:continue
            for y,l in enumerate(p.split()):
                for x,ch in enumerate(l):
                    yy,xx=y0+cy+y,x0+cx+x
                    if 0<=yy<32 and 0<=xx<32:
                        if ch=='_':a[yy,xx]=0
                        elif ch!='.':
                            if ch.isupper():# only where nothing is yet
                                if a[yy,xx]==0:a[yy,xx]=int(ch,16)
                            else:a[yy,xx]=int(ch,16)
        if n=='starcurl':
            for y,x in np.argwhere(a[1:-1,1:-1]==0)+1:
                if min(a[y-1,x],a[y+1,x],a[y,x-1],a[y,x+1])>0:a[y,x]=int(c['k'],16)
        R.append(a)
    return R
def step(a,g):
    b=np.zeros_like(a)
    if g in('cairn','ray'):b[:-1]=a[1:];return b # they hover
    ys=np.nonzero(a.any(1))[0];t,e=ys[0],ys[-1];b[t+1:e-1]=a[t:e-2];b[e-1:e+1]=a[e-1:e+1];return b
