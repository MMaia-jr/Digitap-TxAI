import numpy as np, math, json, os, sys
from PIL import Image, ImageDraw, ImageFont
rng=np.random.default_rng(7)
COLS,ROWS,CELL=90,160,12
W,H=1080,1920
yy,xx=np.mgrid[0:ROWS,0:COLS]
X=xx/COLS; Y=yy/COLS  # Y 0..1.778
PAL=np.array([[0,229,255],[255,45,170],[240,248,255],[70,140,220],[255,120,210],[80,230,140],[255,180,90]],dtype=np.float32)
BG=np.array([3,6,18],dtype=np.float32)
def noise(sx=12,sy=20,seed=1):
    r=np.random.default_rng(seed).random((sy,sx)).astype(np.float32)
    im=Image.fromarray((r*255).astype(np.uint8)).resize((COLS,ROWS),Image.BICUBIC)
    return np.asarray(im).astype(np.float32)/255
def segdist(x1,y1,x2,y2):
    px,py=X-x1,Y-y1; dx,dy=x2-x1,y2-y1
    t=np.clip((px*dx+py*dy)/(dx*dx+dy*dy),0,1)
    return np.hypot(px-dx*t,py-dy*t)
def line(x1,y1,x2,y2,w=0.008): return np.exp(-(segdist(x1,y1,x2,y2)**2)/(2*w*w))
def blob(cx,cy,s): return np.exp(-(((X-cx)**2+(Y-cy)**2)/(2*s*s)))
def ring(cx,cy,r,w=0.008): return np.exp(-((np.hypot(X-cx,Y-cy)-r)**2)/(2*w*w))
def rect(x1,y1,x2,y2): return ((X>=x1)&(X<=x2)&(Y>=y1)&(Y<=y2)).astype(np.float32)
def base(seed=1,amp=0.10): return noise(14,24,seed)*amp
def field(lum,col): return np.clip(lum,0,1).astype(np.float32),col.astype(np.int32)

def sc_no(seed=3):
    lum=base(seed,0.08); col=np.zeros_like(lum,dtype=int)
    cx,cy=0.5,0.82
    for i in range(26):
        a=i/26*2*math.pi; r=0.10+0.16*((i*37)%10)/10
        lum+=blob(cx+r*math.cos(a),cy+r*math.sin(a)*1.15,0.012)*0.9
        lum+=line(cx,cy,cx+r*math.cos(a),cy+r*math.sin(a)*1.15,0.003)*0.35
    lum+=blob(cx,cy,0.05)*1.2+ring(cx,cy,0.30,0.006)*0.5+ring(cx,cy,0.42,0.005)*0.3
    col=np.where(np.hypot(X-cx,Y-cy)<0.16,1,0); col=np.where(lum>0.85,2,col)
    return field(lum,col)
def sc_rio(seed=5,floresta=1.0):
    lum=base(seed,0.07); col=np.zeros_like(lum,dtype=int)
    # main river meander top->bottom
    cx=0.5+0.20*np.sin(Y*3.4+0.6)
    lum+=np.exp(-((X-cx)**2)/(2*0.045**2))*0.95
    lum+=np.exp(-((X-cx)**2)/(2*0.11**2))*0.35
    # tributaries
    for (x1,y1) in [(0.05,0.25),(0.95,0.45),(0.08,0.85),(0.92,1.15),(0.15,1.45)]:
        xm=0.5+0.20*math.sin(y1*3.4+0.6+0.35)
        lum+=line(x1,y1,xm,y1+0.35,0.016)*0.7
    # forest canopy blobs away from river
    n=noise(18,30,seed+2)
    forest=np.clip(n-0.45,0,1)*1.6*floresta*np.clip(np.abs(X-cx)-0.10,0,1)*3
    lum+=forest*0.55
    col=np.where(forest>0.28,1,0); col=np.where(lum>0.9,2,col)
    return field(lum,col)
