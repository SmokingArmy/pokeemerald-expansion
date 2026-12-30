import subprocess,json
O='/mnt/user-data/outputs/';I=O+'multiverse_gameplay_video.mp4';m={n:t for t,n in json.load(open('p1.json'))['marks']};e=json.load(open('p1.json'))['marks'][-1][0]
S=[(9,4),(29,3),(m['evermere']-1,4.5),(m['blocker']+.6,4),(m['portal']+.8,18),(m['pick']-12,5),(m['route 102']+44,3),(m['bookcase']+6.4,3),(m['lab']+18,4),(e+12,4),(e+34,18),(e+57,4),(e+89,6)]
f='';n=len(S)
for k,(a,d) in enumerate(S):f+=f"[0:v]trim={a}:{a+d},setpts=PTS-STARTPTS,scale=720:480:flags=neighbor,fade=in:d=0.2,fade=out:st={d-.2}:d=0.2[v{k}];[0:a]atrim={a}:{a+d},asetpts=PTS-STARTPTS,afade=in:d=0.2,afade=out:st={d-.2}:d=0.2[a{k}];"
f+=''.join(f'[v{k}][a{k}]' for k in range(n))+f'concat=n={n}:v=1:a=1[v][a]'
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',I,'-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',O+'multiverse_short_video.mp4'],check=True)
