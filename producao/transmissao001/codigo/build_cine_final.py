import subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
import numpy as np

R.SCENES=[
 (0,3.2,R.sc_no,"> maquinas_que_conversam","o futuro chegou?",0,"no"),
 (3.2,8.2,R.sc_cidade,"> e_os_rios_da_cidade?","conviver com as aguas",0,"rio"),
 (8.2,12.1,R.sc_meta,"> futuro_com_dever_de_casa","esqueceu de combinar com o rio",3,"no"),
 (12.1,16.5,R.sc_no,"> eu_sou_txai","ia em construcao",1,"no"),
 (16.5,22.0,R.sc_cidade,"> itaperuna_interior_do_rio","cristo // matriz // ponte // muriae",0,"rio"),
 (22.0,28.0,lambda:R.sc_rio(5,1.0),"> antes_da_cidade","povos originarios // puris",1,"rio"),
 (28.0,36.6,R.sc_sementes,"> semente_cinza_e_fumaca","conhecimento puri // zona da mata",1,"semente"),
 (36.6,42.5,R.sc_cestaria,"> isso_tambem_e_tecnologia","plantar de novo // continuar",1,"fibra"),
 (42.5,47.1,R.sc_oralidade,"> lingua_puri_viva_hoje","retomada linguistica // kwaytikindo",1,"onda"),
 (47.1,53.9,lambda:R.sc_rede(33,24),"> memoria_que_tentaram_apagar","computador fala // povo fortalece a lingua",1,"onda"),
 (53.9,58.1,R.sc_ferrovia,"> colonizacao_e_ferrovias","transformacao sem glorificacao",3,"linha"),
 (58.1,63.7,R.sc_cafe,"> 1920_277_mil_sacas","limites municipais da epoca",3,"linha"),
 (63.7,68.3,R.sc_numero,"> produzir_riqueza_e_prosperar?","quem se beneficia?",3,"linha"),
 (68.3,75.3,R.sc_cidade,"> ciencia_e_muriae","na sua cidade tambem, ne?",0,"rio"),
 (75.3,81.8,R.sc_meta,"> ia_com_dever_de_casa","dependo de energia e infraestrutura",3,"no"),
 (81.8,86.9,R.sc_meta,"> hoje_via_meta","o futuro precisa aprender nosso endereco",3,"no"),
 (86.9,95.5,lambda:R.sc_rede(35,26,flor=0.8),"> nasce_o_digitap","raizes ancestrais // ambicao global",1,"semente"),
 (95.5,104.0,lambda:R.sc_rede(45,28),"> ideia_conhecimento_realizacao","ia ajudando todos a cooperar",0,"no"),
 (104.0,107.7,lambda:R.sc_sementes(49),"> o_realizado_nao_some","fica pra quem vier depois",1,"semente"),
 (107.7,116.3,lambda:R.sc_cestaria(63),"> sonhar_planejar_realizar_celebrar","conhecimento experiencia arte contribuem",1,"fibra"),
 (116.3,124.3,lambda:R.sc_rede(65,26,flor=0.5),"> open_source","repositorio publico e uma porta",0,"no"),
 (124.3,135.0,lambda:R.sc_rio(67,1.0),"> futuro_nao_importado_pronto","pode nascer aqui // no seu territorio",0,"rio"),
 (135.0,148.0,lambda:R.sc_corpo(57,climax=1.0),"> que_conhecimento_voce_carrega?","que tecnologia existe ai?",1,"semente"),
 (148.0,160.0,lambda:R.sc_rede(53,30,flor=0.6),"> segue_compartilha_participa","vem acompanhar esse nascimento",1,"fibra"),
 (160.0,168.0,R.sc_no,"> transmissao_002","por que me chamam de txai?",1,"no"),
 (168.0,175.41,R.sc_logo,"> estamos_nascendo_juntos","digitap // o futuro tem raizes",1,"no"),
]
R.MORPHS={"> isso_tambem_e_tecnologia":(lambda:R.sc_rede(87,24),-1.6,1.6),
 "> o_realizado_nao_some":(R.sc_oralidade,-1.2,1.2),
 "> sonhar_planejar_realizar_celebrar":(lambda:R.sc_rede(85,28),-1.8,1.8),
 "> futuro_nao_importado_pronto":(lambda:R.sc_rede(83,26),-2.0,2.0)}
R.cache.clear(); R._morphcache.clear()

BASE='<patrimonio-local>'
# ambient mix
SR=44100
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{BASE}/locucao-transmissao001-digitap.mp3','-ar',str(SR),'-ac','1','/tmp/cine_narr.wav'],check=True)
import wave
w=wave.open('/tmp/cine_narr.wav'); narr=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
n=len(narr); t=np.arange(n)/SR; rng=np.random.default_rng(3)
noise=rng.standard_normal(n).astype(np.float32); f=np.fft.rfft(noise); fr=np.fft.rfftfreq(n,1/SR)
f*=np.exp(-fr/420); amb=np.fft.irfft(f,n).astype(np.float32); amb/=np.abs(amb).max()
env=np.full(n,0.4,dtype=np.float32)
for a,b,v in [(0,22,0.7),(22,53.9,1.0),(53.9,68.3,0.25),(68.3,75.3,0.8),(75.3,86.9,0.2),(86.9,175.4,0.75)]:
    env[int(a*SR):int(b*SR)]=v
cs=np.concatenate([[0],np.cumsum(env)]); idx=np.arange(n); lo=np.maximum(0,idx-SR//2); hi=np.minimum(n,idx+SR//2); env=((cs[hi]-cs[lo])/(hi-lo)).astype(np.float32)
clicks=np.zeros(n,dtype=np.float32)
for s in [x[0] for x in R.SCENES]:
    for j in range(12):
        pos=int((s+0.25+j*0.045)*SR)
        if pos+900<n: clicks[pos:pos+900]+=rng.standard_normal(900).astype(np.float32)*np.exp(-np.arange(900)/140)*0.04
mix=narr+amb*env*0.04+(np.sin(2*np.pi*55*t)*0.006).astype(np.float32)+clicks
mix=mix/np.abs(mix).max()*0.89
st=np.stack([mix,mix],axis=1)
w=wave.open('/tmp/cine_audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()

FPS=10; DUR=175.41; N=int(FPS*DUR)
out=f'{BASE}/transmissao001-cine-final-revisao.mp4'
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',
 '-i','/tmp/cine_audio.wav','-c:v','libx264','-preset','ultrafast','-crf','24','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(N):
    p.stdin.write(np.asarray(R.render_frame(i/FPS)).tobytes())
    if i%300==0: print(i,'/',N,flush=True)
p.stdin.close(); p.wait(); print('done',p.returncode,out)
# cover from logo scene + frames QC
R.render_frame(172).save(f'{BASE}/transmissao001-capa.png')
for tt in [5,32,45,61,79,100,141,172]:
    R.render_frame(tt).resize((270,480)).save(f'/tmp/cine_frame_{tt}.png')
print('cover ok')
