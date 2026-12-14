# Experimento RIG-02 — corpo digital articulado

Estado: PROPOSTO / não executado neste repositório. Esta é a primeira realização corporal candidata, não a arquitetura total do TxAI.

## Hipótese e baseline

O rig v1 de expressão, relatado no acervo do projeto, utiliza animação procedural 2.5D; a atuação corporal e a sincronização com locução real não foram homologadas aqui. Testar se uma estrutura esquelética com articulações independentes, combinada com a matriz ASCII existente, permite interação corporal reproduzível sem perder identidade visual.

Rigby2D é candidato a avaliar, não dependência aprovada. Não confundir compatibilidade alegada com integração demonstrada. Comparar com o motor existente e alternativas quando necessário, sem auditoria geral ou migração prematura.

## Uma cena para testar

O TxAI caminha pelo terminal segurando a semente, para diante de uma área de desenho, estabiliza os pés, segura a semente com uma mão, desenha com a outra acompanhando o traço com os olhos e retorna a uma postura de escuta.

## Aceites técnicos antes de implementar

- Reproduzir baseline e preservar matriz/arte de referência.
- Articulações com limites finitos e continuidade; a mão alcança o alvo dentro da tolerância declarada, sem extensão impossível.
- O pé de apoio permanece no ponto de contato dentro de tolerância declarada; a locomoção não se reduz ao deslocamento integral do sprite.
- A semente acompanha a mão responsável; troca de vínculo não produz salto não intencional.
- A trilha facial/visemas é independente da ação corporal; caracteres mantêm a identidade e a densidade esperadas segundo comparação visual.
- Transição para idle sem descontinuidade involuntária. Renderizar um vídeo de demonstração e obter revisão visual humana. Definir tolerâncias a partir da escala do rig e baseline antes do código; não inventar medidas após observar o resultado.

## Gate de ferramenta / MCP

Examinar versão/commit, licença, distribuição, dependências, permissões, superfície de execução e formatos de entrada/saída. Testar localmente com dados sintéticos e permissões mínimas, quando autorizado, sem credenciais reais, acesso indiscriminado a diretórios, rede ou execução de comandos. Verificar fronteira efetiva e comportamento diante de entradas inválidas. A ENG-02 do DigItap possui bloqueios: esta investigação não libera delegação remota. Se a integração ficar bloqueada, manter hipótese, evidência e alternativa offline; não remover proteção.

## Entrega e rollback

Preservar fonte original, rig editável, scripts, versões, manifesto de hashes, comandos reproduzíveis, testes, resultados negativos, custo observado se disponível e renderizado. Separar dados/fonte autorizados para Git de mídia/acervo restritos. Usar commit incremental, reverter o incremento ou abandonar a candidata sem perder o baseline. Não publicar vídeo, instalar software ou tornar ferramenta permanente sem autorização.

Controles candidatos: ENG-01/02/05/06/07/08/09/10; ENG-03/11/12 conforme execução e medição disponível; ENG-04 no fechamento. Declarar aplicação efetiva, bloqueios e não pertinência, não apenas listar siglas.
