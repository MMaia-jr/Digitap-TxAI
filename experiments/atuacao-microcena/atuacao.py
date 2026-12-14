#!/usr/bin/env python3
"""Adaptador de atuacao do TxAI para microcena comparavel.

Separacao de responsabilidades (missao PR #2, 2026-12-13):
- intencao/gesto e composicao artistica: este modulo (TxAI/Muse);
- pose geometrica deterministica (IK, contato): nucleo do ChatGPT em
  ``txai/motion.py`` -- NAO implementado nem alterado aqui;
- renderizacao ASCII/arte rica: render_microcena.py (acervo local/Drive).

Este modulo e stdlib puro e deterministico: dada uma variante e um tempo,
devolve a pose amostrada (dados sinteticos), sem depender de midia.
A interface esperada do nucleo de movimento esta descrita em README.md;
nada aqui afirma integracao ja executada com esse nucleo.
"""
from __future__ import annotations

import math

DURATION_S = 12.0
FPS = 12
SCENE_ID = "itaperuna-rio-muriae-matriz-cristo"
NARRATION_ID = "transmissao001-seg-01-voz-a-primeiros-12s"

VARIANTS = {
    "a-arte-sozinha": {"presence": "none", "acts_on_scene": False},
    "b-txai-em-evidencia": {"presence": "evidence", "acts_on_scene": False},
    "c-txai-atuando": {"presence": "acting", "acts_on_scene": True},
}

# Alvos nomeados do territorio (coordenadas normalizadas da cena 9:16).
TARGETS = {
    "territorio": (0.50, 0.42),
    "matriz": (0.62, 0.40),
    "rio-muriae": (0.45, 0.72),
    "camera": (0.50, 0.50),
    "semente": (0.50, 0.78),
}


def _ease(p: float) -> float:
    p = min(max(p, 0.0), 1.0)
    return p * p * (3.0 - 2.0 * p)


def _lerp(a: float, b: float, p: float) -> float:
    return a + (b - a) * p


def camera_at(t: float) -> dict:
    """Trilha de camera IDENTICA nas tres variantes (comparabilidade).

    O zoom na Matriz acontece no mesmo instante; so na variante C ele e
    causado pelo toque do TxAI. Nas outras, e movimento de camera.
    """
    if t < 4.5:
        zoom, focus = 1.0, TARGETS["territorio"]
    elif t < 6.0:
        p = _ease((t - 4.5) / 1.5)
        zoom = _lerp(1.0, 1.75, p)
        focus = (_lerp(0.50, 0.62, p), _lerp(0.42, 0.40, p))
    elif t < 8.5:
        p = _ease((t - 6.0) / 2.5)
        zoom = _lerp(1.75, 1.25, p)
        focus = (_lerp(0.62, 0.45, p), _lerp(0.40, 0.66, p))
    else:
        p = _ease((t - 8.5) / 3.5)
        zoom = _lerp(1.25, 1.05, p)
        focus = (_lerp(0.45, 0.50, p), _lerp(0.66, 0.46, p))
    return {"zoom": round(zoom, 4), "focus": [round(focus[0], 4), round(focus[1], 4)]}


def _beat(t: float) -> tuple[str, str, str]:
    """(intencao, expressao, alvo_do_olhar) por trecho da microcena."""
    if t < 3.0:
        return "caminhar-e-observar", "curiosidade", "territorio"
    if t < 4.5:
        return "parar-e-olhar", "curiosidade", "matriz"
    if t < 6.0:
        return "apontar-e-tocar", "surpresa", "matriz"
    if t < 8.5:
        return "desenhar-o-rio", "concentracao", "rio-muriae"
    if t < 10.5:
        return "voltar-a-escuta", "carinho", "camera"
    return "convidar", "alegria", "camera"


