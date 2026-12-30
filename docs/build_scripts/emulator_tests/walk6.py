exec(open('act.py').read().split("S='Slate")[0])
M='Route102'
go('PetalburgCity',26,17,0,0,["press RIGHT 60 0","wait 260","shot e0"],out=0)
go(M,26,15,0,0,["press LEFT 30 20","shot e1","press LEFT 140 40","press UP 60 40","shot e2"],out=1)
go(M,51,33,0,0,["press UP 60 30","shot e3"],out=1)
go(M,57,14,1,0,["press UP 40 30","shot e4"],out=1)
go(M,51,38,0,0,["press UP 20 20","shot e5"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(6)])