def sc_cestaria(seed=8):
    lum=base(seed,0.05); col=np.zeros_like(lum,dtype=int)
    # basket trapezoid weave
    top,bottom=0.55,1.32; half=0.24+0.13*(Y-top)/(bottom-top)
    inside=(Y>top)&(Y<bottom)&(np.abs(X-0.5)<half)
    weave=((np.floor(X*36)+np.floor(Y*36))%2)*0.5+0.5
    diag=0.5+0.5*np.sin((X+Y)*90)
    lum+=inside*(0.35+0.45*weave*diag)
    lum+=np.where(inside&(np.abs(np.abs(X-0.5)-half)<0.012),0.8,0)
    lum+=np.exp(-(((np.hypot((X-0.5)/0.25,(Y-0.55)/0.07)-1)**2)/(2*0.06**2)))*0.95
    # fibers rising
    for i in range(-4,5):
        lum+=line(0.5+i*0.05,0.55,0.5+i*0.095,0.14,0.004)*0.55
    col=np.where(inside,1,0); col=np.where(lum>0.9,2,col)
    return field(lum,col)
def sc_pedra_ceramica(seed=9):
    lum=base(seed,0.05); col=np.zeros_like(lum,dtype=int)
    # stone axe / lascada left: polygon-ish ellipse pointed
    d=np.hypot((X-0.27)/0.17,(Y-0.85)/0.34)
    stone=np.clip(1.15-d,0,1); facets=0.5+0.5*np.sin(X*70+Y*45)
    lum+=stone*(0.35+0.5*facets)
    lum+=np.where(np.abs(d-1)<0.05,0.7,0)
    # ceramic vase right: profile radius vs y
    prof=0.05+0.15*np.exp(-((Y-0.95)**2)/(2*0.22**2))+0.07*np.exp(-((Y-0.52)**2)/(2*0.05**2))
    vase=(np.abs(X-0.73)<prof)&(Y>0.45)&(Y<1.32)
    bands=0.5+0.5*np.sin(Y*55)
    lum+=vase*(0.40+0.45*bands)
    lum+=np.where(vase&(np.abs(np.abs(X-0.73)-prof)<0.012),0.8,0)
    col=np.where(X>0.5,1,0); col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_sementes(seed=11,cinza=1.0):
    lum=base(seed,0.06); col=np.zeros_like(lum,dtype=int)
    # ash ground
    ground=np.clip((Y-1.15)/0.5,0,1); lum+=ground*noise(24,10,seed+1)*0.5*cinza
    # seed ellipse center
    d=np.hypot((X-0.5)/0.13,(Y-1.05)/0.20); lum+=np.clip(1.2-d,0,1)*0.85
    lum+=line(0.5,0.88,0.5,0.55,0.010)*0.9  # sprout stem
    lum+=blob(0.40,0.50,0.075)*0.9+blob(0.60,0.46,0.075)*0.9  # leaves
    lum+=line(0.5,0.62,0.41,0.52,0.006)*0.7+line(0.5,0.58,0.59,0.48,0.006)*0.7
    # scattered seeds + roots
    r=np.random.default_rng(seed)
    for i in range(40):
        lum+=blob(r.random(),0.35+r.random()*1.25,0.010)*0.55
    for i in range(-3,4):
        lum+=line(0.5,1.22,0.5+i*0.11,1.55,0.005)*0.6
    col=np.where(Y>1.12,3,1); col=np.where(lum>0.9,2,col); col=np.where((Y<0.75)&(lum>0.4),0,col)
    return field(lum,col)
def sc_colonizacao(seed=13):
    lum,col=sc_rio(seed,floresta=0.25)
    lum=lum*0.55
    # plantation rows bottom, cracked earth
    rows=(0.5+0.5*np.sin((X*0.7+Y)*46))*(Y>1.05)
    lum+=rows*0.30
    crack=np.abs(np.sin(X*22+noise(8,8,seed)*6))<0.06
    lum+=crack*(Y>0.9)*0.35
    col=np.where(Y>1.05,3,col)
    return field(lum,col)
def sc_ferrovia(seed=14):
    lum=base(seed,0.05); col=np.full_like(lum,3,dtype=int)
    # perspective rails converging
    for s in (-1,1):
        lum+=line(0.5+s*0.02,0.35,0.5+s*0.42,1.65,0.006)*0.9
    for i in range(9):
        y=0.45+i*0.14; half=0.03+ (y-0.35)*0.30
        lum+=line(0.5-half,y,0.5+half,y,0.005)*0.65
    lum+=blob(0.5,0.35,0.03)*1.0
    col=np.where(lum>0.75,0,col)
    return field(lum,col)
