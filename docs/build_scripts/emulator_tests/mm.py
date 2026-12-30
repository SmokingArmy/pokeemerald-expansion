exec(open('act.py').read().split("S='Slate")[0])
H='LittlerootTown_BrendansHouse_'
go(H+'1F',8,7,0,998,["press UP 20 30","shot e0","press A 8 60","shot e1","press A 8 100","shot e2"]+["press A 8 150"]*3+["shot e3"]+["press A 8 150"]*3+["shot e4"],out=0)
go(H+'1F',7,5,0,998,["press RIGHT 20 30","press A 8 60","shot e5"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(6)])
