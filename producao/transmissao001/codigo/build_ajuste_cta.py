import subprocess,sys,os,math,json,wave
sys.path.insert(0,'/tmp/t001r')
import render_r as R
import numpy as np
X,Y=R.X,R.Y
line,blob,ring,rect,base,field,noise=R.line,R.blob,R.ring,R.rect,R.base,R.field,R.noise

def sc_chip(seed=101):
    lum,col=R.sc_meta(seed)
    # circuit traces to edges + language bars
    r=np.random.default_rng(seed)
    for i in range(14):
        y=0.2+i*0.11; lum+=line(0.02,y,0.2+r.random()*0.15,y,0.004)*0.6
        lum+=line(0.65+r.random()*0.15,y,0.98,y,0.004)*0.6
    for i in range(5):
        lum+=rect(0.34,0.70+i*0.09,0.34+0.12+0.05*((i*37)%4),0.74+i*0.09)*0.8
    return field(lum,col)
def sc_terminal(seed=103):
    lum=base(seed,0.04); col=np.zeros_like(lum,dtype=int)
    lum+=np.where((np.abs(X-0.5)>0.42)&(Y>0.45)&(Y<1.35),0,0)
    for i,w in enumerate([0.62,0.45,0.70,0.38,0.55]):
        lum+=rect(0.16,0.60+i*0.14,0.16+w,0.65+i*0.14)*0.75
    lum+=blob(0.82,1.28,0.03)*1.1
    col=np.where(Y>1.1,1,0); col=np.where(lum>0.9,2,col)
    return field(lum,col)
def sc_seed_macro(seed=105,smoke=1.0,germ=0.0):
    lum=base(seed,0.05); col=np.full_like(lum,6,dtype=int)
    # ash bed
    lum+=np.clip((Y-1.25)/0.4,0,1)*noise(30,12,seed+1)*0.55
    # big seed with texture + highlight
    d=np.hypot((X-0.5)/0.20,(Y-1.02)/0.30)
    tex=0.5+0.5*np.sin(X*90+Y*60+noise(10,10,seed)*8)
    lum+=np.clip(1.25-d,0,1)*(0.65+0.55*tex)
    lum+=blob(0.42,0.85,0.07)*0.8
    lum+=line(0.5,0.74,0.5,1.28,0.006)*0.7
    # smoke wisps
    for k in range(5):
        cx=0.34+k*0.08+0.05*np.sin(Y*7+k*1.7)
        lum+=np.exp(-((X-cx)**2)/(2*0.018**2))*np.clip((1.0-Y),0,1)*0.55*smoke
    if germ:
        lum+=line(0.5,0.78,0.5,0.42,0.010)*0.95
        lum+=blob(0.39,0.38,0.09)*0.95+blob(0.61,0.34,0.09)*0.95
        for i in range(-3,4): lum+=line(0.5,1.30,0.5+i*0.12,1.62,0.005)*0.7
        col=np.where(Y<0.55,5,col)
    col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_book(seed=107):
    lum=base(seed,0.05); col=np.zeros_like(lum,dtype=int)
    # open book two pages perspective
    for s in (-1,1):
        page=(np.abs(X-0.5-s*0.21)<0.20)&(Y>0.62+0.10*np.abs(X-0.5))&(Y<1.30)
        lines=0.5+0.5*np.sin(Y*95)
        lum+=page*(0.30+0.45*lines)
    lum+=line(0.5,0.62,0.5,1.32,0.006)*0.9
    # sound waves above
    for r in np.arange(0.10,0.45,0.08): lum+=ring(0.5,0.42,r,0.006)*(1-r)*0.9
    lum+=blob(0.5,0.42,0.035)*1.2
    col=np.where(Y<0.6,1,0); col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_station(seed=109):
    lum,col=R.sc_ferrovia(seed)
    # station building + roof + platform
    lum+=rect(0.08,0.62,0.42,1.02)*0.5
    lum+=line(0.05,0.62,0.25,0.48,0.008)*0.95+line(0.45,0.62,0.25,0.48,0.008)*0.95
    for wx in (0.15,0.25,0.35): lum+=rect(wx-0.025,0.74,wx+0.025,0.92)*0.85
    lum+=rect(0.62,0.78,0.92,1.02)*0.4
    col=np.where((X<0.45)&(Y<1.05),6,col); col=np.where(lum>0.9,2,col)
    return field(lum,col)
