import subprocess,sys
def run(rom,lines,shots,out,sav='u.sav'):
    open('g.txt','w').write('\n'.join(lines)+'\n');subprocess.run(['./fe',rom,sav,'g.txt'],check=True,stdout=subprocess.DEVNULL)
    subprocess.run(['python3','m.py',out]+shots)
BOOT=["wait 300","press START 6 90","press A 6 200","press A 6 200","press A 6 200","wait 300"]
