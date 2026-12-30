exec(open('act2.py').read().split("S='Slate")[0])
go('DrescoCity_RedDoor_1F',5,5,0,0,["press UP 16 20","shot e0","press LEFT 80 10","shot e1","press UP 60 10","shot e2","press RIGHT 30 0","wait 260","shot e3"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(4)])