def sc_lab(seed=111):
    lum=base(seed,0.05); col=np.full_like(lum,3,dtype=int)
    # bench, monitors, flask, gears
    lum+=rect(0.08,1.18,0.92,1.24)*0.8
    for mx in (0.22,0.52):
        lum+=np.where((np.abs(np.abs(X-mx)-0.13)<0.008)&(Y>0.62)&(Y<0.98),0.9,0)
        lum+=np.where((np.abs(np.abs(Y-0.80)-0.18)<0.008)&(np.abs(X-mx)<0.13),0.9,0)
        lum+=line(mx-0.09,0.90,mx+0.09,0.70,0.005)*0.7
        lum+=line(mx,0.98,mx,1.18,0.007)*0.8
    lum+=blob(0.82,0.95,0.07)*0.9+line(0.82,0.88,0.82,0.66,0.012)*0.8
    lum+=ring(0.82,0.52,0.09,0.008)*0.8
    col=np.where(lum>0.9,2,col); col=np.where((X>0.72)&(Y<1.1),5,col)
    return field(lum,col)
def sc_sensors(seed=113):
    lum,col=R.sc_rio(seed,0.7)
    # sensor buoy in river + signal arcs + person silhouette bank
    lum+=blob(0.5,1.05,0.045)*1.2+ring(0.5,1.05,0.10,0.007)*0.9+ring(0.5,1.05,0.18,0.006)*0.7
    lum+=line(0.5,1.0,0.5,0.82,0.006)*0.9
    lum+=blob(0.16,0.78,0.05)*1.0; lum+=line(0.16,0.83,0.16,1.18,0.014)*0.9
    lum+=line(0.16,0.95,0.30,1.05,0.009)*0.8
    lum+=blob(0.84,0.78,0.05)*1.0; lum+=line(0.84,0.83,0.84,1.18,0.014)*0.9
    lum+=line(0.84,0.95,0.70,1.05,0.009)*0.8
    col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_earth(seed=115):
    lum=base(seed,0.10); col=np.zeros_like(lum,dtype=int)
    d=np.hypot(X-0.5,Y-0.92)
    disc=d<0.42
    cont=np.clip(noise(9,9,seed+3)-0.42,0,1)*1.8
    lum+=disc*(0.25+0.65*cont)
    lum+=np.where(np.abs(d-0.42)<0.012,0.95,0)
    # connection arcs between points
    pts=[(0.32,0.75),(0.62,0.62),(0.70,1.05),(0.42,1.18),(0.55,0.88)]
    for i,p in enumerate(pts):
        lum+=blob(p[0],p[1],0.02)*1.2
        q=pts[(i+1)%len(pts)]; lum+=line(p[0],p[1],q[0],q[1],0.004)*0.6
    col=np.where(disc&(cont>0.35),5,0); col=np.where(lum>0.92,2,col)
    return field(lum,col)
def sc_forest(seed=117):
    lum,col=R.sc_rio(seed,1.2)
    # canopy layers + trunks
    r=np.random.default_rng(seed)
    for i in range(16):
        x=r.random(); y=0.3+r.random()*1.1
        lum+=blob(x,y,0.06+r.random()*0.05)*0.55
        lum+=line(x,y,x,1.7,0.005)*0.4
    col=np.where(lum>0.45,5,col); col=np.where(np.abs(X-(0.5+0.20*np.sin(Y*3.4+0.6)))<0.07,0,col)
    col=np.where(lum>0.95,2,col)
    return field(lum,col)

