"""Local, vertical talking-head editor. Run with the path to an edit.json file."""
import json, sys, tempfile, subprocess as sp, os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

fps = 25
spec = Path(sys.argv[1]).resolve()
shots = json.loads(spec.read_text())
os.chdir(spec.parent)
if not shots or any(Path('reel.'+ext).exists() for ext in ['mp4','srt']):
    sys.exit("Use a nonempty edit in a fresh output folder.")
font = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def ff(*args):
    return ['ffmpeg','-nostdin','-v','error','-xerror',*map(str,args)]
def local(name):
    p=Path(name).resolve(strict=True)
    if not p.is_file(): raise ValueError(name)
    return p
def duration(p,kind):
    val=sp.check_output(['ffprobe','-v','error','-select_streams',kind+':0',
        '-show_entries','stream=duration','-of','csv=p=0',str(p)])
    return float(val.strip())
def tc(t):
    s,ms=divmod(round(t*1000),1000)
    return f'{s//3600:02}:{s//60%60:02}:{s%60:02},{ms:03}'
def paint(im,word,y,size,accent=False):
    d=ImageDraw.Draw(im,'RGBA')
    for z in range(size,33,-2):
        f=ImageFont.truetype(font,z)
        if d.textlength(word,font=f)<838: break
    else: raise ValueError('Split caption or title: '+word)
    x=518
    l,t,r,b=d.textbbox((x,y),word,font=f,anchor='mm')
    d.rounded_rectangle((l-23,t-17,r+23,b+17),17,fill='#ff7117' if accent else (10,10,12,220))
    d.text((x,y),word,font=f,anchor='mm',fill='black' if accent else 'white')
def smooth(t):
    t=max(0,min(1,t))
    return t*t*(3-2*t)
srt=[]
offset=0
with tempfile.TemporaryDirectory(dir='.') as tmp:
    folder=Path(tmp).resolve()
    for k,s in enumerate(shots):
        v=local(s['video'])
        a=local(s.get('audio',s['video']))
        start=round(float(s['in'])*fps)/fps
        count=round(float(s['out'])*fps)-round(start*fps)
        dur=count/fps
        if count<3 or start<0 or start+dur>min(duration(v,'v'),duration(a,'a'))+.039:
            raise ValueError(f'Check trim points in beat {k+1}')
        prev=0
        for left,right,words in s['captions']:
            if not (prev<=left<right<=dur+.001 and words.strip()): raise ValueError(words)
            prev=right
            srt.append(f'{len(srt)+1}\n{tc(offset/fps+left)} --> {tc(offset/fps+right)}\n{words}\n\n')
        z0,z1=s.get('zoom',[1,1])
        if min(z0,z1)<1 or max(z0,z1)>1.18: raise ValueError('Zoom out of range')
        part=folder/f'{k}.mov'
        with sp.Popen(ff('-ss',start,'-i',v,'-an','-vf','fps=25,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1','-frames:v',count,'-pix_fmt','rgb24','-f','rawvideo','-'),stdout=sp.PIPE) as src, sp.Popen(ff('-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',fps,'-i','-','-ss',start,'-t',dur,'-i',a,'-map','0:v','-map','1:a:0','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-af',f'afade=in:d=0.005,afade=out:st={dur-.008}:d=0.008','-ar','48000','-ac','1','-c:a','pcm_s16le',part),stdin=sp.PIPE) as enc:
            try:
                for j in range(count):
                    im=Image.frombytes('RGB',(1080,1920),src.stdout.read(1080*1920*3))
                    z=z0+(z1-z0)*smooth(j/(count-1))
                    if z!=1:
                        x=540*(1-1/z); y=765*(1-1/z)
                        im=im.resize(im.size,Image.Resampling.BICUBIC,box=(x,y,x+1080/z,y+1920/z))
                    t=j/fps
                    if s.get('title') and t<1.35:
                        paint(im,s['title'],round(292+60*(1-smooth(t/.24))),78,True)
                    for left,right,w in s['captions']:
                        if left<=t<right: paint(im,w,round(1280+24*(1-smooth((t-left)/.14))),60)
                    enc.stdin.write(im.tobytes())
            finally:
                enc.stdin.close()
            if src.wait() or enc.wait(): raise RuntimeError('Check input media')
        offset+=count
    (folder/'parts.txt').write_text(''.join(f"file '{k}.mov'\n" for k in range(len(shots))))
    sp.run(ff('-f','concat','-i',folder/'parts.txt','-c:v','copy','-af','loudnorm=I=-15:TP=-1.8:LRA=8','-ar',48000,'-c:a','aac','-b:a','192k','-movflags','+faststart','reel.mp4'),check=True)
Path('reel.srt').write_text(''.join(srt))
print('Exported reel.mp4 and reel.srt',offset/fps,'seconds')
