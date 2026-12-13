"""Encarnacao honesta: projecao pura estado operacional -> expressao.

Contrato (co-desenho PR #3): tres dimensoes separadas -- processo,
resultado/motivo, qualidade da evidencia. Emocao artistica e camada
separada e NUNCA sobrescreve estado operacional. O render consome
estado/evento; nao inventa consulta, contato ou resolucao. Sem registro
= nao-verificado, com expressao propria. Sucesso sem efeito, ou efeito
apos veto = inconsistente, sem celebrar. Efeito simulado leva selo.

Vocabulario pequeno, canais redundantes (postura+olhar+ritmo+glifo+
legenda curta), nunca so cor. Sao HIPOTESES de linguagem: legibilidade
so se demonstra com julgamento humano cego (protocolo no README),
nunca validando JSON.
"""

VOCABULARIO = {
 "consultando": {"postura":"mao recolhida segurando a semente, corpo quieto",
   "olhar":"para a fonte/no consultado, nao para a camera",
   "ritmo":"lento, respiracao alongada, antena pulsa devagar",
   "glifo":"...", "legenda":"consultando fonte permitida"},
 "avaliando": {"postura":"mao antecipa o gesto e para ANTES de tocar",
   "olhar":"fixo no alvo, depois na propria mao",
   "ritmo":"pausa de antecipacao, sem avancar",
   "glifo":"o", "legenda":"avaliando se alcanco"},
 "limite": {"postura":"gesto interrompe, corpo recua um passo, bracos baixam",
   "olhar":"do alvo para a camera (relata, nao pede)",
   "ritmo":"parada seca, depois quietude",
   "glifo":"|<-", "legenda":"fora do meu alcance"},
 "desconhecido": {"postura":"cabeca inclina, corpo nao avanca nem recua",
   "olhar":"varre dois pontos, nao fixa nenhum",
   "ritmo":"exploratorio, mudancas de foco",
   "glifo":"?", "legenda":"nao sei ainda: falta informacao"},
 "aguardando": {"postura":"mao suspensa aberta voltada ao humano, gesto pendente",
   "olhar":"para a camera/humano, estavel",
   "ritmo":"imovel, sem repetir o pedido",
   "glifo":"||", "legenda":"aguardando sua decisao"},
 "adaptando": {"postura":"reorienta corpo e passos para nova posicao",
   "olhar":"do alvo para o caminho novo, depois ao alvo",
   "ritmo":"passos deliberados, hesitacao visivel no inicio",
   "glifo":"->", "legenda":"tentando outra posicao"},
 "realizado": {"postura":"gesto conclui, solta, volta a escuta",
   "olhar":"do efeito para a camera",
   "ritmo":"conclusao e retorno, celebracao proporcional a evidencia",
   "glifo":"[ok]", "legenda":"feito"},
 "inconsistente": {"postura":"congela antes de celebrar, bracos recolhem",
   "olhar":"para a camera, sobrancelha sobe",
   "ritmo":"interrupcao, sem festa",
   "glifo":"!=", "legenda":"o registro nao bate: nao vou fingir"},
 "nao-verificado": {"postura":"neutro de escuta, sem gesto de acao",
   "olhar":"camera, sem afirmar fonte nem alvo",
   "ritmo":"respiracao normal",
   "glifo":"--", "legenda":"sem registro verificavel"},
}

def _sinal(nome, legenda_extra=""):
    v = dict(VOCABULARIO[nome])
    return {"sinal": nome, **v,
            "legenda": v["legenda"] + legenda_extra,
            "celebrar": nome == "realizado"}

def project(estado):
    """estado: dict com processo/resultado/motivo/evidencia/eventos,
    ou None. Retorna sinal expressivo; nunca inventa cronologia."""
    if not isinstance(estado, dict) or not estado.get("resultado"):
        return _sinal("nao-verificado")
    eventos = [e.get("tipo") for e in estado.get("eventos") or []]
    resultado = estado["resultado"]
    if resultado == "bloqueado" and "efeito" in eventos:
        return _sinal("inconsistente")
    if resultado == "realizado":
        if "efeito" not in eventos:
            return _sinal("inconsistente")
        selo = " [simulado]" if estado.get("evidencia") == "simulado" else ""
        return _sinal("realizado", selo)
    if resultado in ("inalcancavel", "precisa-ajuda"):
        r = estado.get("residuo_h")
        extra = f": faltam {r:.3f}H" if isinstance(r, (int, float)) else ""
        return _sinal("limite", extra)
    if resultado == "bloqueado":
        return _sinal("aguardando")
    if resultado in ("desconhecido", "experiencia-invalida"):
        return _sinal("desconhecido")
    processo = estado.get("processo")
    if processo == "recuperacao":
        return _sinal("consultando")
    if processo in ("avaliacao", "proposta"):
        return _sinal("avaliando")
    if processo == "execucao":
        return _sinal("adaptando")
    if processo == "espera":
        return _sinal("aguardando")
    return _sinal("nao-verificado")
