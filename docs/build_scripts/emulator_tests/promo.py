exec(open('trip.py').read().split("\nif __name__=='__main__'")[0])
def sv(n):b.img().convert('RGB').save(f'/tmp/ps/{n}.png')
for n,m,l in(('nebulane','NebulaneBase',[(41,22,'DOWN'),(43,40,'LEFT')]),('galaxy','GalaxyRoute',[(61,40,'UP'),(32,42,'UP'),(14,45,'DOWN')]),('dresco','DrescoCity',[(31,46,'DOWN'),(52,41,'LEFT')]),('corrupt','CorruptedWorld',[(40,58,'DOWN'),(41,33,'UP'),(28,58,'LEFT')]),('lake','EvermereLakeside',[(26,22,'RIGHT'),(20,29,'DOWN')]),('verdant','VerdantExpanse',[(20,22,'DOWN'),(11,20,'RIGHT'),(11,40,'UP')]),('r102','Route102',[(30,18,'DOWN')])):
    for i,(x,y,d) in enumerate(l):
        b.warp(m,x,y,220);b.step(30);b.step(34,(d,));b.step(30);sv(f'{n}_{i}')
