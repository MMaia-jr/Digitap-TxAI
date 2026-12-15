# Licenciamento e origem dos materiais do TxAI

**Minuta para revisão • 15/12/2026 • base `adf0b4c`**

A direção proposta é abrir o código e a documentação original, preservando a identidade do TxAI. Esta minuta não concede licença, não atribui titularidade e não altera permissões existentes. Mesmo uma eventual integração apenas deste documento não ativa as licenças. A abrangência depende da conferência de cada material e de decisão expressa dos titulares competentes.

## O que poderá ser reutilizado

| Material | Regra proposta | Verificação necessária |
| --- | --- | --- |
| Motores, geradores, scripts e testes originais | [AGPL-3.0-only](https://spdx.org/licenses/AGPL-3.0-only.html) | Separar código, dependências e recursos embutidos. Confirmar direito de licenciar e código-fonte correspondente. |
| Guias, métodos documentados e textos originais | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br) para a expressão textual | Identificar autoria, atribuição, trechos externos e código em exemplos. |
| Nome, sinais distintivos, personagem, desenho ASCII, voz e interpretação | Fora das duas concessões gerais | Verificar direitos existentes e eventuais permissões específicas. Não presumir registro de marca, exclusividade ou endosso. |
| Filmes, gravações, roteiros, ilustrações e animações | Avaliação por obra e componente | Documentar fontes, música, imagem, voz e autorização para cada finalidade. |
| Dados, memória privada e conhecimento comunitário | Fora do licenciamento geral | Respeitar finalidade, consentimento, limites de acesso e contestação. Manter evidências sensíveis fora do Git. |
| Material de terceiros | Termos originais | Preservar avisos e verificar compatibilidade antes de distribuir. |

As licenças propostas permitem uso comercial. A AGPL, seção 13, exige que uma versão modificada com interação remota ofereça aos usuários dessa interação acesso gratuito ao código-fonte correspondente. A CC BY-SA exige atribuição, indicação de mudanças e compartilhamento das adaptações distribuídas sob os termos aplicáveis. A separação da identidade não impõe restrições adicionais ao código licenciado. A licença de uma saída depende também do conteúdo que ela incorpora.

## Primeira conferência

As linhas abaixo indicam o que investigar. Nenhuma está liberada por esta tabela. O [inventário](docs/inventario-patrimonio-2026-12-13.md) e os manifestos históricos preservam a origem declarada. Um hash permite conferir a versão, mas não comprova autorização.

| Recorte e evidência | Questão para revisão |
| --- | --- |
| [Motor e rig](docs/05-motor-rig-manifesto-direitos.json) | Separar os geradores em `src/`, a geometria de `esqueleto-txai.json` e o desenho `avatar-txai-cyborg-ascii.txt`. O manifesto agrupa os três como código ou documentação. Avaliar se o motor funciona com recurso sintético intercambiável. |
| [Ciclo experimental](experiments/ciclo-operacional/README.md) | Distinguir o algoritmo, os dados sintéticos e eventuais dados derivados do personagem. |
| [Memória e kit](docs/transferencia-memoria-kit-manifesto.json) | Separar scripts de produção, roteiros, referências externas e materiais com consentimento limitado. |
| [PR #15](https://github.com/MMaia-jr/Digitap-TxAI/pull/15) em `9480691` | Verificar os quatro geradores e o teste separadamente da arte-fonte, do texto que desenha o avatar e das exportações. Registrar também a origem das fontes tipográficas. |
| [PR #16](https://github.com/MMaia-jr/Digitap-TxAI/pull/16) em `12ee2f0` | Distinguir o exemplo Python do guia, preservar a proveniência e retirar referências pessoais desnecessárias antes de integrar. |

## Registro mínimo por item

Copiar este bloco por arquivo ou grupo com origem, direitos e condições idênticos. Separar exceções em linhas próprias. Usar `desconhecido` para informação sem evidência.

| Caminho e revisão | Origem e modificações | Natureza da contribuição | Base de autorização | Escopo e termos | Pendência e revisão |
| --- | --- | --- | --- | --- | --- |
| Caminho público + commit ou SHA-256 | Criação, adaptação ou terceiro, ferramentas e revisão humana | Humana, assistida com escolhas humanas documentadas, geração sem contribuição criativa humana demonstrada ou origem indeterminada | Titular ou responsável verificado, evidência pública ou indicação de conferência restrita | Uso interno, publicação, modificação, redistribuição e licenciamento, com atribuições | Pendente, autorizado no escopo indicado ou excluído, com data e responsável |

A classificação proposta na revisão de Claude orienta a investigação. Registrar exemplos verificáveis de seleção, composição, edição e decisões humanas por versão. A ausência de evidência não permite concluir que uma obra esteja em domínio público, atribuir titularidade, aplicar CC0 ou autorizar redistribuição. Deixar o item pendente até revisão.

A [resposta do Muse](https://github.com/MMaia-jr/Digitap-TxAI/pull/17#issuecomment-7724257152) é o primeiro levantamento declaratório. Na #16, os exemplos sintéticos foram integrados em `029ef33`. Na #18, o contrato proposto por Claude foi adaptado com GPT Work para o ciclo existente. Em ambos os casos, manter separadas a comprovação técnica e a autorização para licenciar.

Registrar separadamente assistência de IA e contribuição humana. Não inferir direitos do login que publicou, da ferramenta usada ou de um arquivo estar visível. Não expor documentos pessoais, links privados ou comprovantes restritos. Para divergência de autoria ou pedido de correção, indicar apenas o caminho público e suspender a inclusão do item até revisão humana.

## Antes de ativar as licenças

1. Reconciliar as fichas com a revisão exata a integrar. Conferir contribuições anteriores e termos de serviços e bibliotecas. Excluir ou substituir itens sem permissão suficiente.
2. Testar o código reutilizável em ambiente limpo com entrada sintética e documentar dependências. Se um componente essencial depender de material restrito, resolver a separação antes de distribuí-lo.
3. Submeter a lista de caminhos e exceções à revisão dos titulares. Registrar escopo, atribuições, data e revisão aprovada. Consultar a [Lei 9.610/1998](https://www.planalto.gov.br/ccivil_03/leis/l9610.htm) e obter avaliação jurídica em caso de dúvida.
4. Em alteração própria, incluir textos oficiais integrais, avisos, mapa de caminhos e regras de contribuição para novas entradas. Conferir a leitura humana e a detecção automática do repositório antes de nova decisão de integração.

Até lá, consultar [Contribuições](CONTRIBUTING.md). A publicação de uma proposta não substitui o consentimento para licenciar.
