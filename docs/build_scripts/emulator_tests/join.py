import json,subprocess
P=[json.load(open(f'p{i}.json')) for i in(1,2,3)];fps=P[0]['fps'];sr=P[0]['sr']
dur=lambda i:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'p{i}.mkv']))
cuts=[{'bellin store','blocker','route 102','dresco','red door','bookcase'},{'islands','orion'},{'pad'}];SEG=[]
for i,p in enumerate(P):
    end=dur(i+1)-.1
    if i==0:end=min(end,p['marks'][-1][0])
    t=[0]+[m for m,n in p['marks'] if n in cuts[i]]+[end];SEG+=[(i,a+.03,b-.03) for a,b in zip(t,t[1:])]
f=''
for k,(i,a,b) in enumerate(SEG):
    L=b-a;f+=f"[{2*i}:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=960:640:flags=neighbor,fade=in:d=0.25,fade=out:st={L-.25}:d=0.25[v{k}];[{2*i+1}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=in:d=0.25,afade=out:st={L-.25}:d=0.25[a{k}];"
f+=''.join(f'[v{k}][a{k}]' for k in range(len(SEG)))+f'concat=n={len(SEG)}:v=1:a=1[v][a]'
c=['ffmpeg','-loglevel','error','-y']
for i in(1,2,3):c+=['-i',f'p{i}.mkv','-f','s16le','-ar',str(int(sr)),'-ac','2','-i',f'p{i}.pcm']
subprocess.run(c+['-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart','/mnt/user-data/outputs/multiverse_gameplay_video.mp4'],check=True);print(SEG)
