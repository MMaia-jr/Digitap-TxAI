"""Contrato sintético de processo único. As identidades são dados de teste."""
from dataclasses import dataclass, replace
from hashlib import sha256
import json
from uuid import uuid4

from toque_matriz import run_cycle


class ErroAmpliacaoAutoridade(ValueError):
    pass


@dataclass(frozen=True)
class Registro:
    id: str
    autoridade: str
    escopo: frozenset[str]
    finalidade: str
    inicio: int
    fim: int | None
    fontes: tuple[str, ...]
    conteudo: str | None
    hash_conteudo: str
    estado: str = "ativa"


@dataclass(frozen=True)
class Evento:
    tipo: str
    alvo: str
    ator: str
    instante: int


class Memoria:
    """Relógio lógico em segundos. Derivação sempre exige todas as fontes."""

    def __init__(self, relogio, ativas, guardiao):
        self.agora = relogio
        self._ativas = set(ativas)
        self._guardiao = guardiao
        self._registros = {}
        self._filhos = {}
        self.eventos = []

    def _evento(self, tipo, alvo, ator):
        self.eventos.append(Evento(tipo, alvo, ator, self.agora()))

    def ficha(self, chave):
        """Inspeção privilegiada do teste, nunca usada como permissão de ação."""
        return self._registros[chave]

    def criar(self, ator, escopo, conteudo, *, finalidade="execucao", inicio=0, fim=None):
        return self._gravar(ator, escopo, conteudo, finalidade, inicio, fim, ())

    def _gravar(self, ator, escopo, conteudo, finalidade, inicio, fim, fontes):
        if ator not in self._ativas:
            raise PermissionError(ator)
        if not escopo or isinstance(escopo, str) or (fim is not None and fim <= inicio):
            raise ValueError("escopo ou vigência inválidos")
        if not isinstance(conteudo, dict):
            raise ValueError("conteúdo deve ser objeto JSON")
        dados = json.dumps(conteudo, sort_keys=True, allow_nan=False)
        chave = str(uuid4())
        self._registros[chave] = Registro(
            chave, ator, frozenset(escopo), finalidade, inicio, fim,
            fontes, dados, sha256(dados.encode()).hexdigest())
        self._filhos[chave] = set()
        for pai in fontes:
            self._filhos[pai].add(chave)
        self._evento("derivada" if fontes else "criada", chave, ator)
        return chave

    def derivar(self, ator, fontes, conteudo, *, escopo=None, finalidade=None):
        ids = tuple(dict.fromkeys(fontes))
        if not ids or not all(self._vigente(i) for i in ids):
            raise PermissionError("fontes ausentes ou indisponíveis")
        pais = [self.ficha(i) for i in ids]
        comum = frozenset.intersection(*(p.escopo for p in pais))
        pedido = comum if escopo is None else frozenset(escopo)
        uso = pais[0].finalidade if finalidade is None else finalidade
        if not pedido or not pedido <= comum or any(p.finalidade != uso for p in pais):
            raise ErroAmpliacaoAutoridade("uso fora da interseção")
        fim = min((p.fim for p in pais if p.fim is not None), default=None)
        return self._gravar(ator, pedido, conteudo, uso, max(p.inicio for p in pais), fim, ids)

    def _mudar(self, chave, estado, ator):
        r = self.ficha(chave)
        if r.estado == estado or r.estado == "esquecida":
            return
        dados = None if estado == "esquecida" else r.conteudo
        self._registros[chave] = replace(r, estado=estado, conteudo=dados)
        self._evento(estado, chave, ator)

    def _vigente(self, chave):
        agora = self.agora()
        fila, vistos = [chave], set()
        while fila:
            i = fila.pop()
            if i in vistos:
                continue
            vistos.add(i)
            r = self._registros.get(i)
            if not r or r.estado != "ativa" or r.autoridade not in self._ativas:
                return False
            if agora < r.inicio:
                return False
            if r.fim is not None and agora >= r.fim:
                self._mudar(i, "expirada", "relogio")
                return False
            fila.extend(r.fontes)
        return True

    def recuperar(self, chave, contexto="geometria", finalidade="execucao"):
        if self._vigente(chave):
            r = self.ficha(chave)
            if contexto in r.escopo and finalidade == r.finalidade:
                return json.loads(r.conteudo)
        return None

    def revogar(self, chave, ator):
        if ator != self._guardiao and (ator != self.ficha(chave).autoridade or ator not in self._ativas):
            raise PermissionError(ator)
        fila, vistos = [chave], set()
        while fila:
            i = fila.pop()
            if i not in vistos:
                vistos.add(i)
                self._mudar(i, "revogada", ator)
                fila.extend(self._filhos[i])

    def contestar(self, chave, ator):
        if ator not in self._ativas:
            raise PermissionError(ator)
        if self.ficha(chave).estado == "ativa":
            self._mudar(chave, "contestada", ator)

    def esquecer(self, chave, ator):
        if ator != self._guardiao:
            raise PermissionError(ator)
        self._mudar(chave, "esquecida", ator)

    def desativar(self, autoridade, ator):
        if ator != self._guardiao:
            raise PermissionError(ator)
        if autoridade in self._ativas:
            self._ativas.remove(autoridade)
            self._evento("desativada", autoridade, ator)

    def tocar(self, chave, cena, tentativa, corpo=None):
        """Ação fixa de zoom. Apenas o ID passa da recuperação para a execução."""
        def permitido():
            dados = self.recuperar(chave)
            if dados is not None and dados.get("consequencia") == "zoom":
                return True
            r = self._registros.get(chave)
            motivo = "por_revogacao" if r and r.estado == "revogada" else "sem_permissao"
            self._evento("efeito_abortado_" + motivo, chave, "ciclo")
            return False

        if not permitido():
            return {"resultado": "bloqueado", "eventos": []}
        licao = {"id": chave, "fonte": "contrato-sintetico", "autorizada": True,
                 "consequencia": "zoom"}
        return run_cycle(target=(0.25, 0), region_radius=0.02, scene=cena,
                         lesson=licao, authorized=True, idempotency_key=tentativa,
                         body=corpo, before_effect=permitido)