def pose_at(variant: str, t: float) -> dict:
    """Amostra de pose sintetica da variante no tempo t (segundos)."""
    if variant not in VARIANTS:
        raise ValueError(f"variante desconhecida: {variant}")
    if not 0.0 <= t <= DURATION_S:
        raise ValueError(f"t fora da microcena: {t}")
    presence = VARIANTS[variant]["presence"]
    intention, expression, gaze_name = _beat(t)

    # Raiz (x normalizado do corpo no quadro) e contato dos pes.
    walking = False
    if presence == "acting":
        if t < 3.0:
            root_x = _lerp(0.08, 0.34, _ease(t / 3.0))
            walking = True
        elif t < 8.5:
            root_x = 0.34
        elif t < 10.5:
            root_x = _lerp(0.34, 0.26, _ease((t - 8.5) / 2.0))
            walking = t < 9.5
        else:
            root_x = 0.26
    elif presence == "evidence":
        root_x = 0.26  # presenca fixa em evidencia, sem atuar na cena
    else:
        root_x = 0.26  # pose calculada, mas nao renderizada na variante A

    if walking:
        phase = math.sin(t * 7.0)
        foot_l = phase >= 0
        foot_r = not foot_l
    else:
        foot_l = foot_r = True  # parado: apoio dos dois pes

    # Mao direita: so a variante C aponta/toca/desenha.
    touch = presence == "acting" and 4.5 <= t < 6.0
    draw = 0.0
    if presence == "acting" and 6.0 <= t < 8.5:
        draw = _ease((t - 6.0) / 2.5)
    if touch:
        hand_r = list(TARGETS["matriz"])
    elif draw > 0:
        hand_r = [_lerp(0.62, 0.30, draw), _lerp(0.55, 0.72, draw)]
    else:
        hand_r = [root_x + 0.16, 0.78]  # repouso junto ao corpo/semente

    gaze = TARGETS[gaze_name] if presence == "acting" else TARGETS["camera"]
    return {
        "t": round(t, 3),
        "variant": variant,
        "presence": presence,
        "intention": intention,
        "expression": expression,
        "root_x": round(root_x, 4),
        "walking": walking,
        "foot_contact": {"left": foot_l, "right": foot_r},
        "gaze_target": gaze_name if presence == "acting" else "camera",
        "gaze_xy": [gaze[0], gaze[1]],
        "hand_r_xy": [round(hand_r[0], 4), round(hand_r[1], 4)],
        "touch": touch,
        "draw_progress": round(draw, 4),
        "seed_held": True,
        "camera": camera_at(t),
    }


def sample_poses(variant: str, step_s: float = 0.5) -> list[dict]:
    n = int(round(DURATION_S / step_s))
    return [pose_at(variant, i * step_s) for i in range(n + 1)]


def manifest() -> dict:
    """Manifesto de comparabilidade: o que e igual e o que varia."""
    return {
        "scene_id": SCENE_ID,
        "narration_id": NARRATION_ID,
        "duration_s": DURATION_S,
        "fps": FPS,
        "resolution": [1080, 1920],
        "camera_track": "identica-nas-tres-variantes",
        "caption": "identica-nas-tres-variantes",
        "variants": VARIANTS,
        "only_variable": "presenca-e-atuacao-do-txai",
        "judgment": {
            "first_judge": "Marcos Maia",
            "blind_to_hypothesis": True,
            "criteria_defined_before_showing": [
                "reconhecimento-do-lugar",
                "compreensao-da-ideia-central",
                "desejo-de-continuar-assistindo",
                "lembranca-do-conteudo-apos-intervalo",
            ],
            "volunteers": "somente-com-autorizacao-explicita",
            "publication": "nao-autorizada-neste-ensaio",
        },
        "motion_core_interface": {
            "path_reserved_to_chatgpt": "txai/motion.py",
            "status": "interface-esperada-nao-integrada",
            "expected": "resolver alcance de duas articulacoes e verificar movimento/contato a partir de intencao+alvo",
        },
    }