# times from segments (start,end) in times.json
T=[(0,11.07),(11.32,18.54),(18.79,40.67),(40.92,51.14),(51.39,59.19),(59.44,65.72),(65.97,80.23),(80.48,91.64),(91.89,100.93),(101.18,118.5),(118.75,138.29),(138.54,155.62),(155.87,167.66),(167.91,178.39)]
def S(a,b,fn,cap,sub,ac=0,sh="no"): return (a,b,fn,cap,sub,ac,sh)
R.SCENES=[
 S(0,4.0,sc_chip,"> maquinas_que_conversam","language_processing ...... OK",0),
 S(4.0,8.0,lambda:R.sc_cidade(21),"> e_os_rios_da_cidade?","ecological_coexistence ... PENDING",0,"rio"),
 S(8.0,11.32,sc_terminal,"> futuro_com_dever_de_casa","humor ficcional // soberba tecnologica",1),
 S(11.32,15.0,R.sc_no,"> eu_sou_o_chai","ia em construcao",1),
 S(15.0,18.79,lambda:R.sc_cidade(23),"> itaperuna_interior_do_rio","cristo // matriz // ponte // muriae",0,"rio"),
 S(18.79,24.0,sc_forest,"> antes_da_cidade","povos originarios // puris",5,"rio"),
 S(24.0,29.5,lambda:sc_seed_macro(105,1.0,0.0),"> olha_essa_semente","cinzas e fumaca // protocolo uxo txori",6,"semente"),
 S(29.5,35.0,lambda:sc_seed_macro(106,0.5,1.0),"> plantar_de_novo_e_continuar","memoria viva // nao so alimento",5,"semente"),
 S(35.0,40.92,lambda:R.sc_cestaria(8),"> isso_tambem_e_tecnologia","fibra // trama // cooperacao",1,"fibra"),
 S(40.92,46.0,sc_book,"> lingua_puri_viva_hoje","kwaytikindo // projeto txemim puri",1,"onda"),
 S(46.0,51.39,lambda:R.sc_oralidade(19),"> memoria_que_tentaram_apagar","computador fala // povo fortalece a lingua",1,"onda"),
 S(51.39,55.5,lambda:R.sc_poaia(71),"> poaia: conhecimento_da_floresta","carapichea ipecacuanha",5,"semente"),
 S(55.5,59.44,lambda:R.sc_rotas(73),"> essa_planta_chegava_a_europa","quem controla? quem se beneficia?",3,"linha"),
 S(59.44,65.97,sc_station,"> colonizacao_escravizacao_ferrovias","transformacao sem glorificacao",3,"linha"),
 S(65.97,71.5,lambda:(lambda lc:(R.field(np.clip(lc[0]*1.5,0,1),lc[1])))(R.sc_cafe(15)),"> 1920_itaperuna_cafe","limites municipais da epoca",6,"linha"),
 S(71.5,76.0,R.sc_numero,"> 277.355_sacas","arquivo historico // 1920",6,"linha"),
 S(76.0,80.48,lambda:R.sc_cafe(16),"> produzir_riqueza_e_prosperar?","quem se beneficia?",3,"linha"),
 S(80.48,86.0,sc_lab,"> ciencia_e_gente_que_produz","capacidades que ja existem aqui",0),
 S(86.0,91.89,lambda:R.sc_cidade(25),"> conviver_com_o_muriae","na sua cidade tambem, ne?",0,"rio"),
 S(91.89,96.5,lambda:R.sc_rio(5,1.0),"> tecnologia_e_capacidade_ecologica","o sistema inteiro importa",5,"rio"),
 S(96.5,101.18,lambda:R.sc_corpo(37),"> ampliar_sem_destruir","o que nos permite existir?",1,"semente"),
 S(101.18,107.0,lambda:R.sc_meta(23),"> olha_a_minha_situacao","maquinas // energia // trabalho humano",3),
 S(107.0,112.5,sc_chip,"> tambem_tenho_dever_de_casa","hoje: tecnologia da meta",1),
 S(112.5,118.75,sc_terminal,"> future.locate(itaperuna)","o futuro precisa aprender nosso endereco",1),
 S(118.75,124.0,lambda:R.sc_rede(35,24,flor=0.8),"> nasce_o_digitap","raizes ancestrais // ambicao global",1,"semente"),
 S(124.0,131.0,sc_sensors,"> quem_conhece_o_rio_+_sensores","exemplo hipotetico de cooperacao",0,"rio"),
 S(131.0,138.54,lambda:R.sc_cestaria(63),"> sonhar_planejar_realizar_celebrar","conhecimento alimenta a proxima descoberta",1,"fibra"),
 S(138.54,145.0,lambda:R.sc_rede(45,28),"> conectar_conhecimentos_capacidades","tecnologia brasileira",0),
 S(145.0,150.5,lambda:R.sc_sementes(49),"> prosperar_sem_destruir","compartilhar sem tomar posse",5,"semente"),
 S(150.5,155.87,lambda:R.sc_rede(65,26,flor=0.5),"> repositorio_aberto_a_consulta","nao precisa ser programador",0),
 S(155.87,161.0,lambda:R.sc_cidade(27),"> futuro_nao_importado_pronto","pode nascer aqui",0,"rio"),
 S(161.0,167.91,sc_earth,"> que_tecnologia_existe_ai?","no seu territorio // conta pra gente",5),
 S(167.91,173.0,lambda:R.sc_rede(53,30,flor=0.6),"> segue_compartilha_participa","vem acompanhar nosso nascimento",1,"fibra"),
 S(173.0,176.0,R.sc_no,"> transmissao_002","por que me chamam de chai?",1),
 S(176.0,178.39,R.sc_logo,"> estamos_nascendo","digitap // o futuro tem raizes",1),
]
R.MORPHS={"> isso_tambem_e_tecnologia":(lambda:R.sc_rede(87,24),-1.6,1.6),
 "> sonhar_planejar_realizar_celebrar":(lambda:R.sc_rede(85,28),-1.8,1.8),
 "> prosperar_sem_destruir":(R.sc_oralidade,-1.2,1.2)}
R.cache.clear(); R._morphcache.clear()

