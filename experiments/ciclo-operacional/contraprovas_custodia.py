"""Verifica a sensibilidade dos sete testes em cópias sintéticas descartáveis."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

CICLO = Path(__file__).resolve().parent
TESTE = CICLO.parents[1] / "tests" / "test_custodia.py"
CASOS = [
    ("custodia.py", "if not c or not c.aceita:", "if not c:",
     "test_indicacao_nao_basta"),
    ("custodia.py", "fila.extend(self.ficha(i).fontes)", "pass",
     "test_fonte_sem_custodia"),
    ("toque_matriz.py", "if before_effect is not None and not before_effect():",
     "if False:", "test_perda_durante_acao"),
]


def conferir(arquivo=None, trecho=None, troca=None, esperado=None):
    with tempfile.TemporaryDirectory() as tmp:
        pasta = Path(tmp) / "experiments" / "ciclo-operacional"
        pasta.mkdir(parents=True)
        for nome in ("custodia.py", "memoria_autorizada.py", "toque_matriz.py"):
            shutil.copyfile(CICLO / nome, pasta / nome)
        testes = Path(tmp) / "tests"
        testes.mkdir()
        shutil.copyfile(TESTE, testes / TESTE.name)
        if arquivo:
            alvo = pasta / arquivo
            texto = alvo.read_text(encoding="utf-8")
            if texto.count(trecho) != 1:
                raise RuntimeError(f"Revisar mutação em {arquivo}")
            alvo.write_text(texto.replace(trecho, troca), encoding="utf-8")
        r = subprocess.run(
            [sys.executable, "-I", "-B", "-m", "unittest", "discover", "-s", "tests"],
            cwd=tmp, capture_output=True, text=True, timeout=30)
        falhas = [linha.split()[1] for linha in r.stderr.splitlines()
                  if linha.startswith("FAIL: ")]
        if (r.returncode != int(bool(esperado)) or "Ran 7 tests" not in r.stderr
                or "ERROR:" in r.stderr or falhas != ([esperado] if esperado else [])):
            raise RuntimeError(r.stderr)
        print("OK", esperado or "controle intacto")


if __name__ == "__main__":
    conferir()
    for caso in CASOS:
        conferir(*caso)
