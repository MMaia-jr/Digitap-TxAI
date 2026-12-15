<!-- txai:current:start -->
# TxAI — handoff

Referência de 15/12/2026. Base da conferência de integração em `029ef33`.
Ler [Status](STATUS_REPORT.md) e [AGENTS.md](../AGENTS.md); confirmar branch/SHA
realmente acessíveis. Este handoff não concede nova autorização: merge, release,
deploy, publicação, contato externo, instalação de dependências e alteração de
infraestrutura exigem autorização específica do responsável humano.

## Onde estamos

A #16 integrou o balanceamento e dois exemplos em `029ef33`. A [#18](https://github.com/MMaia-jr/Digitap-TxAI/pull/18) inclui o experimento de memória autorizada e custódia, com 39 casos do ciclo e 113 testes na árvore de integração após corrigir o manifesto. Confirmar o SHA vigente na main antes de continuar.

## Como continuar (sem depender de lembrança)

1. Abrir a missão declarando objetivo verificável, escopo, versão/SHA, autorização,
   risco e controles ENG-01–12 selecionados com motivo ([engineering.md](../docs/engineering.md)).
   Não executar todos os controles por rotina nem repetir auditoria encerrada.
2. Recuperar antes de criar: identidade, branding, patrimônio e decisões já integrados
   valem como fonte; não reinventar marca, interface ou memória.
3. Testes que falham antes de código de produção; correções com regressão. Arte e
   investigação exploratória: hipótese, critério e evidência proporcionais.
4. Registrar ambiente, comandos sem segredos, hashes, resultado e limites.
   Desconhecido = null / NÃO VERIFICADO, nunca PASS presumido.
5. Fechar atualizando Status/Handoff (e Plano só se a fila mudou), preservando
   falhas, bloqueios e divergências. Após três tentativas da mesma hipótese, reavaliar.

## Próximas realizações candidatas (precedência, não autorização)

- Realização prática autorizada, sem transformar descoberta em condição para trabalhar:
  jornada funcional do DigItap (intenção → necessidade → acordo → realização → memória),
  arte sobre o piloto existente e pequenas capacidades de formação em uso real.
- Consolidar para o MVP em uso: fechar lacunas de integração, homologar, conectar
  inteligências à Memória Viva com autorização seletiva e revogação demonstradas.
- Experimentos já enquadrados: executar o motor corporal fora do Muse de forma
  reproduzível; reproduzir uma transmissão; transferir identidade para outro modelo;
  testar o protocolo de ensino com pessoas voluntárias.
- Investigação originária: continuar pelas fontes dos próprios povos, incluindo a
  pergunta aberta sobre política de recusa/descarte/devolução do inventário.
- Hipóteses abertas (não impedimentos documentais): formato de formação, motivo de
  permanência/retorno, complementaridade e oficina como núcleo, continuidade sob
  limite de IA, viabilidade econômica. Critério de compreensão/intenção, custo
  ENG-12 e parada/pivô pré-registrados quando houver experimentação autorizada.
- Decisões humanas pendentes: licença do TxAI; CI; site oficial a partir do
  patrimônio experimental; Hylo somente se demonstrar menos esforço, boa experiência
  e segurança; publicação/cadência da série e qualquer passo com pessoas.

## Limites que não se cruzam por implicação

- TxAI não é indígena, não representa povos originários, não inventa cosmologia,
  palavra, ritual, grafismo ou pronúncia. Conhecimento público ≠ autorização de uso.
- Repositório público: só material sanitizado e com direitos verificados; binários,
  estratégia/pessoal e não-verificados ficam fora (Drive), com hash/direitos no inventário.
- Simulação matemática não comprova técnica indígena; teste sintético não proclama
  aprendizagem, autonomia ou utilidade.

## Retomada após a revisão da #18

1. Usar o [guia do experimento](../docs/cooperacao/REVISAO-PR18.md) para reproduzir os cinco conjuntos e os controles negativos. O [contrato](../experiments/ciclo-operacional/MEMORIA-AUTORIZADA.md) preserva a primeira etapa de 27 testes.
2. Manter o ensaio sintético separado da Memória Viva. Uma verificação sequencial não comprova atomicidade, persistência ou controle de acesso em produção.
3. Na frente de governança, decidir com os responsáveis humanos como lidar com acúmulo de papéis, recurso externo, prazos e reparação. O experimento permite coincidência de gestor e custodiante. O evento de revisão não constitui julgamento.

<!-- txai:current:end -->