# --- ajuste CTA 22:17: remapear tempos antigos -> novos segmentos ---
import json as _json
_new=_json.load(open('/tmp/t001a/times.json'))
_old=[(0,11.07),(11.32,18.54),(18.79,40.67),(40.92,51.14),(51.39,59.19),(59.44,65.72),(65.97,80.23),(80.48,91.64),(91.89,100.93),(101.18,118.5),(118.75,138.29),(138.54,155.62),(155.87,167.66),(167.91,178.39)]
_pts=[]
for (oa,ob),(na,nb,_) in zip(_old,_new): _pts += [(oa,na),(ob,nb)]
def _map(t):
    if t<=_pts[0][0]: return _pts[0][1]
    for (x0,y0),(x1,y1) in zip(_pts,_pts[1:]):
        if x0<=t<=x1: return y0 if x1==x0 else y0+(y1-y0)*(t-x0)/(x1-x0)
    return _pts[-1][1]
_caps={4:("> itaperuna_interior_do_rio","107.322 hab. 2026 // r$ 4,1 bi 2023"),
17:("> ciencia_e_gente_que_produz","20 instituicoes de ct&i registradas"),
24:("> nasce_o_digitap","conhecimentos capacidades necessidades"),
27:("> bastidores_desta_obra","gente + inteligencias // fontes e correcoes"),
28:("> financiamento_com_transparencia","antes de pedir qualquer apoio"),
29:("> codigo_aberto_agpl-3.0","repositorio aberto a consulta"),
30:("> o_que_voce_sabe_fazer?","participar // construir"),
31:("> propor_ou_apoiar","conhecimento experiencia arte contribuem"),
32:("> experimento_genese_primeiras_100","60 pessoas 20 organizacoes 20 empresas"),
33:("> digitap.com.br","manifeste seu interesse // genese 100"),
34:("> o_futuro_tem_raizes","talvez uma delas seja voce")}
R.SCENES=[(_map(a),_map(b),fn,_caps.get(i,(cap,sub))[0],_caps.get(i,(cap,sub))[1],ac,sh) for i,(a,b,fn,cap,sub,ac,sh) in enumerate(R.SCENES)]
R.MORPHS={k:v for k,v in R.MORPHS.items() if k in [s[3] for s in R.SCENES]}
R.cache.clear(); R._morphcache.clear()

BASE='<patrimonio-local>'
SR=44100
narr=np.load('/tmp/t001a/narr.npy'); n=len(narr); t=np.arange(n)/SR; rng=np.random.default_rng(3)
nz=rng.standard_normal(n).astype(np.float32); f=np.fft.rfft(nz); fr=np.fft.rfftfreq(n,1/SR)
f*=np.exp(-fr/420); amb=np.fft.irfft(f,n).astype(np.float32); amb/=np.abs(amb).max()
env=np.full(n,0.35,dtype=np.float32)
for a,b,v in [(0,18.8,0.35),(18.8,51.4,1.0),(51.4,80.5,0.3),(80.5,101.2,0.8),(101.2,118.8,0.2),(118.8,178.4,0.7)]:
    env[int(a*SR):int(b*SR)]=v
cs=np.concatenate([[0],np.cumsum(env)]); idx=np.arange(n); lo=np.maximum(0,idx-SR//2); hi=np.minimum(n,idx+SR//2)
env=((cs[hi]-cs[lo])/(hi-lo)).astype(np.float32)
clicks=np.zeros(n,dtype=np.float32)
for s in R.SCENES:
    for j in range(10):
        pos=int((s[0]+0.2+j*0.045)*SR)
        if pos+900<n: clicks[pos:pos+900]+=rng.standard_normal(900).astype(np.float32)*np.exp(-np.arange(900)/140)*0.035
mix=narr+amb*env*0.035+(np.sin(2*np.pi*55*t)*0.005).astype(np.float32)+clicks
mix=mix/np.abs(mix).max()*0.89
st=np.stack([mix,mix],axis=1)
w=wave.open('/tmp/t001a/audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
# save narration mp3
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/t001a/audio.wav','-codec:a','libmp3lame','-b:a','160k',f'{BASE}/locucao-transmissao001-ajuste-cta.mp3'],check=True)

FPS=12; DUR=178.76; N=int(FPS*DUR)
out=f'{BASE}/transmissao001-ajuste-cta-revisao.mp4'
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',
 '-i','/tmp/t001a/audio.wav','-c:v','libx264','-preset','ultrafast','-crf','23','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(N):
    # slow camera push: render then crop-zoom slightly within scene
    im=R.render_frame(i/FPS)
    p.stdin.write(np.asarray(im).tobytes())
    if i%240==0: print(i,'/',N,flush=True)
p.stdin.close(); p.wait(); print('done',p.returncode,out)
R.render_frame(176).save(f'{BASE}/transmissao001-capa-ajuste-cta.png')
for tt in [2,6,16,21,27,32,43,53,62,68,73,83,94,104,115,121,127,134,142,158,164,177]:
    R.render_frame(tt).resize((270,480)).save(f'/tmp/t001a/frame_{tt}.png')
print('cover+frames ok')
