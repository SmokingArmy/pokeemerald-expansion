exec(open('act2.py').read().split("S='Slate")[0])
M='DrescoCity'
go(M,44,33,0,0,["press UP 34 10","shot e0","press UP 4 0"]+sum([["wait 3","shot e%d"%i] for i in range(1,7)],[])+["wait 200","shot e7","press DOWN 60 0","wait 230","shot e8"],out=0)
go('Route102',10,32,0,0,["press LEFT 60 0","wait 260","shot e9","press RIGHT 60 0","wait 260","shot e10"],out=0)
go(M,22,44,1,0,["press UP 60 20","shot e11"],out=1)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(12)])