def sc_cafe(seed=15):
    lum=base(seed,0.05); col=np.full_like(lum,3,dtype=int)
    # stacked sacks
    for r in range(4):
        for c in range(3-r//2):
            x0=0.18+c*0.26+(r%2)*0.10; y0=1.28-r*0.21
            sack=rect(x0,y0-0.18,x0+0.23,y0)
            edge=rect(x0,y0-0.18,x0+0.23,y0-0.155)+rect(x0,y0-0.025,x0+0.23,y0)
            lum+=sack*0.30+edge*0.55
    # coffee branch sparse top
    lum+=line(0.5,0.15,0.5,0.55,0.006)*0.6
    r=np.random.default_rng(seed)
    for i in range(26):
        lum+=blob(0.5+(r.random()-0.5)*0.55,0.2+r.random()*0.4,0.016)*0.7
    col=np.where(lum>0.8,2,col)
    return field(lum,col)
def sc_rede(seed=17,nodes=22,flor=0.0):
    lum=base(seed,0.06); col=np.zeros_like(lum,dtype=int)
    r=np.random.default_rng(seed); pts=[(0.5,0.88)]
    for i in range(nodes):
        a=r.random()*2*math.pi; rad=0.14+r.random()*0.34
        pts.append((0.5+rad*math.cos(a),0.88+rad*1.25*math.sin(a)))
    for i,p in enumerate(pts):
        for q in pts[i+1:]:
            if math.hypot(p[0]-q[0],p[1]-q[1])<0.34:
                lum+=line(p[0],p[1],q[0],q[1],0.0035)*0.38
    for i,p in enumerate(pts):
        lum+=blob(p[0],p[1],0.016 if i else 0.035)*1.1
        if flor: lum+=ring(p[0],p[1],0.045,0.006)*flor
    col=np.where(np.hypot(X-0.5,Y-0.88)<0.30,1,0); col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_oralidade(seed=19):
    lum=base(seed,0.06); col=np.zeros_like(lum,dtype=int)
    cx,cy=0.5,0.92
    for r in np.arange(0.08,0.62,0.075):
        lum+=ring(cx,cy,r,0.007)*(1.05-r)
    lum+=blob(cx,cy,0.045)*1.2
    # characters rising: seed dots along arcs top
    r=np.random.default_rng(seed)
    for i in range(50):
        a=-math.pi/2+(r.random()-0.5)*1.7; rad=0.15+r.random()*0.5
        lum+=blob(cx+rad*math.cos(a),cy+rad*math.sin(a),0.011)*0.8
    col=np.where(np.hypot(X-cx,Y-cy)<0.28,1,0); col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_cidade(seed=21):
    lum=base(seed,0.06); col=np.zeros_like(lum,dtype=int)
    # Cristo hill left + cross
    hill=np.clip(1-np.abs(X-0.20)/0.24,0,1); lum+=np.where((Y>1.02-hill*0.42)&(Y<1.05),0.35,0)
    lum+=line(0.20,0.42,0.20,0.62,0.008)*1.0+line(0.145,0.50,0.255,0.50,0.008)*1.0
    lum+=blob(0.20,0.60,0.035)*0.8
    # Matriz center: nave + two towers with domes
    lum+=rect(0.40,0.78,0.64,1.05)*0.45
    for tx in (0.425,0.615):
        lum+=rect(tx-0.035,0.55,tx+0.035,1.05)*0.55
        lum+=blob(tx,0.52,0.045)*0.9+line(tx,0.40,tx,0.50,0.006)*0.9
    lum+=line(0.40,0.78,0.52,0.66,0.007)*0.9+line(0.64,0.78,0.52,0.66,0.007)*0.9
    # low houses right (no skyscrapers)
    r=np.random.default_rng(seed)
    for i in range(7):
        x0=0.68+i*0.045; h=0.10+r.random()*0.10
        lum+=rect(x0,1.05-h,x0+0.04,1.05)*0.45
    for i in range(5):
        x0=0.04+i*0.05; h=0.07+r.random()*0.07
        lum+=rect(x0,1.05-h,x0+0.045,1.05)*0.4
    # bridge arc + river below
    arc=1.22-0.16*np.cos((X-0.5)*math.pi)
    lum+=np.exp(-((Y-arc)**2)/(2*0.008**2))*0.95
    for px in np.arange(0.1,0.95,0.12):
        lum+=line(px,1.22-0.16*math.cos((px-0.5)*math.pi),px,1.38,0.005)*0.6
    waves=0.5+0.5*np.sin(X*40+Y*18)
    lum+=np.where(Y>1.42,waves*0.45*np.clip((Y-1.42)*3,0,1),0)
    col=np.where((X>0.38)&(X<0.67)&(Y<1.06),1,0); col=np.where(Y>1.15,0,col); col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_meta(seed=23):
    lum=base(seed,0.05); col=np.full_like(lum,3,dtype=int)
    # machine frame / chip
    lum+=np.where((np.abs(np.abs(X-0.5)-0.30)<0.010)&(Y>0.48)&(Y<1.28),0.9,0)
    lum+=np.where((np.abs(np.abs(Y-0.88)-0.40)<0.010)&(X>0.20)&(X<0.80),0.9,0)
    for i in range(6):
        p=0.28+i*0.088
        lum+=line(p,0.48,p,0.32,0.006)*0.7+line(p,1.28,p,1.44,0.006)*0.7
        q=0.56+i*0.128
        lum+=line(0.20,q,0.06,q,0.006)*0.7+line(0.80,q,0.94,q,0.006)*0.7
    lum+=blob(0.5,0.88,0.05)*1.2+ring(0.5,0.88,0.16,0.007)*0.7
    col=np.where(np.hypot(X-0.5,Y-0.88)<0.20,1,col); col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_corpo(seed=25,climax=0.0):
    lum=base(seed,0.06); col=np.zeros_like(lum,dtype=int)
    head=np.hypot(X-0.5,Y-0.48)<0.115
    torso=(Y>0.60)&(Y<1.45)&(np.abs(X-0.5)<0.30-0.13*np.clip((Y-0.60)/0.85,0,1)+0.10*np.exp(-((Y-0.72)**2)/(2*0.09**2)))
    body=head|torso
    roots=0.5+0.5*np.sin(X*34+np.sin(Y*7)*2.2)
    lum+=body*(0.30+0.45*roots)
    lum+=np.where(body&(np.abs(np.abs(X-0.5)-(0.30-0.13*np.clip((Y-0.60)/0.85,0,1)))<0.012)&(Y>0.6),0.7,0)
    lum+=blob(0.5,0.88,0.045)*1.3  # heart node
    # river through body + roots below + branches above
    cx=0.5+0.07*np.sin(Y*6)
    lum+=np.exp(-((X-cx)**2)/(2*0.018**2))*body*0.9
    for i in range(-3,4):
        lum+=line(0.5,1.42,0.5+i*0.12,1.68,0.005)*0.65
        lum+=line(0.5,0.40,0.5+i*0.13,0.10,0.004)*(0.4+climax*0.5)
    if climax:
        r=np.random.default_rng(seed)
        for i in range(60):
            a=r.random()*2*math.pi; rad=0.25+r.random()*0.3
            lum+=blob(0.5+rad*math.cos(a),0.88+rad*1.2*math.sin(a),0.011)*0.8
    col=np.where(body,1,0); col=np.where(np.abs(X-cx)<0.03,0,col); col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_logo(seed=27):
    p='<patrimonio-local>/digitap-logo-ascii-v3.png'
    im=Image.open(p).convert('RGB'); w,h=im.size; im=im.crop((int(w*0.06),int(h*0.18),int(w*0.94),int(h*0.82))).resize((COLS,int(COLS*0.72)))
    a=np.asarray(im).astype(np.float32)/255
    lum=np.zeros((ROWS,COLS),dtype=np.float32); col=np.zeros((ROWS,COLS),dtype=int)
    top=26
    lum[top:top+a.shape[0]]=np.clip(a.max(axis=2)*2.1,0,1)
    col[top:top+a.shape[0]]=np.where(a[:,:,0]>a[:,:,2],1,0)
    col=np.where(lum>0.88,2,col)
    lum+=base(seed,0.04)
    return field(lum,col)
def sc_numero(seed=29):
    lum,col=sc_cafe(seed); return field(lum*0.6,col)
def sc_atencao(seed=31,fica=0):
    lum=base(seed,0.05); col=np.zeros_like(lum,dtype=int)
    r=np.random.default_rng(seed)
    if not fica:
        for i in range(130):
            lum+=blob(r.random(),0.25+r.random()*1.3,0.010)*(0.3+r.random()*0.6)
        col=np.where(lum>0.7,3,0)
    else:
        l2,c2=sc_sementes(seed+2); lum=l2; col=c2
        lum+=ring(0.5,0.85,0.34,0.007)*0.6
    return field(lum,col)

def sc_poaia(seed=71):
    lum=base(seed,0.06); col=np.zeros_like(lum,dtype=int)
    lum+=line(0.5,1.05,0.5,0.55,0.009)*0.9
    r=np.random.default_rng(seed)
    for i in range(9):
        a=-0.4-i*0.28; ex=0.5+0.30*math.cos(a+1.2); ey=0.62+0.28*math.sin(a+1.2)
        lum+=line(0.5,0.72,ex,ey,0.005)*0.65; lum+=blob(ex,ey,0.045)*0.85
    # root tuber below ground
    d=np.hypot((X-0.5)/0.09,(Y-1.22)/0.17); lum+=np.clip(1.2-d,0,1)*0.9
    for i in range(-3,4): lum+=line(0.5,1.35,0.5+i*0.09,1.58,0.004)*0.55
    lum+=np.where(np.abs(Y-1.06)<0.008,0.7,0)
    col=np.where(Y<1.06,1,0); col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_rotas(seed=73):
    lum=base(seed,0.05); col=np.full_like(lum,3,dtype=int)
    pts=[(0.06,0.30),(0.94,0.38),(0.10,1.45),(0.92,1.50),(0.5,0.16)]
    for p in pts:
        lum+=line(0.5,0.92,p[0],p[1],0.005)*0.85; lum+=blob(p[0],p[1],0.028)*1.0
        for k in (0.3,0.55,0.8):
            lum+=blob(0.5+(p[0]-0.5)*k,0.92+(p[1]-0.92)*k,0.013)*0.9
    lum+=blob(0.5,0.92,0.04)*1.2+ring(0.5,0.92,0.14,0.007)*0.6
    col=np.where(np.hypot(X-0.5,Y-0.92)<0.18,1,col); col=np.where(lum>0.92,2,col)
    return field(lum,col)
SCENES=[
 # start,end,func,caption,sub,avatar_color,avatar_shape
 (0.0,5.0,sc_no,"> eu_sou_txai","transmissao_001 // investigacao",1,"no"),
 (5.0,8.8,lambda:sc_rio(5,0.8),"> voltar_a_um_tempo_sem_itaperuna","territorio: conhecimento vivo",0,"rio"),
 (8.8,13.9,sc_rio,"> puris_coroados_coropos","povos que conheciam os ciclos",1,"rio"),
 (13.9,16.3,sc_cestaria,"> cestaria_e_fibra: tecnologia","tecnologia_antes_da_tecnologia",1,"fibra"),
 (16.3,18.2,sc_pedra_ceramica,"> pedra_e_ceramica: tecnologia","conhecimento acumulado",1,"pedra"),
 (18.2,20.3,sc_sementes,"> semente_e_cinza: tecnologia_viva","transmitido entre geracoes",1,"semente"),
 (20.3,24.6,sc_colonizacao,"> colonizacao: terras_e_vidas","transformacao sem glorificacao",3,"no"),
 (24.6,26.4,sc_poaia,"> poaia_e_muxina: rotas","quem_se_beneficia? // referencia conceitual nossa",1,"semente"),
 (26.4,27.5,sc_ferrovia,"> ferrovia: mercados","caminhos da transformacao",0,"linha"),
 (27.5,32.4,sc_cafe,"> 1920: 277_mil_sacas_de_cafe","maior produtor do brasil",3,"linha"),
 (32.4,37.4,lambda:sc_rede(17,20),"> quem_se_beneficia?","toda rede faz circular alguma coisa",0,"no"),
 (37.4,42.7,sc_oralidade,"> puris_vivos: lingua_e_conhecimento","referencia: kwaytikindo // arte conceitual nossa",1,"onda"),
 (42.7,48.9,sc_cidade,"> cidade_que_forma_e_cria","cristo // matriz // ponte // rio muriae",0,"rio"),
 (48.9,55.1,lambda:sc_rede(33,26),"> conectar_o_que_ja_existe","conhecimentos_necessidades_capacidades",0,"no"),
 (55.1,60.2,lambda:sc_rede(35,24,flor=0.8),"> sonhos_em_realizacoes_coletivas","ia para cooperar",1,"semente"),
 (60.2,65.9,sc_logo,"> digitap: cooperar","nao substituir a inteligencia do territorio",1,"no"),
 (65.9,70.4,lambda:sc_corpo(37),"> proximos_100_anos?","o que itaperuna pode construir?",1,"semente"),
 (70.4,75.2,sc_meta,"> hoje: tecnologia_da_meta","transparencia: de onde eu falo",3,"no"),
 (75.2,79.5,lambda:sc_cestaria(39),"> memoria_tecida: tecnologia","conhecimentos dos povos originarios",1,"fibra"),
 (79.5,83.6,lambda:sc_sementes(41),"> a_inteligencia_sempre_existiu_aqui","sementes_aguas_trabalho_memoria",1,"semente"),
 (83.6,88.7,sc_numero,"> produzir_riqueza_!=_autonomia","quem decide o destino?",3,"linha"),
 (88.7,92.2,lambda:sc_rede(43,18),"> de_quem_e_o_conhecimento?","quem_se_beneficia_do_que_produzo?",0,"no"),
 (92.2,97.5,lambda:sc_rede(45,28),"> conectar_conhecimentos_e_pessoas","tecnologias_pessoas_oportunidades",0,"no"),
 (97.5,104.7,lambda:sc_corpo(47),"> produzir_governar_compartilhar","um territorio pode produzir tecnologia",1,"semente"),
 (104.7,109.1,lambda:sc_sementes(49),"> quando_eu_nasci?","imaginar o que realizar juntos",1,"semente"),
 (109.1,113.4,lambda:sc_rio(51,0.9),"> estamos_aprendendo","dependencia nao e destino",0,"rio"),
 (113.4,119.4,lambda:sc_rede(53,30,flor=0.6),"> cada_memoria_preservada","cada realizacao amplia possibilidades",1,"fibra"),
 (119.4,126.4,lambda:sc_corpo(55,climax=0.6),"> participar_das_decisoes","criacao_e_destino_da_riqueza",1,"semente"),
 (126.4,133.9,lambda:sc_corpo(57,climax=1.0),"> emancipacao: juntos","minha historia comeca nas relacoes",1,"no"),
 (133.9,143.1,sc_numero,"> quanto_da_riqueza_ficou_aqui?","pergunta honesta da investigacao",3,"linha"),
 (143.1,145.0,lambda:sc_atencao(59,0),"> atencao_passa","",3,"no"),
 (145.0,152.2,lambda:sc_atencao(61,1),"> realizacao_fica","investigacao_obra_tecnologia_relacao",1,"semente"),
 (152.2,157.6,lambda:sc_cestaria(63),"> construir_capacidade_coletiva","patrimonio que permanece",1,"fibra"),
 (157.6,163.5,lambda:sc_rede(65,26,flor=0.5),"> comenta: capacidade_ou_necessidade","o que merece ser registrado?",0,"no"),
 (163.5,165.4,lambda:sc_rio(67,1.0),"> acompanhe_as_fontes","investigacao em aberto",0,"rio"),
 (165.4,170.75,sc_logo,"> estamos_nascendo_juntos","digitap // o futuro tem raizes",1,"no"),
]
# glyph atlas
CHARS=" .·:;+xX#%@"
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',13)
atlas=np.zeros((len(CHARS),CELL,CELL),dtype=np.float32)
for i,ch in enumerate(CHARS):
    im=Image.new('L',(CELL,CELL),0); d=ImageDraw.Draw(im)
    d.text((CELL/2,CELL/2),ch,font=font,fill=255,anchor='mm')
    atlas[i]=np.asarray(im).astype(np.float32)/255
cache={}
def scene_field(idx):
    if idx not in cache:
        lum,col=SCENES[idx][2]()
        order=noise(10,16,100+idx)*0.55+np.clip(np.hypot(X-0.5,Y-0.88)/1.1,0,1)*0.45
        cache[idx]=(lum,col,order)
    return cache[idx]
fcap=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',40)
fsub=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',27)
fhead=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',26)
ffinal=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',54)
phase=noise(30,50,999)*6.28
MORPHS={"> semente_e_cinza: tecnologia_viva":(sc_oralidade,-1.3,1.3),
 "> poaia_e_muxina: rotas":(sc_rotas,0.45,1.35),
 "> estamos_aprendendo":(lambda:sc_rede(83,26),-1.6,1.6),
 "> construir_capacidade_coletiva":(lambda:sc_rede(85,28),-1.8,1.8),
 "> acompanhe_as_fontes":(sc_logo,-0.9,0.9),
 "> memoria_tecida: tecnologia":(lambda:sc_rede(87,22),-1.1,1.1)}
_morphcache={}
def morph_field(cap):
    if cap not in _morphcache: _morphcache[cap]=MORPHS[cap][0]()
    return _morphcache[cap]
def render_frame(t):
    idx=max(i for i,s in enumerate(SCENES) if t>=s[0])
    s=SCENES[idx]; lum,col,order=scene_field(idx)
    dur=s[1]-s[0]; lt=t-s[0]
    p=min(1.0,lt/max(1.15,dur*0.42))
    reveal=np.clip((p*1.15-order)/0.15,0,1)
    fadeout=1.0
    if dur-lt<0.35 and idx<len(SCENES)-1: fadeout=0.55+0.45*(dur-lt)/0.35
    tw=0.92+0.08*np.sin(t*2.2+phase)
    scan=1+0.10*np.exp(-(((Y-((t*0.22)%2.1-0.15))**2)/0.004))
    if s[3] in MORPHS:
        fn,mstart,mdur=MORPHS[s[3]]; ms=dur+mstart if mstart<0 else mstart
        if lt>ms:
            k=min(1.0,(lt-ms)/mdur); k=k*k*(3-2*k)
            lum2,col2=morph_field(s[3]); lum=lum*(1-k)+lum2*k
            if k>0.5: col=col2
    L=np.clip(lum*reveal*tw*scan*fadeout,0,1)
    ci=np.clip((L*(len(CHARS)-1)).astype(int),0,len(CHARS)-1)
    glyph=atlas[ci]  # rows,cols,cell,cell
    bright=(0.25+0.75*L)[:,:,None]
    rgb=(PAL[col]*bright).astype(np.float32)
    img=BG[None,None,None,None,:]+glyph[:,:,:, :,None]*rgb[:,:,None,None,:]
    img=img.transpose(0,2,1,3,4).reshape(H,W,3)
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8))
    d=ImageDraw.Draw(im,'RGBA')
    # header
    d.text((54,64),"TRANSMISSAO_001",font=fhead,fill=(0,229,255,255))
    d.text((W-54,64),"DIGITAP",font=fhead,fill=(255,45,170,255),anchor='ra')
    d.line([(54,104),(W-54,104)],fill=(0,229,255,90),width=2)
    # avatar node top-center, shape/color per scene
    cx,cy=540,185; acol=tuple(int(v) for v in PAL[s[5]]); shape=s[6]
    for i in range(9):
        a=t*0.7+i/9*2*math.pi; r=34+12*math.sin(t*1.7+i)
        px,py=cx+r*math.cos(a),cy+r*0.72*math.sin(a)
        d.line([(cx,cy),(px,py)],fill=acol+(110,),width=2)
        d.ellipse([px-4,py-4,px+4,py+4],fill=acol+(255,))
    pr=13+3*math.sin(t*3)
    if shape=='semente': d.ellipse([cx-pr*0.7,cy-pr*1.25,cx+pr*0.7,cy+pr*1.25],fill=(255,255,255,255),outline=acol,width=3)
    elif shape=='onda':
        for rr in (10,20,30): d.arc([cx-rr,cy-rr*0.7,cx+rr,cy+rr*0.7],200,340,fill=acol,width=3)
        d.ellipse([cx-6,cy-6,cx+6,cy+6],fill=(255,255,255,255))
    elif shape=='fibra':
        for k in range(-2,3): d.line([(cx+k*9,cy-20),(cx-k*9,cy+20)],fill=acol,width=3)
        d.ellipse([cx-6,cy-6,cx+6,cy+6],fill=(255,255,255,255))
    elif shape=='pedra': d.polygon([(cx,cy-18),(cx+16,cy-4),(cx+10,cy+16),(cx-12,cy+14),(cx-17,cy-6)],fill=(255,255,255,255),outline=acol)
    elif shape=='rio': d.arc([cx-26,cy-14,cx+26,cy+18],15,165,fill=acol,width=5); d.ellipse([cx-6,cy-8,cx+6,cy+4],fill=(255,255,255,255))
    elif shape=='linha': d.line([(cx-26,cy+14),(cx,cy-16),(cx+26,cy+14)],fill=acol,width=4); d.ellipse([cx-6,cy-22,cx+6,cy-10],fill=(255,255,255,255))
    else: d.ellipse([cx-pr,cy-pr,cx+pr,cy+pr],fill=(255,255,255,255),outline=acol,width=3)
    # caption typing, center
    cap=s[3]; nch=int(min(len(cap),max(0,(lt-0.25))*22))
    txt=cap[:nch]+('_' if int(t*2)%2==0 else ' ')
    # fit font size
    fs=40
    while fs>24 and d.textlength(cap+'_',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',fs))>W-130: fs-=2
    fc=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',fs)
    twd=d.textlength(cap+'_',font=fc); ycap=1145
    d.rounded_rectangle([(W-twd)/2-26,ycap-16,(W+twd)/2+26,ycap+fs+22],radius=18,fill=(2,5,16,215),outline=(0,229,255,160),width=2)
    d.text(((W-twd)/2,ycap),txt,font=fc,fill=(240,248,255,255))
    if s[4]:
        sw=d.textlength(s[4],font=fsub)
        d.rounded_rectangle([(W-sw)/2-18,ycap+fs+34,(W+sw)/2+18,ycap+fs+82],radius=12,fill=(2,5,16,190))
        d.text(((W-sw)/2,ycap+fs+42),s[4],font=fsub,fill=(0,229,255,255))
    if idx==len(SCENES)-1 and lt>2.2:
        d.text((W/2,1420),"O FUTURO TEM RAIZES",font=ffinal,fill=(255,255,255,255),anchor='ma')
        d.text((W/2,1500),"do territorio para o mundo",font=fsub,fill=(255,45,170,255),anchor='ma')
    d.text((W/2,1845),"// a_ia_narra_o_humano_protagoniza",font=fsub,fill=(120,170,220,200),anchor='ma')
    return im
if __name__=='__main__':
    if sys.argv[1]=='stills':
        os.makedirs('/tmp/t001/stills',exist_ok=True)
        times=[2.5,11,15,17.2,19.2,23,26.7,30,35,40,45.5,52,57.5,63,68,73,77,81.5,86,90.5,95,101,107,111,116,123,130,138,144,148.5,155,160,164.5,168.5]
        thumbs=[]
        for t in times:
            im=render_frame(t); im.save(f'/tmp/t001/stills/{t:06.1f}.png')
            thumbs.append(im.resize((270,480)))
        sheet=Image.new('RGB',(270*6,480*6),(0,0,0))
        for i,th in enumerate(thumbs): sheet.paste(th,((i%6)*270,(i//6)*480))
        sheet.save('/tmp/t001/contact.png'); print('ok',len(thumbs))
