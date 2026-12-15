"""Primeiro ciclo operacional do TxAI: o toque na Matriz.

Percepcao (estado estruturado) -> recuperacao (licao autorizada, fixture de
contrato compativel com conceitos da Memoria Viva; NAO e segunda memoria)
-> decisao (politica deterministica de referencia, nao raciocinio de LLM)
-> acao (corpo avalia alcance e INFORMA limites; contato -> soltura -> efeito)
-> observacao/registro exportavel -> retomada idempotente.

Coordenadas do personagem: H=1, y para cima. Comprimentos derivados da pose
canonica de repouso versionada (decisao proposta ao ChatGPT na PR #3),
nao declarados a parte -- fonte unica de verdade anatomica.
Nao demonstra consciencia, autonomia geral nem inferencia real.
"""
import math
from dataclasses import dataclass, field

# Pose canonica de repouso (ombro na origem do braco direito, unidades de H).
REST_POSE = {
    "ombro": (0.0, 0.0),
    "cotovelo": (0.12, -0.13),
    "mao": (0.24, -0.0362),
}
POSE_VERSION = "repouso-canonico-v1"
SAFETY = 0.92  # fracao utilizavel do alcance total


def _dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


class Body:
    """O corpo nao e so efetor: informa o que e viavel antes da acao.

    Correcao (descoberta do ChatGPT na PR #3): cadeia de dois segmentos
    desiguais tem alcance MINIMO |l1-l2| alem do maximo. O alcance e um
    anel [Rmin, Rmax]; alvo perto demais tambem e inviavel.
    """

    def __init__(self, rest_pose=REST_POSE, shoulder=None):
        self.shoulder = shoulder if shoulder is not None else rest_pose["ombro"]
        self.l1 = _dist(rest_pose["ombro"], rest_pose["cotovelo"])
        self.l2 = _dist(rest_pose["cotovelo"], rest_pose["mao"])
        self.min_reach = abs(self.l1 - self.l2)
        self.max_reach = SAFETY * (self.l1 + self.l2)

    def shifted(self, dx, dy):
        """Simulacao explicita de deslocamento da raiz/ombro (sem alegar
        passos ou apoio reais)."""
        return Body(shoulder=(self.shoulder[0] + dx, self.shoulder[1] + dy))

    def capacity(self):
        """Consulta de capacidade: o que foi calculado, o que nao foi.
        Sem porcentagem de confianca para distancia exata."""
        return {"alcance_min_h": self.min_reach, "alcance_max_h": self.max_reach,
                "margem_seguranca": SAFETY, "pose_version": POSE_VERSION,
                "restricoes_avaliadas": ["anel_radial"],
                "restricoes_nao_avaliadas": ["limites_articulares", "equilibrio_apoio",
                                             "identidade_visual", "trajetoria"]}

    def assess(self, target, region_radius=0.0):
        """Alvo e regiao: intervalo radial [max(0,d-r), d+r] precisa
        intersectar o anel [Rmin, Rmax]. Residuo = distancia entre
        intervalos quando nao intersectam (minimo geometrico, nao pose IK)."""
        d_center = _dist(self.shoulder, target)
        lo, hi = max(0.0, d_center - region_radius), d_center + region_radius
        if hi < self.min_reach:
            feasible, residual, motivo = False, self.min_reach - hi, "perto-demais"
        elif lo > self.max_reach:
            feasible, residual, motivo = False, lo - self.max_reach, "longe-demais"
        else:
            feasible, residual, motivo = True, 0.0, "alcancavel"
        # Ponto alcancado ao longo do raio ombro->alvo.
        if d_center == 0:
            direction = (1.0, 0.0)
        else:
            direction = ((target[0] - self.shoulder[0]) / d_center,
                         (target[1] - self.shoulder[1]) / d_center)
        if feasible:
            r = min(max(d_center, max(lo, self.min_reach)), min(hi, self.max_reach))
        elif motivo == "longe-demais":
            r = self.max_reach
        else:
            r = self.min_reach
        reached = (self.shoulder[0] + direction[0] * r,
                   self.shoulder[1] + direction[1] * r)
        return {"viavel": feasible, "motivo": motivo, "residuo_h": residual,
                "distancia_borda_h": lo, "intervalo_regiao_h": (lo, hi),
                "alcance_min_h": self.min_reach, "alcance_max_h": self.max_reach,
                "ponto_alcancado": reached}


@dataclass
class Scene:
    zoom: float = 1.0
    applied_effects: set = field(default_factory=set)


def run_cycle(*, target, region_radius, scene, lesson, authorized,
              idempotency_key, body=None, interrupt_after_contact=False, before_effect=None):
    body = body or Body()
    before = {"zoom": scene.zoom}
    base = {"eventos": [], "residuo_h": 0.0,
            "registro": {"fonte_licao": lesson.get("fonte"),
                         "licao_id": lesson.get("id"),
                         "pose_version": POSE_VERSION,
                         "antes": before, "depois": dict(before),
                         "persistencia": "registro exportavel; nao gravado na Memoria Viva"}}
    if idempotency_key in scene.applied_effects:
        return {**base, "resultado": "ja-aplicado"}
    if not authorized or not lesson.get("autorizada"):
        return {**base, "resultado": "bloqueado"}
    # Decisao de referencia: so agir se o corpo informar viabilidade.
    verdict = body.assess(target, region_radius)
    base["residuo_h"] = verdict["residuo_h"]
    base["registro"]["corpo"] = {k: verdict[k] for k in
                                 ("viavel", "motivo", "residuo_h",
                                  "alcance_min_h", "alcance_max_h")}
    if not verdict["viavel"]:
        return {**base, "resultado": "inalcancavel"}
    events = [{"tipo": "contato", "ponto": verdict["ponto_alcancado"],
               "duracao_min_s": lesson.get("contato_min_s", 0.25)}]
    if interrupt_after_contact:
        return {**base, "resultado": "interrompido", "eventos": events}
    events.append({"tipo": "soltura"})
    # Causalidade: efeito somente apos contato confirmado + soltura.
    if before_effect is not None and not before_effect():
        return {**base, "resultado": "bloqueado", "eventos": events}
    if lesson.get("consequencia") == "zoom":
        scene.zoom = round(scene.zoom * 2.0, 6)
    scene.applied_effects.add(idempotency_key)
    events.append({"tipo": "efeito", "consequencia": lesson.get("consequencia")})
    base["registro"]["depois"] = {"zoom": scene.zoom}
    return {**base, "resultado": "realizado", "eventos": events}


