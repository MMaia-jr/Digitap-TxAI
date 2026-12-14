import hashlib, json, pathlib, tempfile, unittest
R=pathlib.Path(__file__).resolve().parents[1]
def verificar(sha_declarado, fonte):
    """Integridade por bytes. Fonte ausente = NAO_VERIFICADO, nunca PASS.
    Integridade nao implica autorizacao de divulgacao nem aceite."""
    if fonte is None or not pathlib.Path(fonte).exists():
        return "NAO_VERIFICADO"
    h=hashlib.sha256(pathlib.Path(fonte).read_bytes()).hexdigest()
    return "INTEGRO" if h==sha_declarado else "DIVERGENTE"
class T(unittest.TestCase):
    def test_fixtures_sinteticas(self):
        with tempfile.TemporaryDirectory() as td:
            p=pathlib.Path(td)/"a.bin"; p.write_bytes(b"txai")
            sha=hashlib.sha256(b"txai").hexdigest()
            self.assertEqual(verificar(sha,p),"INTEGRO")
            p.write_bytes(b"txai-alterado")
            self.assertEqual(verificar(sha,p),"DIVERGENTE")
            self.assertEqual(verificar(sha,pathlib.Path(td)/"ausente.bin"),"NAO_VERIFICADO")
            self.assertEqual(verificar(sha,None),"NAO_VERIFICADO")
    def test_identidade_unica_e_variantes(self):
        d=json.loads((R/"docs/patrimonio-manifesto.json").read_text())
        ids=[i["id"] for i in d["itens"]]
        self.assertEqual(len(ids),len(set(ids)))
        esc=[i for i in d["itens"] if i["id"]=="esqueleto-json"][0]
        hashes={v["sha256"] for v in esc["variantes"]}
        self.assertEqual(len(hashes),2)  # v1 e v2 preservadas, sem sobrescrever
        self.assertIn(esc["sha256"],hashes)
    def test_integridade_separada_de_autorizacao(self):
        d=json.loads((R/"docs/patrimonio-manifesto.json").read_text())
        for i in d["itens"]:
            self.assertIn("verificacao_integridade",i)
            self.assertIn("pendente",i["direitos"])  # integro != autorizado a divulgar
            self.assertNotEqual(i["estado"],"aceito")
if __name__=="__main__": unittest.main()
