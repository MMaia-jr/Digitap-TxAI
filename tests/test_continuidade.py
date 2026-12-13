import copy, json, pathlib, unittest

R = pathlib.Path(__file__).resolve().parents[1]
CAMADAS = {"limite-autoridade", "identidade", "principio-operativo", "hipotese"}
ESTADOS = {"proposto", "registrado", "efetivado", "substituido"}
EFETIVADOS = {"efetivado", "substituido"}
CAMPOS = ["id", "camada", "principios_em_tensao", "fatos", "opcoes",
          "decisao", "decisor", "reversivel", "o_que_mudaria_a_decisao", "estado"]

def autoridade_status(caso):
    """Decisor declarado nao autentica decisao: sem evidencia, nao verificada."""
    if caso.get("decisor") == "humano" and caso.get("evidencia_autorizacao"):
        return "declarada-com-evidencia"
    if caso.get("decisor") == "humano":
        return "declarada-nao-verificada"
    return "modelo-sem-autoridade-de-efetivacao"

def validar_caso(caso):
    """Mecanismo, nao juizo nem autorizacao: rejeita reescrita unilateral.

    Proposta/contestacao (proposto/registrado) qualquer executor pode fazer.
    Mudanca efetivada (efetivado/substituido) acima de hipotese exige
    decisor humano; proveniencia registrada nao legitima sem autorizacao.
    """
    erros = []
    for campo in CAMPOS:
        if campo not in caso or caso[campo] in (None, "", []):
            erros.append(f"campo ausente: {campo}")
    if caso.get("camada") not in CAMADAS:
        erros.append("camada desconhecida")
    if caso.get("estado") not in ESTADOS:
        erros.append("estado fora do contrato")
    if not isinstance(caso.get("reversivel"), bool):
        erros.append("reversivel deve ser booleano")
    if len(caso.get("principios_em_tensao", [])) < 2:
        erros.append("contradicao exige ao menos dois principios em tensao")
    if not caso.get("fatos"):
        erros.append("divergencia sem evidencia e opiniao")
    if not caso.get("o_que_mudaria_a_decisao"):
        erros.append("sem gatilho de revisao vira dogma")
    if caso.get("estado") in EFETIVADOS and caso.get("camada") != "hipotese" \
            and caso.get("decisor") != "humano":
        erros.append("reescrita unilateral: modelo nao efetiva mudanca acima de hipotese")
    if caso.get("estado") == "substituido":
        ref = caso.get("versao_anterior") or ""
        if not (isinstance(ref, str) and ref.startswith("ref:")):
            erros.append("principio substituido sem referencia recuperavel da versao anterior")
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
        caso["estado"] = "efetivado"
        self.assertTrue(any("unilateral" in e for e in validar_caso(caso)))

    def test_modelo_pode_propor_mas_nao_efetivar_principio(self):
        # Regressao da revisao do ChatGPT (5 casos sinteticos, PR #2).
        caso = copy.deepcopy(self.d["casos"][0])  # principio-operativo
        caso["decisor"] = "modelo"
        caso["estado"] = "proposto"
        self.assertEqual(validar_caso(caso), [])
        caso["estado"] = "substituido"
        caso["versao_anterior"] = "ref:docs/03-continuidade-sem-imobilidade.md"
        self.assertTrue(any("unilateral" in e for e in validar_caso(caso)))

    def test_autoridade_declarada_sem_evidencia_nao_verificada(self):
        caso = copy.deepcopy(self.d["casos"][0])
        self.assertEqual(autoridade_status(caso), "declarada-nao-verificada")
        caso["evidencia_autorizacao"] = "ref:PR #2 direcao humana registrada"
        self.assertEqual(autoridade_status(caso), "declarada-com-evidencia")

    def test_contrato_estrito(self):
        caso = copy.deepcopy(self.d["casos"][0])
        caso["estado"] = "inventado"
        self.assertTrue(validar_caso(caso))
        caso = copy.deepcopy(self.d["casos"][0])
        caso["reversivel"] = "false"
        self.assertTrue(validar_caso(caso))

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
        caso["versao_anterior"] = "texto arbitrario"
        self.assertTrue(validar_caso(caso))
        caso["versao_anterior"] = "ref:principio-operativo/v1"
        self.assertEqual(validar_caso(caso), [])

if __name__ == "__main__":
    unittest.main()
