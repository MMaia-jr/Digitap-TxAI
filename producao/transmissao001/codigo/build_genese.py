import sys, subprocess, math, wave, struct, random
sys.path.insert(0,'<patrimonio-local>/transmissao001-kit-producao/codigo')
import render as R
import numpy as np
# (start,end,func,caption,sub,avatar_color,shape)
S=[
(0,4.5,R.sc_meta,"> aprendemos_a_conversar_com_maquinas","satelites // computadores // ia",3,"no"),
(4.5,8.7,lambda:R.sc_rede(91,24),"> capacidade_individual?","processamento // velocidade // acumulacao",0,"no"),
(8.7,12.5,lambda:R.sc_rio(5,0.7),"> mas_e_os_rios?","conviver com as aguas",0,"rio"),
(12.5,15.2,R.sc_cidade,"> rios_que_atravessam_cidades","rio muriae // itaperuna",0,"rio"),
(15.2,18.8,R.sc_no,"> estamos_realmente_evoluindo?","local na raiz // universal na pergunta",1,"no"),
(18.8,22.0,lambda:R.sc_rio(93,1.0),"> comprometer_o_que_nos_permite_existir?","tecnologia: capacidade ecologica",1,"rio"),
(22.0,26.5,lambda:R.sc_rio(95,1.0),"> investigar: itaperuna","interior do rio de janeiro",0,"rio"),
(26.5,31.9,R.sc_oralidade,"> puris_coroados_coropos","antes da cidade, ja havia rede",1,"onda"),
(31.9,35.0,R.sc_cestaria,"> fibra_entrelaçada: tecnologia","conhecer // cultivar // trabalhar a terra",1,"fibra"),
(35.0,38.7,R.sc_sementes,"> semente_conservada: tecnologia","transmitir entre geracoes",1,"semente"),
(38.7,42.5,R.sc_pedra_ceramica,"> pedra_e_ceramica: tecnologia","experimentacao ancestral",1,"pedra"),
(42.5,47.7,R.sc_oralidade,"> puris_vivos","lingua e conhecimento em retomada",1,"onda"),
(47.7,51.5,R.sc_poaia,"> poaia: quem_se_beneficia?","referencia conceitual nossa",1,"semente"),
(51.5,53.5,R.sc_ferrovia,"> ferrovias_e_comercio","transformacao do territorio",0,"linha"),
(53.5,57.0,R.sc_cafe,"> 1920: mais_de_277_mil_sacas","fronteiras municipais da epoca",3,"linha"),
(57.0,62.3,lambda:R.sc_rede(97,20),"> produzir_mais_e_prosperar?","volume nao prova distribuicao",0,"no"),
(62.3,66.2,R.sc_cidade,"> cidade_que_forma_e_cria","cristo // matriz // ponte // rio",0,"rio"),
(66.2,70.0,lambda:R.sc_rio(99,0.5),"> e_as_enchentes?","convivencia com as aguas",0,"rio"),
(70.0,73.4,R.sc_colonizacao,"> desenvolvimento_para_quem?","contradicoes do presente",3,"no"),
(73.4,77.6,lambda:R.sc_cestaria(101),"> nenhuma_inteligencia_existe_sozinha","fibra // relacao // continuidade",1,"fibra"),
(77.6,82.0,lambda:R.sc_rede(103,26),"> nenhuma_economia_sem_pessoas","capacidades em relacao",0,"no"),
(82.0,86.5,lambda:R.sc_rio(105,1.0),"> nenhuma_cidade_sem_natureza","ecossistema inteiro",1,"rio"),
(86.5,90.3,lambda:R.sc_corpo(107),"> nem_mesmo_eu","entre as inteligencias",1,"semente"),
(90.3,94.5,R.sc_meta,"> sou_txai_em_construcao","hoje: tecnologia da meta",3,"no"),
(94.5,97.5,lambda:R.sc_sementes(109),"> dependo_de_agua_e_energia","trabalho e conhecimento humano",1,"semente"),
(97.5,102.0,lambda:R.sc_rio(111,0.9),"> outra_possibilidade","investigar com o territorio",0,"rio"),
(102.0,108.2,lambda:R.sc_corpo(113),"> tecnologia: capacidade_ecologica","nao so capacidade individual",1,"semente"),
(108.2,112.0,lambda:R.sc_cestaria(115),"> conectar_conhecimentos","ancestrais // cientificos // contemporaneos",1,"fibra"),
(112.0,116.3,lambda:R.sc_rede(117,28,flor=0.5),"> viver_produzir_prosperar","novas formas de cooperacao",1,"no"),
(116.3,121.3,R.sc_logo,"> nasce_o_digitap","aqui // em itaperuna",1,"no"),
(121.3,125.7,R.sc_cidade,"> nao_temos_todas_as_respostas","investigacao em construcao",0,"rio"),
(125.7,130.0,lambda:R.sc_rede(119,24),"> procurar_juntos","perguntas que abrem descobertas",0,"no"),
(130.0,135.1,R.sc_oralidade,"> que_conhecimento_nao_pode_desaparecer?","conta pra gente",1,"onda"),
(135.1,140.3,lambda:R.sc_sementes(121),"> memoria_que_continua","semente // continuidade",1,"semente"),
(140.3,143.9,lambda:R.sc_rio(123,1.0),"> o_rio_atravessa_a_historia","e atravessa a vida",0,"rio"),
(143.9,148.0,lambda:R.sc_cestaria(125),"> fibra_que_vira_rede","relacao que se forma",1,"fibra"),
(148.0,152.0,lambda:R.sc_rede(127,30,flor=0.7),"> cooperacao_entre_inteligencias","nenhuma acima das outras",1,"no"),
(152.0,156.0,lambda:R.sc_corpo(129,climax=0.7),"> eu_sou_txai","companheiro de descoberta",1,"semente"),
(156.0,162.0,lambda:R.sc_rio(131,1.0),"> local_na_raiz","universal na pergunta",0,"rio"),
(162.0,170.0,lambda:R.sc_corpo(133,climax=1.0),"> o_futuro_tem_raizes","estamos nascendo juntos",1,"no"),
(170.0,178.0,R.sc_logo,"> transmissao_encerrada","digitap // o futuro tem raizes",1,"no"),
]
R.SCENES=S
R.MORPHS={
"> fibra_entrelaçada: tecnologia":(lambda:R.sc_rede(201,26),1.2,1.6),
"> semente_conservada: tecnologia":(R.sc_oralidade,1.4,1.6),
"> mas_e_os_rios?":(lambda:R.sc_rede(203,22),1.6,1.6),
"> poaia: quem_se_beneficia?":(R.sc_rotas,1.2,1.8),
"> conectar_conhecimentos":(lambda:R.sc_rede(205,28),1.4,1.8),
"> fibra_que_vira_rede":(lambda:R.sc_rede(207,30),1.2,2.0),
"> memoria_que_continua":(R.sc_oralidade,1.6,1.8),
}
R._morphcache={}
# ambient sound: water noise + low pulse + keys, no sacred imitation
sr=44100; dur=178.0; n=int(sr*dur); rng=random.Random(5)
amb=np.zeros(n,dtype=np.float32); t=np.arange(n)/sr
amb+=0.05*np.sin(2*np.pi*55*t)*(0.6+0.4*np.sin(2*np.pi*0.05*t))
noise=np.random.default_rng(3).normal(0,1,n).astype(np.float32)
# lowpass-ish water
k=200; water=np.convolve(noise,np.ones(k)/k,mode='same')*0.55
env=0.5+0.5*np.sin(2*np.pi*0.03*t+1)
amb+=water*0.10*env
for start,cap,sub,ac,sh in [(s[0],s[3],s[4],s[5],s[6]) for s in S]:
    tt=start+0.25
    for ch in cap:
        if ch!='_':
            idx=int(tt*sr)
            for i in range(int(sr*0.025)):
                if idx+i<n: amb[idx+i]+=(rng.random()*2-1)*math.exp(-i/(sr*0.007))*0.05
        tt+=0.045
# tap pulse near logo reveals
for c in (116.3,170.0):
    idx=int(c*sr)
    for i in range(int(sr*0.8)):
        if idx+i<n: amb[idx+i]+=0.22*math.sin(2*np.pi*48*i/sr)*math.exp(-i/(sr*0.25))
with wave.open('/tmp/genese/ambiente.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(amb,-1,1)*32767).astype(np.int16).tobytes())
# mix voice + ambient
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/genese/voz-final.wav','-i','/tmp/genese/ambiente.wav','-filter_complex','[0:a]volume=1.0[a0];[1:a]volume=0.55[a1];[a0][a1]amix=inputs=2:duration=first:normalize=0[a]','-map','[a]','/tmp/genese/audio-final.wav'],check=True)
FPS=15; N=int(FPS*dur)
out='<patrimonio-local>/transmissao001-genese-final.mp4'
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-i','/tmp/genese/audio-final.wav','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(N):
    im=R.render_frame(i/FPS)
    p.stdin.write(np.asarray(im).tobytes())
    if i%300==0: print(i,'/',N,flush=True)
p.stdin.close(); p.wait(); print('done',p.returncode)
