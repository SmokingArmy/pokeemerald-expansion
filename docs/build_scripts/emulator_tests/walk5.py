exec(open('act.py').read().split("S='Slate")[0])
M='Route102'
go('OldaleTown',24,4,0,0,["press UP 60 0","wait 260","shot e0"],out=0)
go(M,10,32,1,0,["press LEFT 60 0","wait 260","shot e1","press RIGHT 60 0","wait 260","shot e2"],out=1)
go(M,49,33,0,0,["press LEFT 50 40","wait 40","shot e3"],out=0)
go(M,20,33,0,0,["press RIGHT 60 60","shot e4"],out=1)
go(M,30,31,0,0,["press UP 40 30","shot e5"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(6)])
