exec(open('ch1.py').read().replace("'n0.st'","'B2.st'").split("ships()\ndo(")[0])
import subprocess
new=subprocess.run("git log --since=2026-11-01 --diff-filter=A --name-only --format= -- data/maps | grep map.json | cut -d/ -f3 | sort -u",shell=True,cwd='/home/claude/repo',capture_output=True,text=True).stdout.split()
ships();allseen=set()
def run(m,x,y):
    seen={}
    def g(q,a,c):seen.setdefault(q,set()).add((a,c));return False
    world.search((m,x,y,0),g,surf=True);n=set(seen)-allseen;allseen.update(seen);print(m,len(seen),'new:',[q for q in new if q in n][:60]);return seen
run(b.map,*b.pos)
for m,x,y in(('FrostlinePass',30,47),('FrostlinePass',30,30),('FrostlinePass',20,22),('Northveil',30,50)):run(m,x,y)
run('Stillworld',30,70);print('LEFT',[m for m in new if m not in allseen]);sys.exit()
for q in SW:
    if any(k in q[0]+q[4] for k in('Northveil','Crownreach','Summit','LeagueSquare','Silver','Blue','Stillw','KantoSa')) and q[0]!=q[4]:print(q[:7])
