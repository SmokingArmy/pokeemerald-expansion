import sys
src=open('cz.py').read().replace("q=sys.argv[1]","q='x'").split("else:\n")[0]
exec(src.replace("if q=='evo':","if 0:"))
b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,1573,60);b.step(30);cmd(0xBEE2,1579,5,0)
best=[]
for i in range(900):
    if f(0) in ACT:break
    b.step(2);a=np.array(b.img().convert('RGB'));best.append((a[:100].mean(),i,a))
    if i%45==44:b.tap('B',2,3)
# frames around the brightest flash
k=max(range(len(best)//3,len(best)),key=lambda j:best[j][0]);print(k,best[k][0])
for j in range(k-12,k+12,2):o.append(best[j][2])
save('ball')
