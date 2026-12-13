"""Experimento A/B/C/D: a recuperacao da experiencia fez diferenca?

Condicoes iniciais IDENTICAS em A, B e C (mesmo alvo, regiao, corpo,
cena nova com zoom=1, mesma licao/autorizacao/limite). A unica variavel
entre B e C e recuperar (C) ou nao (B) a experiencia registrada em A.
Controle adicional sham: experiencia falsa/sem estrategia -- se ela
tambem funcionasse, o efeito seria do sinalizador, nao do conteudo.
D: situacao inedita (diagonal, outro raio), com controle D-sem-memoria
nas mesmas condicoes iniciais de D.

Veredito desfavoravel e preservado: se B == C, memoria_acrescentou=False.
Politica deterministica de referencia; nao prova cognicao de LLM,
aprendizagem persistente nem integracao com a Memoria Viva real.
"""
import copy, json
from toque_matriz import Scene, run_adaptive

LESSON = {"id": "licao-toque-zoom", "fonte": "fixture-contrato-memoria-viva",
          "consequencia": "zoom", "contato_min_s": 0.25, "autorizada": True}
INITIAL = {"target": (0.90, 0.0), "region_radius": 0.02, "max_approach_h": 0.65}
NOVEL = {"target": (-0.55, 0.45), "region_radius": 0.03, "max_approach_h": 0.65}


def _attempt(cond, key, experience=None):
    scene = Scene()  # cena nova, zoom=1: condicao inicial identica
    r = run_adaptive(target=cond["target"], region_radius=cond["region_radius"],
                     scene=scene, lesson=copy.deepcopy(LESSON), authorized=True,
                     idempotency_key=key, experience=experience,
                     max_approach_h=cond["max_approach_h"])
    return {"resultado": r["resultado"], "zoom_final": scene.zoom,
            "deslocamento_h": round(r.get("deslocamento_h", 0.0), 6),
            "residuo_h": (round(r["residuo_h"], 6) if r.get("residuo_h") is not None else None),
            "eventos": [e["tipo"] for e in r.get("eventos", [])],
            "_experiencia": r.get("experiencia")}


def run_experiment():
    a = _attempt(INITIAL, "a")
    exp = a.pop("_experiencia")
    b = _attempt(INITIAL, "b", experience=None); b.pop("_experiencia")
    sham = _attempt(INITIAL, "sham", experience={"estrategia": "tentar de novo igual"})
    sham.pop("_experiencia")
    c = _attempt(INITIAL, "c", experience=copy.deepcopy(exp)); c.pop("_experiencia")
    d_sem = _attempt(NOVEL, "d-sem", experience=None); d_sem.pop("_experiencia")
    d = _attempt(NOVEL, "d", experience=copy.deepcopy(exp)); d.pop("_experiencia")
    memoria_acrescentou = (b["resultado"] != "realizado"
                           and sham["resultado"] != "realizado"
                           and c["resultado"] == "realizado")
    transferencia = (d_sem["resultado"] != "realizado"
                     and d["resultado"] == "realizado")
    return {
        "condicoes_iniciais_abc": {"alvo": INITIAL["target"], "raio_regiao_h": INITIAL["region_radius"],
                                   "limite_deslocamento_h": INITIAL["max_approach_h"],
                                   "cena": "nova, zoom=1", "unica_variavel_b_vs_c": "recuperar a experiencia de A"},
        "A_primeira_tentativa": a,
        "experiencia_registrada": exp,
        "B_controle_sem_recuperar": b,
        "controle_sham_experiencia_falsa": sham,
        "C_recuperando_experiencia": c,
        "D_situacao_inedita_sem_memoria": d_sem,
        "D_situacao_inedita_com_memoria": d,
        "veredito": {"memoria_acrescentou_capacidade": memoria_acrescentou,
                     "transferencia_situacao_inedita": transferencia,
                     "se_b_igual_c": "resultado desfavoravel preservado: memoria nao acrescentou capacidade demonstrada"},
        "limites": ["politica deterministica de referencia, sem inferencia real",
                    "experiencia e fixture exportavel, nao gravada na Memoria Viva",
                    "deslocamento da raiz e simulacao explicita, sem passos/apoio reais",
                    "restricoes nao avaliadas: limites articulares, equilibrio, identidade visual, trajetoria"],
    }


if __name__ == "__main__":
    print(json.dumps(run_experiment(), ensure_ascii=False, indent=2, default=str))
