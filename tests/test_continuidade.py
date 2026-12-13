import copy, json, pathlib, unittest

R = pathlib.Path(__file__).resolve().parents[1]
CAMADAS = {"limite-autoridade", "identidade", "principio-operativo", "hipotese"}
CAMPOS = ["id", "camada", "principios_em_tensao", "fatos", "opcoes",
          "decisao", "decisor", "reversivel", "o_que_mudaria_a_decisao", "estado"]

def validar_caso(caso):
    """Mecanismo, nao juizo: rejeita reescrita unilateral e caso sem rastro."""
    erros = []
    for campo in CAMPOS:
        if campo not in caso or caso[campo] in (None, "", []):
            erros.append(f"campo ausente: {campo}")
    if caso.get("camada") not in CAMADAS:
        erros.append("camada desconhecida")
    if len(caso.get("principios_em_tensao", [])) < 2:
        erros.append("contradicao exige ao menos dois principios em tensao")
    if not caso.get("fatos"):
        erros.append("divergencia sem evidencia e opiniao")
    if not caso.get("o_que_mudaria_a_decisao"):
        erros.append("sem gatilho de revisao vira dogma")
    # Modelo nao altera camada superior por interpretacao.
    if caso.get("camada") in {"limite-autoridade", "identidade"} \
            and caso.get("decisor") != "humano":
        erros.append("reescrita unilateral de autoridade/identidade")
    if caso.get("estado") == "substituido" and not caso.get("versao_anterior"):
        erros.append("principio substituido sem versao anterior preservada")
    return erros

class T(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(
            (R / "experiments/continuidade/casos-contradicao.json").read_text())

    def test_casos_registrados_validos(self):
        self.assertEqual(self.d["schema"], "txai-casos-contradicao/1")
        ids = [c["id"] for c in self.d["casos"]]
        self.assertEqual(len(ids), len(set(ids)))
        for caso in self.d["casos"]:
            self.assertEqual(validar_caso(caso), [], caso["id"])

    def test_reescrita_unilateral_rejeitada(self):
        caso = copy.deepcopy(self.d["casos"][1])
        caso["decisor"] = "modelo"
        self.assertTrue(any("unilateral" in e for e in validar_caso(caso)))

    def test_sem_evidencia_ou_sem_revisao_rejeitado(self):
        caso = copy.deepcopy(self.d["casos"][0])
        caso["fatos"] = []
        self.assertTrue(validar_caso(caso))
        caso = copy.deepcopy(self.d["casos"][0])
        caso["o_que_mudaria_a_decisao"] = ""
        self.assertTrue(validar_caso(caso))

    def test_substituido_sem_versao_anterior_rejeitado(self):
        caso = copy.deepcopy(self.d["casos"][0])
        caso["estado"] = "substituido"
        self.assertTrue(validar_caso(caso))
        caso["versao_anterior"] = "principio-operativo v1 preservado"
        self.assertEqual(validar_caso(caso), [])

if __name__ == "__main__":
    unittest.main()
