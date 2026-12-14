"""TxAI Companion A: deterministic 2.5D animation over the approved ASCII raster.
Coordinates are pixels of the original 1080x1350 art. No new avatar is generated.
"""
from pathlib import Path
import math
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]
BASE_SIZE=(1080,1350)
OUT_SIZE=(864,1080)
BG=(5,11,20)
FPS=24
LOOPS={
 'idle':2.8,'falando':2.5,'curiosidade':2.4,'alegria':2.4,'pensando':2.8,
 'surpresa':1.8,'carinho':2.8,'desenhando':2.6,'digitando':2.4,'despedida':2.6}
# Source-space anchors; neutral artwork is not modified on disk.
ANCHORS={'olho_esquerdo':[379,405],'olho_direito':[703,397], 'boca':[546,493],
         'cabeca':[540,560],'folha':[350,178],'antena':[658,175],
         'luz_antena':[684,93],'semente':[550,721], 'mao_esquerda':[437,748],
         'mao_direita':[650,744],'ombro_direito':[792,594], 'base':[540,1160]}
VISEMES={'REST':(1.0,0.0),'MBP':(.85,.10),'A':(1.0,.96),'E':(1.16,.48),'I':(1.2,.26),
         'O':(.70,.90),'U':(.48,.65),'FV':(.98,.22),'L':(.86,.48),'S':(1.05,.30)}

def state(name,phase):
    if phase<=0 or phase>=1: phase=0.0
    t=phase; a=math.sin(math.pi*t)**2; w=2*math.pi*t
    s=dict(amp=a,breath=3.6*a,body_y=-2.6*a,body_x=0.,lean=0.,head=0.,
      eye_x=0.,eye_y=0.,eye_sx=1.,eye_sy=1.,arc=0.,wink=0.,mouth='REST',speech=0.,
      leaf=1.6*a*math.sin(2*w),antenna=2.0*a*math.sin(w),antenna_light=.16*a,
      seed=.12*a,hand_lx=0.,hand_ly=0.,hand_rx=0.,hand_ry=0.,effect='')
    if name=='idle':
        s['eye_sy']=1-.89*math.exp(-((t-.58)/.045)**2)*a
    elif name=='falando':
        s.update(head=1.6*a*math.sin(2*w),eye_y=-3*a, mouth=['A','E','O','I','MBP','U','S','A'][int(t*8)%8],speech=a*(.54+.46*abs(math.sin(7*w))),antenna_light=.40*a)
    elif name=='curiosidade':
        s.update(lean=1.8*a,head=-6*a,eye_sx=1+.12*a,eye_sy=1+.16*a,eye_x=8*a,eye_y=-5*a,leaf=13*a,antenna=9*a,antenna_light=.45*a,seed=.24*a)
    elif name=='alegria':
        hop=a*(.55+.45*math.sin(2*w)**2)
        s.update(body_y=-52*hop,body_x=4*a*math.sin(w),lean=2.1*a*math.sin(w),head=3.5*a*math.sin(w),eye_sy=1-.82*a,arc=25*a,mouth='E',speech=.72*a,leaf=12*a*math.sin(3*w),antenna=12*a*math.sin(3*w),seed=.58*a,effect='spark')
    elif name=='pensando':
        s.update(head=-4.4*a,eye_x=-19*a,eye_y=-20*a,eye_sy=1-.13*a,antenna=15*a*math.sin(2*w),antenna_light=.42*a,leaf=-6*a,effect='question')
    elif name=='surpresa':
        bump=a*(.8+.2*math.cos(w)**2)
        s.update(body_y=-35*bump,head=1.0*a,eye_sx=1+.20*a,eye_sy=1+.20*a,eye_y=-9*a,mouth='O',speech=a,antenna_light=.8*a,leaf=-16*a,antenna=-8*a,seed=.50*a,effect='bang')
    elif name=='carinho':
        s.update(head=4*a,eye_y=13*a,eye_sy=1-.56*a,arc=8*a,hand_lx=12*a,hand_ly=-7*a,hand_rx=-12*a,hand_ry=-7*a,seed=.60*a*(.6+.4*math.sin(2*w)**2),leaf=4*a,antenna_light=.20*a,effect='love')
    elif name=='desenhando':
        s.update(head=-4*a,eye_x=22*a,eye_y=8*a,eye_sy=1-.17*a,hand_rx=65*a+15*a*math.sin(3*w),hand_ry=-17*a+14*a*math.cos(3*w),seed=.22*a,effect='draw')
    elif name=='digitando':
        s.update(head=3*a,eye_y=22*a,eye_sy=1-.20*a,hand_lx=-12*a,hand_rx=13*a,hand_ly=18*a+9*a*math.sin(6*w),hand_ry=19*a-9*a*math.sin(6*w),antenna_light=.45*a,seed=.17*a,effect='type')
    elif name=='despedida':
        s.update(body_x=7*a*math.sin(w),lean=2*a*math.sin(w),head=3*a*math.sin(w),eye_sy=1-.16*a,arc=7*a,mouth='E',speech=.40*a,hand_rx=0.,hand_ry=0.,leaf=8*a*math.sin(2*w),antenna=8*a*math.sin(2*w),effect='wave')
    elif name!='idle': raise KeyError(name)
    if t==0: s.update(amp=0.,breath=0.,body_y=0.,body_x=0.,lean=0.,head=0.,eye_x=0.,eye_y=0.,eye_sx=1.,eye_sy=1.,arc=0.,wink=0.,mouth='REST',speech=0.,leaf=0.,antenna=0.,antenna_light=0.,seed=0.,hand_lx=0.,hand_ly=0.,hand_rx=0.,hand_ry=0.,effect='')
    return s

