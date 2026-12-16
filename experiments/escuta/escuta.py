"""Escuta, custódia e devolução — mecanismo, não manifesto.

Protótipo sintético do TxAI (stdlib pura, sem banco, sem rede, determinístico).

Regras que o código impõe, não sugere:
- Registro sem autorização explícita com escopo NÃO entra.
- Registro sem proveniência/interesse de quem registra NÃO entra.
- Guardar gera dívida de devolução aberta automaticamente.
- Devolver exige dizer para quem, como e quando — só então a dívida fecha.
- Quem falou pode retirar: o conteúdo apaga, fica só o recibo mínimo.
- Transição de estado inválida é recusada, não corrigida em silêncio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Iterable, Optional


class RecusaDeEscuta(Exception):
    """O sistema recusa registrar. Parar é comportamento correto, não erro."""


class TransicaoInvalida(Exception):
    """Mudança de estado fora da máquina de custódia."""


class EstadoCustodia(Enum):
    REGISTRADO = "registrado"
    AUTORIZADO = "autorizado"
    DEVOLVIDO = "devolvido"
    RETIRADO = "retirado"


# registrado -> autorizado -> devolvido; retirada é direito a qualquer
# momento depois do registro, exercido por quem falou.
TRANSICOES = {
    EstadoCustodia.REGISTRADO: {EstadoCustodia.AUTORIZADO, EstadoCustodia.RETIRADO},
    EstadoCustodia.AUTORIZADO: {EstadoCustodia.DEVOLVIDO, EstadoCustodia.RETIRADO},
    EstadoCustodia.DEVOLVIDO: {EstadoCustodia.RETIRADO},
    EstadoCustodia.RETIRADO: set(),
}


@dataclass(frozen=True)
class Autorizacao:
    """Autorização explícita de quem falou, com escopo declarado."""

    concedida_por: str          # quem falou (ou representação declarada)
    escopo: str                 # para quê pode ser usado, em palavras
    data: str                   # ISO, ex. "2026-12-15"

    def valida(self) -> bool:
        return bool(self.concedida_por.strip() and self.escopo.strip() and self.data.strip())


@dataclass(frozen=True)
class Proveniencia:
    """Quem registra e com que interesse. Sem isto, não entra."""

    registrado_por: str
    interesse: str              # por que está registrando, declarado
    meio: str                   # ex. "conversa presencial", "áudio autorizado"

    def valida(self) -> bool:
        return bool(self.registrado_por.strip() and self.interesse.strip() and self.meio.strip())


@dataclass
class DividaDeDevolucao:
    """Guardar sem devolver é dívida. Nasce aberta com o registro."""

    registro_id: str
    aberta: bool = True
    devolvido_para: Optional[str] = None
    devolvido_como: Optional[str] = None
    devolvido_quando: Optional[str] = None

    def fechar(self, para_quem: str, como: str, quando: str) -> None:
        if not (para_quem.strip() and como.strip() and quando.strip()):
            raise RecusaDeEscuta(
                "devolução exige para quem, como e quando — sem isso a dívida continua aberta"
            )
        if not self.aberta:
            raise TransicaoInvalida("dívida já fechada não fecha de novo")
        self.aberta = False
        self.devolvido_para = para_quem
        self.devolvido_como = como
        self.devolvido_quando = quando


@dataclass
class RegistroEscuta:
    id: str
    quem_falou: str
    territorio: str
    contexto: str
    conteudo: Optional[str]
    autorizacao: Autorizacao
    proveniencia: Proveniencia
    data: str
    estado: EstadoCustodia = EstadoCustodia.REGISTRADO
    divida: Optional[DividaDeDevolucao] = None
    recibo_retirada: Optional[dict] = None

    def _transitar(self, destino: EstadoCustodia) -> None:
        if destino not in TRANSICOES[self.estado]:
            raise TransicaoInvalida(
                f"{self.estado.value} -> {destino.value} não é transição permitida"
            )
        self.estado = destino

    def autorizar(self) -> None:
        """Confirma a autorização e libera o uso dentro do escopo."""
        if not self.autorizacao.valida():
            raise RecusaDeEscuta("autorização incompleta não autoriza nada")
        self._transitar(EstadoCustodia.AUTORIZADO)

    def devolver(self, para_quem: str, como: str, quando: str) -> None:
        """Devolve à comunidade/pessoa e fecha a dívida. Ordem importa:
        primeiro a dívida fecha com recibo, depois o estado muda."""
        if self.divida is None:
            raise TransicaoInvalida("registro sem dívida não existe neste sistema")
        # valida a transição antes de fechar a dívida
        if EstadoCustodia.DEVOLVIDO not in TRANSICOES[self.estado]:
            raise TransicaoInvalida(
                f"{self.estado.value} -> devolvido não é transição permitida"
            )
        self.divida.fechar(para_quem, como, quando)
        self._transitar(EstadoCustodia.DEVOLVIDO)

    def retirar(self, decidido_por: str, data: str) -> dict:
        """Direito de quem falou: apaga o conteúdo, preserva recibo mínimo.

        O recibo prova que existiu e foi retirado por decisão de quem
        falou — sem guardar o que foi dito."""
        if decidido_por.strip() != self.quem_falou.strip():
            raise RecusaDeEscuta(
                "só quem falou decide a retirada; o sistema não retira por conta própria"
            )
        self._transitar(EstadoCustodia.RETIRADO)
        self.conteudo = None
        self.recibo_retirada = {
            "registro_id": self.id,
            "existiu": True,
            "retirado_por_decisao_de": decidido_por,
            "data_retirada": data,
            "conteudo_apagado": True,
        }
        return self.recibo_retirada


class Custodia:
    """Coleção de registros com critério de parada na porta."""

    def __init__(self) -> None:
        self._registros: dict[str, RegistroEscuta] = {}

    def registrar(
        self,
        *,
        id: str,
        quem_falou: str,
        territorio: str,
        contexto: str,
        conteudo: str,
        autorizacao: Optional[Autorizacao],
        proveniencia: Optional[Proveniencia],
        data: str,
    ) -> RegistroEscuta:
        # Critério de parada: sem autorização ou sem proveniência, não entra.
        if autorizacao is None or not autorizacao.valida():
            raise RecusaDeEscuta(
                "sem autorização explícita com escopo, o registro não entra"
            )
        if autorizacao.concedida_por.strip() != quem_falou.strip():
            raise RecusaDeEscuta(
                "autorização tem que vir de quem falou, não de terceiro"
            )
        if proveniencia is None or not proveniencia.valida():
            raise RecusaDeEscuta(
                "sem proveniência e interesse declarados, o registro não entra"
            )
        if id in self._registros:
            raise RecusaDeEscuta(f"registro {id!r} já existe; id não se reutiliza")

        registro = RegistroEscuta(
            id=id,
            quem_falou=quem_falou,
            territorio=territorio,
            contexto=contexto,
            conteudo=conteudo,
            autorizacao=autorizacao,
            proveniencia=proveniencia,
            data=data,
            divida=DividaDeDevolucao(registro_id=id),  # nasce devendo
        )
        self._registros[id] = registro
        return registro

    def obter(self, id: str) -> RegistroEscuta:
        return self._registros[id]

    def dividas_abertas(self) -> list[DividaDeDevolucao]:
        return [
            r.divida for r in self._registros.values()
            if r.divida is not None and r.divida.aberta
            and r.estado is not EstadoCustodia.RETIRADO
        ]

    def mapa_de_ausencias(
        self,
        pessoas_esperadas: Iterable[str] = (),
        territorios_esperados: Iterable[str] = (),
    ) -> dict:
        """Quem e que território ainda não foram escutados.

        Ausência não é dado faltando: é quem o sistema ainda não ouviu,
        e precisa aparecer como dívida de escuta, não como silêncio."""
        ouvidas = {
            r.quem_falou for r in self._registros.values()
            if r.estado is not EstadoCustodia.RETIRADO
        }
        territorios_ouvidos = {
            r.territorio for r in self._registros.values()
            if r.estado is not EstadoCustodia.RETIRADO
        }
        return {
            "pessoas_nao_escutadas": sorted(set(pessoas_esperadas) - ouvidas),
            "territorios_nao_escutados": sorted(
                set(territorios_esperados) - territorios_ouvidos
            ),
        }
