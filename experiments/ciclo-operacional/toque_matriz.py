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
    """O corpo nao e so efetor: informa o que e viavel antes da acao."""

    def __init__(self, rest_pose=REST_POSE):
        self.shoulder = rest_pose["ombro"]
        self.l1 = _dist(rest_pose["ombro"], rest_pose["cotovelo"])
        self.l2 = _dist(rest_pose["cotovelo"], rest_pose["mao"])
        self.max_reach = SAFETY * (self.l1 + self.l2)

    def assess(self, target, region_radius=0.0):
        """Alvo e regiao, nao ponto: basta alcancar a borda mais proxima."""
        d_center = _dist(self.shoulder, target)
        d_edge = max(0.0, d_center - region_radius)
        feasible = d_edge <= self.max_reach
        residual = max(0.0, d_edge - self.max_reach)
        # Ponto efetivamente alcancado (clamp na direcao do alvo).
        if d_center == 0:
            reached = self.shoulder
        else:
            r = min(d_edge, self.max_reach)
            reached = (self.shoulder[0] + (target[0] - self.shoulder[0]) / d_center * r,
                       self.shoulder[1] + (target[1] - self.shoulder[1]) / d_center * r)
        return {"viavel": feasible, "residuo_h": residual,
                "distancia_borda_h": d_edge, "alcance_max_h": self.max_reach,
                "ponto_alcancado": reached}


@dataclass
class Scene:
    zoom: float = 1.0
    applied_effects: set = field(default_factory=set)


def run_cycle(*, target, region_radius, scene, lesson, authorized,
              idempotency_key, body=None, interrupt_after_contact=False):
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
                                 ("viavel", "residuo_h", "alcance_max_h")}
    if not verdict["viavel"]:
        return {**base, "resultado": "inalcancavel"}
    events = [{"tipo": "contato", "ponto": verdict["ponto_alcancado"],
               "duracao_min_s": lesson.get("contato_min_s", 0.25)}]
    if interrupt_after_contact:
        return {**base, "resultado": "interrompido", "eventos": events}
    events.append({"tipo": "soltura"})
    # Causalidade: efeito somente apos contato confirmado + soltura.
    if lesson.get("consequencia") == "zoom":
        scene.zoom = round(scene.zoom * 2.0, 6)
    scene.applied_effects.add(idempotency_key)
    events.append({"tipo": "efeito", "consequencia": lesson.get("consequencia")})
    base["registro"]["depois"] = {"zoom": scene.zoom}
    return {**base, "resultado": "realizado", "eventos": events}