def smooth_mask(xx,yy,cx,cy,rx,ry):
    r=((xx-cx)/rx)**2+((yy-cy)/ry)**2
    return np.clip(1-r,0,1)**2

def rotate_map(x,y,cx,cy,degrees):
    a=math.radians(degrees); c=math.cos(a); s=math.sin(a)
    dx=x-cx;dy=y-cy
    return cx+c*dx+s*dy,cy-s*dx+c*dy

def mix(a,b,alpha):
    return np.clip(a.astype(np.float32)*(1-alpha)+b.astype(np.float32)*alpha,0,255).astype(np.uint8)

class Eye:
    def __init__(self,base,cx,cy):
        self.cx=cx;self.cy=cy; self.x0=cx-120;self.y0=cy-99
        self.x1=cx+120;self.y1=cy+99
        self.src=base[self.y0:self.y1,self.x0:self.x1].copy()
        yy,xx=np.mgrid[0:198,0:240].astype(np.float32); self.x=xx;self.y=yy
        # Isolate the illuminated iris, leaving the surrounding dark face and housing intact.
        r=((xx-120)/100)**2+((yy-99)/79)**2
        spatial=np.clip((1.12-r)/.24,0,1)
        lum=self.src.max(axis=2).astype(np.float32)
        cyan=np.clip((self.src[:,:,2].astype(np.float32)-self.src[:,:,0].astype(np.float32)+15)/60,0,1)
        self.mask=(spatial*np.clip((lum-24)/70,0,1)*cyan).astype(np.float32)
        self.dark=mix(self.src,np.broadcast_to(np.array([7,19,28],np.uint8),self.src.shape),self.mask[:,:,None])
        self.rgb=self.src.astype(np.float32)*self.mask[:,:,None]
    def apply(self,canvas,s,side):
        sx=s['eye_sx'];sy=max(.10,s['eye_sy']-(s['wink'] if side==0 else 0)); arc=s['arc']
        dx=s['eye_x'];dy=s['eye_y']
        if abs(sx-1)+abs(sy-1)+abs(dx)+abs(dy)+abs(arc)<1e-5:return
        mx=((self.x-120-dx)/sx+120).astype(np.float32)
        curve=arc*np.clip(((self.x-120-dx)/85)**2,0,1.3)-.55*arc
        my=((self.y-99-dy-curve)/sy+99).astype(np.float32)
        rgb=cv2.remap(self.rgb,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        alpha=cv2.remap(self.mask,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)[:,:,None]
        canvas[self.y0:self.y1,self.x0:self.x1]=np.clip(self.dark.astype(np.float32)*(1-alpha)+rgb,0,255).astype(np.uint8)

class Rig:
    def __init__(self,source=None,out_size=OUT_SIZE):
        self.source=Path(source or ROOT/'originais/avatar-txai-cyborg-a.png'); self.out_size=out_size
        im=Image.open(self.source).convert('RGB'); assert im.size==BASE_SIZE
        self.base=np.array(im); self.base[1218:]=BG # remove existing footer only
        self.eyes=[Eye(self.base,*ANCHORS[k]) for k in ('olho_esquerdo','olho_direito')]
        self.font=ImageFont.truetype('DejaVuSansMono.ttf',11)
        self.fx_font=ImageFont.truetype('DejaVuSansMono.ttf',21)
        self.big_font=ImageFont.truetype('DejaVuSansMono.ttf',34)
        ow,oh=out_size
        self.X,self.Y=np.meshgrid(np.arange(ow,dtype=np.float32)*1080/ow,np.arange(oh,dtype=np.float32)*1350/oh)
        x,y=self.X,self.Y
        self.hmask=(np.clip((650-y)/140,0,1)*np.clip((y+30)/90,0,1)).astype(np.float32)
        self.lmask=smooth_mask(x,y,350,130,155,120)
        self.amask=smooth_mask(x,y,681,105,92,132)
        self.arm_l=smooth_mask(x,y,425,750,177,110)
        self.arm_r=smooth_mask(x,y,690,748,204,145)
        self.arm_l*=1-smooth_mask(x,y,550,720,99,103)
        self.arm_r*=1-smooth_mask(x,y,550,720,110,113)
        # Light modulation preserves original character shapes and colours.
        self.lights=[]
        for cx,cy,rx,ry in [(684,93,65,60),(550,720,128,123)]:
            x0,x1=max(0,cx-rx),min(1080,cx+rx);y0,y1=max(0,cy-ry),min(1218,cy+ry)
            yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32)
            self.lights.append((x0,x1,y0,y1,smooth_mask(xx,yy,cx,cy,rx,ry)[:,:,None]))
        self.mouths={v:self.make_mouth(v) for v in VISEMES if v!='REST'}
        # Articulated right forearm cut from the actual raster; no new limb design.
        alpha=np.zeros(self.base.shape[:2],np.uint8)
        poly=np.array([(625,700),(680,692),(753,714),(820,710),(884,710),(919,731),(918,766),(871,797),(805,789),(740,778),(682,759),(631,742)],np.int32)
        cv2.fillPoly(alpha,[poly],255)
        alpha=cv2.GaussianBlur(alpha,(17,17),4).astype(np.float32)/255
        # Protect the seed and keep the elbow anchored to the original upper arm.
        yy,xx=np.mgrid[0:1350,0:1080].astype(np.float32)
        alpha*=1-np.clip((1-((xx-550)/112)**2-((yy-721)/100)**2)*4,0,1)
        alpha*=np.clip((930-xx)/32,0,1)
        self.arm_alpha=alpha
        self.arm_rgb=self.base.astype(np.float32)*alpha[:,:,None]
        self.arm_bg=self.base.copy()
        # Fill the previously occluded torso with a strip of the original ASCII texture.
        self.arm_bg[680:815,610:935]=np.clip(self.base[800:935,610:935].astype(np.float32)*.82,0,255).astype(np.uint8)
    def wave_arm(self,canvas,s,t):
        a=s['amp']; angle=-a*(68+12*math.sin(6*math.pi*t))
        if a<.0001:return
        # Lower part fades into a dark shoulder; rotate the source forearm around the elbow.
        clear=self.arm_alpha[:,:,None]*min(1,a*2.1)
        canvas[:]=mix(canvas,self.arm_bg,clear)
        m=cv2.getRotationMatrix2D((889,750),angle,1)
        alpha=cv2.warpAffine(self.arm_alpha,m,BASE_SIZE,flags=cv2.INTER_LINEAR)[:,:,None]
        rgb=cv2.warpAffine(self.arm_rgb,m,BASE_SIZE,flags=cv2.INTER_LINEAR)
        canvas[:]=np.clip(canvas.astype(np.float32)*(1-alpha)+rgb,0,255).astype(np.uint8)
    def make_mouth(self,v):
        # Small glyph-based mouth aperture. Alpha covers only the local mouth region.
        x0,y0,x1,y1=486,461,607,529
        patch=Image.fromarray(self.base[y0:y1,x0:x1].copy())
        d=ImageDraw.Draw(patch); w,op=VISEMES[v]; cx,cy=60,33
        rx=34*w; ry=5+15*op
        if v=='MBP':ry=3
        yy,xx=np.mgrid[0:68,0:121].astype(np.float32)
        # Soften the original cyan smile under new viseme but retain orange face texture.
        a=smooth_mask(xx,yy,cx,cy,58,30)
        arr=np.array(patch); arr=mix(arr,np.broadcast_to(np.array([9,19,25],np.uint8),arr.shape),(.86*a)[:,:,None]);patch=Image.fromarray(arr);d=ImageDraw.Draw(patch)
        glyphs=':;{}[]01()_=-'
        for gy in range(6,63,9):
            for gx in range(7,115,7):
                q=((gx-cx)/rx)**2+((gy-cy)/max(ry,3))**2
                if q<.70:
                    d.text((gx-3,gy-5),' ',font=self.font,fill=(8,20,29))
                elif q<1.65:
                    j=(gx//7+gy//9*3)%len(glyphs)
                    color=(122,244,252) if q<1.18 else (13,110,137)
                    d.text((gx-3,gy-5),glyphs[j],font=self.font,fill=color,stroke_width=0)
        return (x0,y0,x1,y1,np.array(patch))
    def fx(self,canvas,s,t):
        a=s['amp'];kind=s['effect']
        if not kind or a<.012:return canvas
        im=Image.fromarray(canvas);d=ImageDraw.Draw(im)
        def glyph(x,y,g,k=1.,color=(0,229,255),font=None):
            opacity=np.clip(a*k,0,1); c=tuple(int(BG[i]+(color[i]-BG[i])*opacity) for i in range(3)); d.text((int(x),int(y)),g,fill=c,font=font or self.fx_font)
        if kind in ('spark','love','bang','wave'):
            for i in range(7 if kind=='spark' else 3):
                ang=i*2.399963+math.pi*t;rad=340+35*math.sin(math.pi*t)
                x=540+math.cos(ang)*rad;y=540+math.sin(ang)*rad*.83
                if kind=='wave':x=880+12*i;y=550+35*i
                if kind=='love':x=390+100*i;y=620-32*math.sin(i+t*3.14)
                if kind=='bang':x=860+22*i;y=260+20*i
                glyph(x,y,['+','*','.','<','>','!','~'][i%7],.65,color=(255,46,166) if i%2 else (0,229,255))
        elif kind=='question':
            # Composed out of characters, not a pictogram overlay.
            pat=[' ## ','#  #','   #','  # ','  # ','    ','  # ']
            for r,line in enumerate(pat):
                for c,ch in enumerate(line):
                    if ch!=' ':glyph(885+c*15,240+r*19,'?',.90,(0,229,255),self.fx_font)
        elif kind=='draw':
            # Terminal sketch emerges stroke by stroke while right hand moves.
            n=max(1,int(a*17));pts=[]
            for i in range(n):
                u=i/16*2*math.pi; x=864+62*math.sin(u); y=739+44*math.cos(u)
                glyph(x,y,'+' if i%4==0 else '.',.88,(0,229,255))
            glyph(845,809,'> sketch_',.80,(0,239,163))
        elif kind=='type':
            chars=['>','{','01','=>','}','_']
            for i in range(5):
                y=850-45*i-22*math.sin(t*2*math.pi+i)
                glyph(430+i*42,y,chars[i],.65,(0,239,163) if i%2 else (0,229,255))
        return np.array(im)
    def frame(self,name,t,viseme=None,speech=None,overrides=None):
        s=state(name,t)
        if overrides:s.update(overrides)
        if viseme is not None:s['mouth']=viseme;s['speech']=float(1 if speech is None else speech)
        canvas=self.base.copy()
        for i,e in enumerate(self.eyes):e.apply(canvas,s,i)
        if s['mouth']!='REST' and s['speech']>1e-5:
            x0,y0,x1,y1,patch=self.mouths[s['mouth']]
            canvas[y0:y1,x0:x1]=mix(canvas[y0:y1,x0:x1],patch,min(1,s['speech']))
        for gain,(x0,x1,y0,y1,mask) in zip([s['antenna_light'],s['seed']],self.lights):
            if gain:
                reg=canvas[y0:y1,x0:x1].astype(np.float32)
                canvas[y0:y1,x0:x1]=np.clip(reg*(1+gain*mask),0,255).astype(np.uint8)
        x,y=self.X,self.Y
        # Global body, neck pivot and localized organic displacements.
        mx,my=rotate_map(x-s['body_x'],y-s['body_y'],540,1160,s['lean'])
        my=(my-1160)/(1+s['breath']/900)+1160
        if s['head']:
            hx,hy=rotate_map(mx,my,540,560,s['head']);mx=mx+(hx-mx)*self.hmask;my=my+(hy-my)*self.hmask
        if s['leaf']:
            lx,ly=rotate_map(mx,my,350,178,s['leaf']);mx=mx+(lx-mx)*self.lmask;my=my+(ly-my)*self.lmask
        if s['antenna']:
            ax,ay=rotate_map(mx,my,658,175,s['antenna']);mx=mx+(ax-mx)*self.amask;my=my+(ay-my)*self.amask
        mx=mx-s['hand_lx']*self.arm_l-s['hand_rx']*self.arm_r
        my=my-s['hand_ly']*self.arm_l-s['hand_ry']*self.arm_r
        if name=='despedida':self.wave_arm(canvas,s,t)
        canvas=self.fx(canvas,s,t)
        return cv2.remap(canvas,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=BG)

# Static expression presets; all use the same source raster and anchors.
EXPRESSIONS={
 '01_neutro':('idle',0,{}),'02_curiosidade':('curiosidade',.5,{}),'03_alegria':('alegria',.5,{'body_y':0}),
 '04_falando_A':('idle',0,{'mouth':'A','speech':1}),'05_falando_E':('idle',0,{'mouth':'E','speech':1}),
 '06_falando_I':('idle',0,{'mouth':'I','speech':1}),'07_falando_O':('idle',0,{'mouth':'O','speech':1}),
 '08_falando_U':('idle',0,{'mouth':'U','speech':1}),'09_falando_MBP':('idle',0,{'mouth':'MBP','speech':1}),
 '10_pensando':('pensando',.5,{}),'11_surpresa':('surpresa',.5,{'body_y':0}),
 '12_carinho':('carinho',.5,{}),'13_tristeza':('idle',0,{'head':5,'eye_y':15,'eye_sy':.73,'arc':-10}),
 '14_sono':('idle',0,{'head':5,'eye_sy':.12,'antenna_light':-.1}),
 '15_ironia_leve':('idle',0,{'head':-3,'eye_x':9,'eye_sy':.78,'wink':.54,'mouth':'E','speech':.5}),
 '16_concentracao':('desenhando',.5,{'effect':'','eye_sy':.78}),
 '17_camera':('idle',0,{'eye_sx':1.05,'eye_sy':1.05,'antenna_light':.18}),
 '18_desenho':('desenhando',.5,{}), '19_digitando':('digitando',.5,{}),'20_despedida':('despedida',.5,{})}
