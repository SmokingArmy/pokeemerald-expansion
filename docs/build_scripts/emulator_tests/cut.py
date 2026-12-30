import json,subprocess
from PIL import Image,ImageDraw,ImageFont
T=['FIRE LINE','WATER LINE','GRASS LINE'];F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
import os
if not os.path.exists(F):F='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
C=[(248,120,16),(56,176,248),(168,232,24)]
for l in range(3):
    J=json.load(open(f'v{l}.json'));M=J['marks'];S=[(t,x) for t,x in M if 'walk' in x or 'battle' in x];inp=[];fl='[0:v]scale=720:480:flags=neighbor,pad=720:540:0:60:color=0x081828[v0];'
    for i,(t,x) in enumerate(S):
        im=Image.new('RGBA',(720,60),(0,0,0,0));d=ImageDraw.Draw(im);n,w=x.split();d.text((18,14),n.capitalize(),font=ImageFont.truetype(F,28),fill=C[l]);z='Walking and cry' if w=='walk' else 'Battle';q=ImageFont.truetype(F,20);d.text((702-d.textlength(z,font=q),20),z,font=q,fill=(200,224,240));im.save(f'c{l}_{i}.png');inp+=['-i',f'c{l}_{i}.png']
        e=S[i+1][0] if i+1<len(S) else 9999;fl+=f"[v{i}][{i+2}:v]overlay=0:0:enable='between(t,{t},{e-.02})'[v{i+1}];"
    out=f'/mnt/user-data/outputs/starters_{("fire","water","grass")[l]}.mp4'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'v{l}.mkv','-f','s16le','-ar',str(int(J['sr'])),'-ac','2','-i',f'v{l}.pcm']+inp+['-filter_complex',fl.rstrip(';'),'-map',f'[v{len(S)}]','-map','1:a','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
    p=subprocess.run(['ffprobe','-v','error','-show_entries','stream=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout.split();print(out,p,os.path.getsize(out)//1024,'KB')
    subprocess.run(f'ffmpeg -loglevel error -y -i {out} -vf fps=1/3,scale=240:-1,tile=8x9 -frames:v 1 /tmp/fr/c{l}.png',shell=True)
