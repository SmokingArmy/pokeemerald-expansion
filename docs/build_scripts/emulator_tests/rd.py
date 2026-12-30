exec(open('act2.py').read().split("S='Slate")[0])
k=["press UP 60 0","wait 240","shot e0","press LEFT 70 6","press UP 70 6","press RIGHT 30 0","wait 260","shot e1"]
go('DrescoCity',43,32,0,0,k,out=0)
P='DrescoCity_RedDoor_'
k=["press UP 20 20","press A 8 130","shot e2","press A 8 48","shot e3","wait 120","shot e4","press A 8 60","press A 8 60","press UP 60 0","wait 260","shot e5"]
k+=["press UP 50 0","wait 170","shot e6","wait 60"]+["press A 8 170"]*3+["shot e7"]+["press A 8 170"]*13+["wait 200","shot e8"]+["press A 8 170"]*4+["wait 60","shot e9","press LEFT 18 6","press UP 70 6","press RIGHT 18 6","press UP 60 20","wait 60","shot e10"]
go(P+'2F',5,4,0,0,k,out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(11)])
