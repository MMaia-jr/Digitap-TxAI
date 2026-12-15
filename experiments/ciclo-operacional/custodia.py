"""Extensão local de pesquisa. Papéis e relógio sintéticos, sem autenticação."""
from dataclasses import dataclass, replace
from memoria_autorizada import Memoria


@dataclass(frozen=True)
class Custodia:
    custodiante: str
    resposta_ao_uso_indevido: str
    aceita: bool = False


class MemoriaComCustodia(Memoria):
    """Custódia é condição adicional de uso, nunca fonte de permissão."""

    def __init__(self, relogio, ativas, guardiao, elegiveis):
        super().__init__(relogio, ativas, guardiao)
        self._elegiveis = frozenset(elegiveis)
        self._custodias = {}

    def indicar(self, chave, ator, custodiante, resposta_ao_uso_indevido):
        if ator != self._guardiao or custodiante not in self._elegiveis or not custodiante.strip():
            raise PermissionError("indicação inválida")
        if resposta_ao_uso_indevido != "revisao_humana":
            raise ValueError("única resposta experimental permitida: revisao_humana")
        if self.ficha(chave).estado != "ativa" or chave in self._custodias:
            raise PermissionError("registro indisponível ou já atribuído")
        self._custodias[chave] = Custodia(custodiante, resposta_ao_uso_indevido)
        self._evento("indicacao", chave, ator)

    def _responsavel(self, chave, ator):
        c = self._custodias.get(chave)
        if not c or c.custodiante != ator:
            raise PermissionError("sem indicação")
        return c

    def aceitar(self, chave, ator):
        c = self._responsavel(chave, ator)
        if c.aceita or not super()._vigente(chave):
            raise PermissionError("aceite indisponível")
        self._custodias[chave] = replace(c, aceita=True)
        self._evento("aceite", chave, ator)

    def devolver(self, chave, ator):
        self._responsavel(chave, ator)
        del self._custodias[chave]
        self._evento("devolucao", chave, ator)

    def sinalizar(self, chave, ator):
        c = self._responsavel(chave, ator)
        if not c.aceita or self.ficha(chave).estado != "ativa":
            raise PermissionError("sinalização indisponível")
        self._mudar(chave, "contestada", ator)
        self._evento(c.resposta_ao_uso_indevido, chave, ator)

    def _vigente(self, chave):
        if not super()._vigente(chave):
            return False
        fila, vistos = [chave], set()
        while fila:
            i = fila.pop()
            if i in vistos:
                continue
            vistos.add(i)
            c = self._custodias.get(i)
            if not c or not c.aceita:
                return False
            fila.extend(self.ficha(i).fontes)
        return True
