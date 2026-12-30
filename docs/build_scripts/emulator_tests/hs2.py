exec(open('act2.py').read().split("S='Slate")[0])
H='LittlerootTown_BrendansHouse_'
go(H+'1F',1,5,0,998,["press UP 60 20","shot e0","press RIGHT 30 0","wait 200","shot e1","wait 60","press RIGHT 40 20","shot e2","press LEFT 90 10","press UP 40 10","shot e3","press LEFT 40 0","wait 220","shot e4"],out=0)
go(H+'1F',8,7,0,998,["press UP 8 30","press A 6 120","shot e5"]+["press A 6 150"]*2+["shot e6"]+["press A 6 150"]*3+["shot e7"],out=0)
go(H+'1F',9,7,0,998,["press DOWN 60 0","wait 220","shot e8"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(9)])
