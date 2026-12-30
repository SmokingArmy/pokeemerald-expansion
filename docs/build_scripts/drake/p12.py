from polish import *
def p1():
    z=np.load('z1.npy').copy();m=flood_flame(z,20,26);rim(z,[(8,17,8,17)]);flame(z,m)
    for y,x,s in((10,10,'#W#rW#'),(11,10,'###rWW#'),(12,10,'x##rWWB'),(13,10,'WrrrWbB'),(14,10,'bWWWbbB'),(9,11,'###'),(15,3,'b####bbbbbb'),(16,3,'b#ttW#b'),(17,4,'#ttx#b'),(18,4,'.###b'),
        (21,7,'#br'),(22,7,'#Rrr#b'),(23,7,'lRrrrb'),(24,6,'#lrrrl'),(25,6,'bbrrlb'),(26,6,'bbblbb'),(27,6,'bbbbbb'),
        (22,12,'bbb'),(23,12,'bbb'),(24,12,'bb#BBbb#'),(25,12,'b#BBbbb#'),(26,12,'#Bbbbbb#'),(27,11,'b#bbbbbb#'),(28,11,'b#C#C#C#'),(29,11,'bbdCdCdb'),(30,11,'bbbbbbbb'),(33,8,'bbbdddddd'),(33,7,'#'),
        (27,2,'C#C'),(38,2,'CbCbC'),(38,15,'C'),(39,17,'CbC')):st(z,y,x,s)
    solo(z);return z
def p2():
    z=np.load('z2.npy').copy();m=flood_flame(z,34,30);rim(z,[(10,20,7,22)]);flame(z,m)
    for y,x,s in((12,14,'##'),(13,12,'#WWW#'),(13,11,'#'),(14,10,'##r#Wb'),(15,10,'brrWBb'),(17,10,'bbbb'),(18,4,'#bb##Wtt#'),(19,9,'xtt#'),(20,9,'#bbb##'),(21,10,'###.'),(12,10,'BBB'),(11,11,'BB'),
        (32,6,'C'),(33,6,'C'),(33,2,'C'),(34,2,'C'),(34,24,'C'),(35,24,'C'),(34,27,'C'),(35,27,'C'),(33,24,'b'),(50,1,'C'),(51,1,'C'),(50,5,'C'),(51,5,'C'),(51,25,'C'),(51,29,'C'),(52,29,'C'),(52,34,'C')):st(z,y,x,s)
    solo(z);return z
if __name__=='__main__':
    a,b=p1(),p2();np.save('p1.npy',a);np.save('p2.npy',b);show([a,b,p3()],'/tmp/fr/t6.png',10)
