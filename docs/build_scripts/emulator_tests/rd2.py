exec(open('act2.py').read().split("S='Slate")[0])
P='DrescoCity_RedDoor_'
go(P+'1F',5,6,0,0,["press LEFT 16 8","press UP 46 8","press LEFT 46 8","press UP 30 8","shot e0","press RIGHT 30 0","wait 260","shot e1"],out=0)
k=["press UP 20 20","press A 8 260","press A 8 6","wait 22","shot e2","wait 220","press A 8 60","press UP 60 0","wait 260","shot e3","press UP 60 0","wait 220","shot e4"]
for i in range(9):k+=["press A 6 190","shot f%d"%i]
k+=["wait 200","shot e5"]+["press A 6 220"]*4+["shot e6","press UP 90 20","wait 100","shot e7","press A 6 60","press DOWN 150 0","wait 260","shot e8"]
go(P+'2F',5,4,0,0,k,out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(9)]+['f%d'%i for i in range(9)])
