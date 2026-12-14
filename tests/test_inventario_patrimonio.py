import json, os, re, unittest
ROOT = os.path.join(os.path.dirname(__file__), "..")
class TestInventario(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = json.load(open(os.path.join(ROOT, "docs/inventario-patrimonio-2026-12-13.json")))
    def test_schema_e_contagem(self):
        self.assertEqual(self.m["schema"], "txai-inventario-patrimonio/v1")
        self.assertEqual(self.m["counts"]["items"], len(self.m["items"]))
        self.assertGreater(len(self.m["items"]), 2000)
    def test_hashes_validos_e_unicos_por_caminho(self):
        paths = [i["path"] for i in self.m["items"]]
        self.assertEqual(len(paths), len(set(paths)))
        for i in self.m["items"]:
            self.assertRegex(i["sha256"], r"^[0-9a-f]{64}$")
            self.assertIn(i["destination"], ("drive", "repo-candidato"))
            self.assertTrue(i["rights"])
    def test_sem_metadados_locais(self):
        for i in self.m["items"]:
            self.assertNotIn("muse-github-snapshot-sync", i["path"])
            self.assertNotIn("__pycache__", i["path"])
    def test_direitos_por_origem_e_divulgacao(self):
        classes = {"catalogo-licencas", "derivado-foto-real",
                   "autoria-propria-licenca-pendente",
                   "autoria-chatgpt-licenca-pendente",
                   "gerado-ou-derivado-licenca-pendente",
                   "estrategia-ou-pessoal", "nao-verificado"}
        for i in self.m["items"]:
            self.assertIn(i["rights_class"], classes)
            self.assertTrue(i["disclosure"])
            if i["disclosure"] == "nao-divulgar-sem-revisao-humana":
                self.assertEqual(i["destination"], "drive")
            if i["rights_class"] in ("estrategia-ou-pessoal", "nao-verificado"):
                self.assertNotEqual(i["destination"], "repo-candidato")
    def test_binarios_fora_do_repo(self):
        for i in self.m["items"]:
            if i["category"] == "binario":
                self.assertEqual(i["destination"], "drive")
if __name__ == "__main__":
    unittest.main()
