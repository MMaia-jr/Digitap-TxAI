"""Render the reusable expression sheets and 10 seamless MP4/GIF loops."""
import argparse,subprocess,json,hashlib,math
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
from rig import Rig,LOOPS,EXPRESSIONS,OUT_SIZE,ROOT,BG,FPS,ANCHORS,VISEMES

def encoder(path,w,h,fps=FPS):
    return subprocess.Popen(['ffmpeg','-y','-v','error','-threads','2','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)

def render_loop(rig,name):
    p=ROOT/'loops_mp4'/f'{name}.mp4';n=round(LOOPS[name]*FPS);enc=encoder(p,*OUT_SIZE)
    for i in range(n):enc.stdin.write(rig.frame(name,i/n).tobytes())
    enc.stdin.close();assert enc.wait()==0,name
    print(f'{name}: {n} frames @ {FPS} fps',flush=True)
    return p

def gif(p):
    # Lower-res GIF is a convenient preview; the MP4 retains more character detail.
    import cv2, numpy as np
    q=ROOT/'loops_gif'/f'{p.stem}.gif'
    cap=cv2.VideoCapture(str(p)); frames=[]; fps=cap.get(cv2.CAP_PROP_FPS); i=0; k=0
    while True:
        ok,frame=cap.read()
        if not ok:break
        if i>=round(k*fps/10):
            small=cv2.resize(frame,(432,540),interpolation=cv2.INTER_AREA)
            frames.append(Image.fromarray(cv2.cvtColor(small,cv2.COLOR_BGR2RGB)));k+=1
        i+=1
    cap.release(); assert frames,p
    pal=Image.new('RGB',(432,540*3));
    for j,ix in enumerate([0,len(frames)//2,len(frames)//3]):pal.paste(frames[ix],(0,540*j))
    pal=pal.quantize(colors=256,method=Image.Quantize.MEDIANCUT)
    qs=[im.quantize(palette=pal,dither=Image.Dither.NONE) for im in frames]
    qs[0].save(q,save_all=True,append_images=qs[1:],duration=100,loop=0,disposal=1,optimize=False)
    return q

def sheets(rig):
    files=[]
    for k,(name,t,ov) in EXPRESSIONS.items():
        p=ROOT/'expressoes'/f'{k}.png';Image.fromarray(rig.frame(name,t,overrides=ov)).save(p);files.append((k,p))
    cw,ch=380,242; cols=4; pad=20; top=82; rows=math.ceil(len(files)/cols)
    sheet=Image.new('RGB',(cols*cw+2*pad,top+rows*ch+pad),BG);d=ImageDraw.Draw(sheet)
    f=ImageFont.truetype('DejaVuSansMono.ttf',18);big=ImageFont.truetype('DejaVuSansMono.ttf',30)
    d.text((pad,20),'TxAI / COMPANHEIRO A / expressoes',font=big,fill=(0,229,255));d.text((pad,56),'mesma matriz ASCII // rosto e visemes',font=f,fill=(0,239,163))
    for i,(k,p) in enumerate(files):
        im=Image.open(p);crop=im.crop((95,130,778,472));crop.thumbnail((cw-16,ch-40),Image.Resampling.LANCZOS)
        x=pad+i%cols*cw;y=top+i//cols*ch;sheet.paste(crop,(x+(cw-crop.width)//2,y+2));d.text((x+10,y+ch-28),k.replace('_',' '),font=f,fill=(0,229,255))
    sheet.save(ROOT/'folha_expressoes.png')
    poses=['01_neutro','02_curiosidade','03_alegria','10_pensando','11_surpresa','12_carinho','18_desenho','19_digitando','20_despedida']
    cw,ch=320,420;body=Image.new('RGB',(cw*3+40,ch*3+95),BG);d=ImageDraw.Draw(body)
    d.text((20,20),'TxAI / gestos e estados',font=big,fill=(0,229,255));d.text((20,56),'poses de corpo inteiro // A',font=f,fill=(0,239,163))
    for i,k in enumerate(poses):
        im=Image.open(ROOT/'expressoes'/f'{k}.png');im.thumbnail((cw-12,ch-34),Image.Resampling.LANCZOS);x=20+i%3*cw;y=80+i//3*ch;body.paste(im,(x+(cw-im.width)//2,y));d.text((x+9,y+ch-26),k.replace('_',' '),font=f,fill=(0,229,255))
    body.save(ROOT/'folha_gestos.png')

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--skip-gifs',action='store_true');parser.add_argument('--finish-only',action='store_true');a=parser.parse_args()
    if a.finish_only:paths=[ROOT/'loops_mp4'/f'{name}.mp4' for name in LOOPS]
    else:
        rig=Rig();sheets(rig);print('20 PNG + 2 sheets',flush=True)
        paths=[render_loop(rig,name) for name in LOOPS]
    if not a.skip_gifs:
        with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(gif,paths))
    listfile=ROOT/'src'/'concat.txt';listfile.write_text(''.join(f"file '../loops_mp4/{n}.mp4'\n" for n in LOOPS))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(listfile),'-c','copy','-movflags','+faststart',str(ROOT/'demo_10_loops.mp4')],check=True)
    manifest={'version':'1.0','status':'prototype_2_5d','source':'avatar-txai-cyborg.zip / avatar-txai-cyborg-a.png','source_sha256':hashlib.sha256((ROOT/'originais/avatar-txai-cyborg-a.png').read_bytes()).hexdigest(),'base_size':[1080,1350],'render_size':list(OUT_SIZE),'fps':FPS,'background':'#050B14','anchors_px':ANCHORS,'visemes':VISEMES,'loops':[{'name':n,'frames':round(d*FPS),'duration_s':round(d*FPS)/FPS,'mp4':f'loops_mp4/{n}.mp4','gif':None if a.skip_gifs else f'loops_gif/{n}.gif'} for n,d in LOOPS.items()],'expressions':[f'expressoes/{k}.png' for k in EXPRESSIONS],'limitations':['procedural 2.5D from flattened ASCII raster; not a 3D mesh','mouth shapes illustrative, not aligned to an audio track','forearm gestures approximate; no finger articulation','pure ASCII original supplied; no exact text matrix exported for every deformed frame','GIF palette and resolution reduced; MP4 preferred for film']}
    (ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
if __name__=='__main__':main()