APPROACH_MARGIN_H = 0.02  # folga alem do residuo ao reposicionar a raiz
STRATEGY = "reposicionar raiz pelo residuo+folga e reavaliar com o corpo"


def _experience_valid(experience):
    """O CONTEUDO recuperado precisa importar, nao so a presenca de um
    objeto: estrategia reconhecida, pose compativel e residuo registrado.
    Experiencia falsa/irrelevante nao desbloqueia adaptacao (controle sham)."""
    return (isinstance(experience, dict)
            and experience.get("estrategia") == STRATEGY
            and experience.get("pose_version") == POSE_VERSION
            and isinstance(experience.get("residuo_h"), (int, float))
            and experience.get("motivo") in ("longe-demais", "perto-demais"))


def _experience(target, region_radius, verdict):
    """Registro exportavel da tentativa (fixture de contrato; nao gravado
    na Memoria Viva). E o que a tentativa C recupera."""
    return {"alvo": target, "raio_regiao_h": region_radius,
            "motivo": verdict["motivo"], "residuo_h": verdict["residuo_h"],
            "alcance_min_h": verdict["alcance_min_h"],
            "alcance_max_h": verdict["alcance_max_h"],
            "pose_version": POSE_VERSION,
            "estrategia": STRATEGY,
            "persistencia": "registro exportavel; nao gravado na Memoria Viva"}


def run_adaptive(*, target, region_radius, scene, lesson, authorized,
                 idempotency_key, experience=None, max_approach_h=0.65, body=None):
    """Experimento A/B/C: o caso negativo no centro.

    A: sem experiencia, alvo fora do anel -> falha observavel + experiencia.
    B (controle): repetir sem recuperar a experiencia -> mesma falha.
    C: recuperar a experiencia -> propor reposicionamento dentro do limite
       permitido, reavaliar com o corpo, so entao contato->soltura->efeito.
    A estrategia usa o residuo da geometria ATUAL (nao um deslocamento
    memorizado), por isso transfere para situacao inedita -- inclusive
    perto-demais, onde a adaptacao e afastar-se. Se o reposicionamento
    necessario excede o limite permitido: precisa-ajuda, sem deslocar
    a raiz nem produzir efeito. Politica deterministica de referencia:
    nao prova cognicao de LLM nem aprendizagem persistente.
    """
    body = body or Body()
    if not authorized or not lesson.get("autorizada"):
        return {"resultado": "bloqueado", "eventos": [], "deslocamento_h": 0.0,
                "residuo_h": None, "experiencia": None}
    verdict = body.assess(target, region_radius)
    if verdict["viavel"]:
        r = run_cycle(target=target, region_radius=region_radius, scene=scene,
                      lesson=lesson, authorized=authorized,
                      idempotency_key=idempotency_key, body=body)
        return {**r, "deslocamento_h": 0.0, "experiencia": None}
    exp = _experience(target, region_radius, verdict)
    if experience is not None and not _experience_valid(experience):
        return {"resultado": "experiencia-invalida", "motivo": verdict["motivo"],
                "eventos": [], "deslocamento_h": 0.0,
                "residuo_h": verdict["residuo_h"], "experiencia": exp}
    if experience is None:
        return {"resultado": "inalcancavel", "motivo": verdict["motivo"],
                "eventos": [], "deslocamento_h": 0.0,
                "residuo_h": verdict["residuo_h"], "experiencia": exp}
    needed = verdict["residuo_h"] + APPROACH_MARGIN_H
    if needed > max_approach_h:
        return {"resultado": "precisa-ajuda", "motivo": verdict["motivo"],
                "eventos": [], "deslocamento_h": 0.0,
                "residuo_h": verdict["residuo_h"],
                "deslocamento_necessario_h": needed,
                "limite_permitido_h": max_approach_h, "experiencia": exp}
    d = _dist(body.shoulder, target)
    if d == 0:
        ux, uy = 1.0, 0.0
    else:
        ux = (target[0] - body.shoulder[0]) / d
        uy = (target[1] - body.shoulder[1]) / d
    sign = 1.0 if verdict["motivo"] == "longe-demais" else -1.0
    moved = body.shifted(sign * ux * needed, sign * uy * needed)
    recheck = moved.assess(target, region_radius)
    if not recheck["viavel"]:  # nao simular sucesso apos reposicionar
        return {"resultado": "inalcancavel", "motivo": recheck["motivo"],
                "eventos": [], "deslocamento_h": needed,
                "residuo_h": recheck["residuo_h"], "experiencia": exp}
    r = run_cycle(target=target, region_radius=region_radius, scene=scene,
                  lesson=lesson, authorized=authorized,
                  idempotency_key=idempotency_key, body=moved)
    return {**r, "deslocamento_h": needed,
            "direcao": "aproximar" if sign > 0 else "afastar",
            "experiencia_recuperada": experience, "experiencia": exp}
