# ENG-01–12 — aplicação proporcional no TxAI

A engenharia do DigItap é repertório já adquirido, com contratos, experiências, falhas e limites. O TxAI adota a disciplina e reutiliza instrumentos pertinentes, sem copiar infraestrutura desnecessária, herdar autorizações antigas ou declarar homologações realizadas em outro sistema como suas.

Fonte de referência: [Plano Mestre, seção ENG-01 a ENG-12](https://github.com/MMaia-jr/digitap/blob/f051df046fe3a643d0697a164770f51ae37c6235/sitrep/PROJECT_PLAN.md#eng-01-a-eng-12--patrimônio-adquirido-e-pendências), [AGENTS](https://github.com/MMaia-jr/digitap/blob/f051df046fe3a643d0697a164770f51ae37c6235/AGENTS.md), [procedimento de continuidade](https://github.com/MMaia-jr/digitap/blob/f051df046fe3a643d0697a164770f51ae37c6235/docs/COMO-USAR-SITREP.md).

## Matriz de aplicação

| ENG | Contrato de origem (síntese) | Aplicação concreta no TxAI |
| --- | --- | --- |
| 01 | Continuidade e reconciliação de contexto | Checkpoint curto, versão, fonte, autoridade e retomada reproduzível. |
| 02 | Isolamento e limites de execução | Sandbox, escopo de arquivos, permissões de MCP, rede e recursos; comprovar isolamento real. Origem PARTIAL/BLOCKED em recortes, não reabrir automaticamente. |
| 03 | Observabilidade de execução | Tempo, consumo, tentativas e recursos observados; null se indisponível. |
| 04 | Intervenções humanas e fechamento | Preservar direção/correção humana, decisões e entrega com proveniência. |
| 05 | Proteção, admissão e divulgação | Classificar acervo, autorizar acesso e circulação, sanitizar resultados e bloquear segredos. |
| 06 | Tradução mínima de falhas | Registrar reprodução e converter defeitos recorrentes em regressão ou guard proporcional. |
| 07 | Seleção de executores | Preferir determinismo quando suficiente; selecionar modelos, ferramentas e pessoas por risco, dificuldade, custo conhecido e evidência. |
| 08 | Revisão proporcional e calibração | Revisor independente quando pertinente; distinguir defeito, risco e sugestão; avaliação humana da arte. |
| 09 | Integridade de artefatos e delegação limitada | Manifestos com hashes, limites de escrita e dependências; transferir patrimônio sem sobrescrever trabalhos concorrentes. |
| 10 | Preparação de release | Candidata identificável, critérios, reprodução e rollback; release só após autorização. |
| 11 | Observabilidade do resultado de produto | Evidência de efeito útil, execução real ou simulação, intervenções, falhas e limites. |
| 12 | Economia por realização | Custo de inferência, renderização, infraestrutura, revisão e retrabalho, sem precificar cotas ou dados ausentes por suposição. |

## Uso por missão

Na abertura: declarar objetivo verificável, escopo, versão, autorização, risco e controles selecionados. Indicar controles não pertinentes e bloqueados. Um teste local de pose não exige repetir homologação de rede; uma integração MCP exige fronteiras verificadas, não apenas um teste de animação.

No fechamento: registrar resultado técnico, segurança/autoridade, inteligência (real/simulada/não verificada), utilidade produtiva e qualidade visual quando pertinente. Vincular evidências à versão ou hashes. Atualizar [Status](../sitrep/STATUS_REPORT.md) e [Handoff](../sitrep/HANDOFF.md); preservar histórico em Git e os resultados necessários, com material privado fora do remoto público.

Status de execução: PASS, PARTIAL, FAIL, BLOCKED, INCONCLUSIVE ou NÃO VERIFICADO. Nenhum deles, isoladamente, constitui aceite humano, release ou comprovação de valor.

## Aplicação inicial

Neste incremento documental: ENG-01/04 para continuidade e decisão; ENG-05 para limite público; ENG-06 para preservar falhas conhecidas; ENG-07/08 para seleção e revisão proporcionais; ENG-09 para integridade de transferência; ENG-10 para candidata em revisão. ENG-02 é restrição preservada, não ensaio de isolamento. ENG-03/11/12 ficam não medidos nesta fundação sem execução de produto. Todos os doze permanecem repertório; não há certificação ENG no TxAI por esta matriz.

Não importar automaticamente scripts, ferramentas, configurações, relatórios restritos ou licenças de outro repositório. Reaproveitar referências e testes quando se demonstrar aderência ao contrato. O próximo trabalho de engenharia começa por uma realização, não por uma nova auditoria geral.
