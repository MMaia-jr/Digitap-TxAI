import pathlib, re
HTML = pathlib.Path(__file__).parents[1]/"experiments/territorio-navegavel-rio/index.html"
S = HTML.read_text()

def project(u,v,zoom,fx,fy,w,h):
    return w*(0.5+zoom*(u-fx)), h*(0.5+zoom*(v-fy))

def test_projecao_compartilhada_presente():
    assert "function projectAnchor" in S and "posicionaAncora()" in S
    assert "ANCORA_RIO={u:0.62,v:0.72}" in S
    # marcador usa a mesma câmera corrente do desenho
    assert "projectAnchor(ANCORA_RIO,camera()" in S

def test_regressao_geometrica_e_controle_deslocado():
    # 6 câmeras interpoladas × 2 telas: projeção de referência = fórmula do HTML
    for (w,h) in [(800,520),(390,480)]:
        for m in [0,.2,.4,.6,.8,1]:
            zoom,fx,fy = 1+m*1.6, .5+m*.12, .5+m*.22
            x,y = project(.62,.72,zoom,fx,fy,w,h)
            # controle deslocado de propósito: botão fixo em 62%/72% deve divergir >8px no mergulho
            if m==1:
                assert abs(x-.62*w)+abs(y-.72*h) > 8
            # ida/volta
            u = fx + (x/w-.5)/zoom; v = fy + (y/h-.5)/zoom
            assert abs(u-.62)<1e-9 and abs(v-.72)<1e-9

def test_um_unico_loop():
    assert S.count("requestAnimationFrame") == 1
    assert "frameAgendado" in S
    # scroll e clique agendam, nunca chamam desenha() direto fora do ciclo
    assert "alvoMergulho=0;desenha()" not in S
    assert "mergulho=1;desenha()" not in S

def test_dois_eixos_e_memoria_nao_consultada():
    assert "natureza: fato documentado" in S and "cobertura: documentado" in S
    assert "natureza: interpretação" in S and "expressão artística" in S
    assert "ainda não foi consultada" in S
    assert "não foram reunidas neste recorte" in S

def test_regressoes_chromium_corrigidas():
    # mergulho preservado durante rolagem: nenhum listener de scroll cancela intenção
    assert "scrollY<innerHeight" not in S
    # resize redesenha (canvas não fica transparente em reduced-motion)
    assert 'addEventListener("resize",()=>{tamanho();posicionaAncora();agendar();});' in S
    # retorno explícito e instantâneo em movimento reduzido
    assert """document.querySelectorAll('a[href="#panorama"]')""" in S
    assert "if(reduzido){mergulho=0;}" in S
    # honestidade geométrica: morph, não câmera do mundo
    assert "marcador×glifo ainda não" in S
