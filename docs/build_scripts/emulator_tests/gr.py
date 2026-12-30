exec(open('act.py').read().split("S='Slate")[0])
go('LittlerootTown',9,9,0,999,["shot e0","press UP 80 0","wait 200","shot e1"])if 0 else None
go('LittlerootTown',9,9,0,999,["shot e0"],out=0)
go('EvermereStarterGrove',11,16,0,999,["press UP 60 0","wait 30","shot e1","wait 150","shot e2","wait 420","shot e3","press A 6 120","press A 6 120","shot e4"]+["press A 6 120"]*8+["shot e5","press UP 6 30","press A 6 120","shot e6","press A 6 200","shot e7"],out=0)
go('LittlerootTown',29,29,0,999,["shot e8"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(9)])
