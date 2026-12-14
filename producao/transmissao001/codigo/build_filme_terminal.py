#!/usr/bin/env python3
import subprocess, os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
BASE=os.path.expanduser('~/workspace/goals/instagram-que-monetiza-de-forma-sustent-vel/files')
OUT=os.path.join(BASE,'filme-terminal'); os.makedirs(OUT,exist_ok=True)
W,H,FPS=1080,1920,12
scenes=[
 ('proposta-visual-terminal/quadro-chave-01.png','> txai --iniciar','[ok] territorio: itaperuna // rio muriae'),
 ('proposta-visual-terminal/quadro-chave-03.png','> historia --consultar 1920','[ok] 277.355 sacas // quem se beneficia?'),
 ('proposta-visual-terminal/quadro-chave-02.png','> memoria.ancestral --recuperar','[ok] guardar semente e guardar futuro'),
 ('filme-terminal/media-generation-filme-terminal-cena5-lingua-0-eb0e440f-8dc2-4ef9-bbf0-82711de1c9e5.webp','> lingua.viva --retomar','[ok] conhecimento vivo, nao arquivo morto'),
 ('filme-terminal/media-generation-filme-terminal-cena6-presente-0-237708e0-996c-416d-8d3b-6299aa1dd3d9.webp','> rio.muriae --escutar','[ok] necessidade encontrando capacidade'),
 ('proposta-visual-terminal/quadro-chave-04.png','> digitap --conectar','[ok] sonhar planejar realizar celebrar'),
 ('filme-terminal/media-generation-filme-terminal-cena7-codigo-0-83047b2f-36c0-4c0e-875d-0cbcdc15f929.webp','> codigo.aberto --confluir','[ok] autonomia // nao dependencia'),
 ('filme-terminal/media-generation-filme-terminal-cena8-planeta-0-46a4ed1a-8ce9-432f-86ec-1e26836badef.webp','> digitap.com.br','do territorio para o mundo _'),
]
def dur(p):
 return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
durs=[dur(os.path.join(OUT,'audio',f'cena{i+1}.mp3'))+0.45 for i in range(8)]
total=sum(durs)+1.5
print('durs',durs,'total',total)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',40)
font2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',34)
imgs=[]
for path,_,_ in scenes:
 im=Image.open(os.path.join(BASE,path)).convert('RGB')
 # crop center 9:16, upscale headroom
 im=im.resize((1260,2240))
 imgs.append(im)
# audio: concat voice with 0.9 pad, pad chords + key clicks generated via ffmpeg aeval? Build wav in python
import wave,struct
SR=44100; N=int(total*SR); buf=[0.0]*N
chords=[(110,164.81,220),(98,146.83,196),(87.31,130.81,174.61),(110,164.81,261.63)]
for n in range(N):
 t=n/SR; ch=chords[int(t//18)%4]; env=0.5+0.5*math.sin(2*math.pi*t/18)
 buf[n]+=0.035*env*sum(math.sin(2*math.pi*f*t) for f in ch)/3
 buf[n]+=0.012*math.sin(2*math.pi*55*t)
# river noise soft in middle
random.seed(7); last=0
for n in range(N):
 t=n/SR
 if 55<t<105:
  last=0.98*last+0.02*random.uniform(-1,1); buf[n]+=last*0.25
# key clicks at scene starts typing
starts=[]; acc=0.4
for d in durs: starts.append(acc); acc+=d
for s in starts:
 for k in range(22):
  t0=s+0.15+k*0.07; i0=int(t0*SR)
  for j in range(900):
   if i0+j<N: buf[i0+j]+=0.12*math.exp(-j/120)*random.uniform(-1,1)
with wave.open('/tmp/trilha-original.wav','wb') as w:
 w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
 w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*32767)))) for x in buf))
# voice concat
inputs=[]; filt=[]
for i,d in enumerate(durs):
 inputs+=['-i',os.path.join(OUT,'audio',f'cena{i+1}.mp3')]
 filt.append(f'[{i}:a]adelay={int(starts[i]*1000)}|{int(starts[i]*1000)},apad[a{i}]')
filt.append(''.join(f'[a{i}]' for i in range(8))+f'amix=inputs=8:normalize=0,atrim=0:{total}[voice]')
subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filt),'-map','[voice]','/tmp/voz.wav'],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/voz.wav','-i','/tmp/trilha-original.wav','-filter_complex','[0:a]volume=1.0[v];[1:a]volume=0.55[m];[v][m]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]','-map','[a]','-t',str(total),os.path.join(OUT,'audio-final.wav')],check=True)
# video pipe
proc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',os.path.join(OUT,'audio-final.wav'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','veryfast','-c:a','aac','-b:a','160k','-shortest',os.path.join(BASE,'transmissao001-filme-terminal-revisao.mp4')],stdin=subprocess.PIPE)
frame=0
for si,(path,cmd,ok) in enumerate(scenes):
 nf=int(durs[si]*FPS)+(int(1.5*FPS) if si==7 else 0)
 for f in range(nf):
  p=f/max(1,nf-1); zoom=1.0+0.09*p if si%2==0 else 1.09-0.09*p
  cw,ch=int(1260/zoom),int(2240/zoom); x=(1260-cw)//2+int(18*math.sin(p*math.pi)); y=(2240-ch)//2
  im=imgs[si].crop((x,y,x+cw,y+ch)).resize((W,H))
  # fade in/out 0.4s
  fade=min(1,f/(0.4*FPS),(nf-f)/(0.4*FPS)) if si<7 else min(1,f/(0.4*FPS))
  if fade<1: im=ImageEnhance.Brightness(im).enhance(0.25+0.75*fade)
  d=ImageDraw.Draw(im,'RGBA')
  d.rectangle([0,H-250,W,H],fill=(3,10,20,225))
  d.line([0,H-250,W,H-250],fill=(0,229,255,255),width=3)
  typed=cmd[:max(1,int(len(cmd)*min(1,f/(1.6*FPS))))]
  cursor='_' if (f//8)%2==0 else ' '
  d.text((48,H-205),typed+cursor,font=font,fill=(0,229,255))
  if f>1.8*FPS: d.text((48,H-135),ok,font=font2,fill=(0,239,163))
  d.text((48,H-70),f'transmissao_001 // {si+1:02d}/08',font=font2,fill=(255,46,166))
  proc.stdin.write(im.tobytes()); frame+=1
proc.stdin.close(); proc.wait()
print('frames',frame)
# cover frame scene1 captioned via ffmpeg extract 3s
subprocess.run(['ffmpeg','-y','-v','error','-ss','3','-i',os.path.join(BASE,'transmissao001-filme-terminal-revisao.mp4'),'-frames:v','1',os.path.join(BASE,'transmissao001-capa-filme-terminal.png')],check=True)
# locution concat copy
subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/voz.wav','-codec:a','libmp3lame','-b:a','160k',os.path.join(BASE,'locucao-transmissao001-filme-terminal.mp3')],check=True)
