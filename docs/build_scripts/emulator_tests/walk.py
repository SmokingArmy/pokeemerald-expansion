exec(open('act.py').read().split("S='Slate")[0])
M='EvermereLakeside'
# one continuous walk: south entrance -> bridge -> village -> stairs -> portal
k=["shot e0"]
def step(d,n): return ["press %s %d 0"%(d,16*n),"wait 6"]
k+=step('UP',5)+["wait 10"]+step('RIGHT',1)+step('UP',6)+["wait 14","shot e1"]+step('UP',9)+["wait 20","shot e2"]
k+=step('RIGHT',9)+["wait 10","shot e3"]+step('UP',9)+["wait 20","shot e4"]
go(M,19,35,0,0,k,out=0)
go(M,13,14,1,0,["press DOWN 4 40","shot e5"],out=0)
go(M,16,19,0,0,["press LEFT 4 40","shot e6"],out=1)
go(M,34,18,1,0,["press DOWN 4 40","shot e7"],out=1)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(8)])
