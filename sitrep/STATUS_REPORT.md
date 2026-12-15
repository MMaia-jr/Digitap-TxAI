<!-- txai:current:start -->
# TxAI — estado operacional

Referência de 15/12/2026. A [PR #18](https://github.com/MMaia-jr/Digitap-TxAI/pull/18) reúne o experimento de memória e custódia. A validação considerou a main em `029ef33` e o código em `f161423`. O GitHub registra a decisão e o SHA de integração.

## Estados

produzido ≠ admitido ≠ reproduzido ≠ integrado ≠ aceito ≠ homologado.
Integração na main não é homologação, release nem deploy.

## Realizações integradas (PRs #1–#12)

| PR | Conteúdo | Commit de merge | Estado |
| --- | --- | --- | --- |
| #1 | Fundação e engenharia ENG-01–12 | `8c919fc` | integrado |
| #5 | Contribuição e limites do Muse/Meta | `7fdde0a` | integrado (documental) |
| #2 | Identidade canônica e continuidade (pronúncia corrigida depois, PR #12) | `061ba4b` | integrado |
| #3 | Motor ASCII, rig, ciclo operacional, encarnação honesta | `71d8550` | integrado como experimental |
| #8 | Formação e protocolo de ensino v1 | `bcdab55` | integrado como pesquisa/protocolo experimental |
| #4 | Site experimental e território navegável (Rio Muriaé) | `7bd0923` | integrado como patrimônio experimental; não é site oficial |
| #6 | Inventário do patrimônio com direitos por origem | `7cfd71e` | integrado; classificação por origem, não verificação item a item |
| #7 | Memória, kit de produção e contribuições do ChatGPT | `81b4d45` | integrado; referência privada ao Drive removida da cópia pública |
| #10 | Oficina prática de IA alinhada a DigItap/TxAI; inteligência cumulativa e acesso sob restrição | `5aebf4c` | integrado documentalmente; homologação operacional pendente, nada anunciado/cobrado/coletado |
| #12 | Correção de pronúncia do TxAI para “Tchai” (não “Chai”) | `2a0ef4f` | integrado; decisão humana de 14/12/2026, histórico preservado |
| #11 | Série *Nós mesmos* — podcast/vídeo, episódios, público/comunidade, críticas e encerramento editorial | `a6399e2` | integrado documentalmente; nada publicado/agendado, hipóteses de formação/comunidade abertas |
| #9 | Reconciliação deste Status/Handoff | `adf0b4c` | integração documental; não é homologação |

## Evidência histórica

- Clone público limpo da main: `python3 -m unittest discover -s tests` → **87 testes OK** (relatado no fechamento das PRs #8/#4/#6/#7 em 13/12/2026; não reexecutado nesta reconciliação documental).
- Motor executado fora do Muse a partir do clone público: experimento A/B/C/D com `memoria_acrescentou_capacidade: true` e transferência em D, nos limites determinísticos registrados na PR #3.
- Modelos matemáticos do ChatGPT (trançado/redes/cerâmica) reproduzidos: 11/11 testes, com limites encontrados (borda finita, tensão sem limite de material, volume sem fundo/retração). Simulação não comprova técnica indígena.
- Rigby2D testado isolado, somente leitura, em cópia descartável: compatibilidade básica; não é dependência definitiva.

## Bloqueios e capacidades ainda não demonstradas

| Item | Estado |
| --- | --- |
| Licença do TxAI | pendente de decisão humana |
| CI | inexistente (ausência registrada, não PASS) |
| Memória Viva conectada (leitura privada/escrita autorizada) | não demonstrada; acesso atual é ao código, não aos dados vivos |
| Transferência de identidade/aprendizagem entre modelos distintos | não demonstrada (ensaio foi no mesmo provedor) |
| Protocolo de ensino com pessoas voluntárias | não testado; sem resultado presumido |
| Render ASCII completo | depende de binários no Drive + Pillow/numpy/ffmpeg; binários fora do repo público |
| Site oficial / MVP em uso | não demonstrado; site da PR #4 é experimental |
| Hylo como base | hipótese verificada quanto a licença (Apache-2.0) e peso operacional; homologação local não demonstrada |
| Pronúncias | “Tchai” decidido por Marcos em 14/12/2026; demais termos (Puris, Avahy etc.) não validados auditivamente |
| Diálogo direto com comunidades Puris/Huni Kuin | não realizado; nenhuma permissão presumida |
| Política de recusa/descarte/devolução do inventário | pergunta aberta (contraste com o Centro de Memória do Povo Purí); inventário tem critério de entrada, descarte não definido |
| Custos por realização | null (não medidos) |

## Engenharia aplicada (ENG-01–12, proporcional)

Matriz completa em [engineering.md](../docs/engineering.md). Seleção por tipo de realização:

- **Tecnológica/código:** ENG-01 continuidade, 02 isolamento, 05 divulgação, 06 regressão, 08 revisão, 09 integridade/hashes, 10 candidata/rollback.
- **Científica:** ENG-01 proveniência, 06 falhas preservadas, 07 executor adequado, 08 revisão independente, 11 evidência de resultado; hipótese ≠ fato, resultado desfavorável preservado.
- **Originária:** ENG-04 decisão humana, 05 guardiões/autorização de circulação, 08 revisão pela palavra dos próprios povos; silêncio não é consentimento; sem apropriação de grafismo, identidade ou conhecimento restrito.
- **Artística:** ENG-04 aprovação humana, 05 direitos, 09 materiais de origem preservados, 11 julgamento visual humano (teste não substitui).
- **Transversais quando medíveis:** ENG-03 observabilidade e ENG-12 economia por realização; sem medida, null — nunca zero nem PASS inventado.

## Decisões vigentes

- Simplicidade é requisito de produto: estrutura convencional/familiar, menos textos/telas, botões que funcionam, branding na estética, complexidade no backend.
- Ensino opcional: ajudar diretamente quem quer realizar; ensinar só quem quer aprender; saber não intervir.
- Next.js do DigItap (repo separado, 16.4.5): esperar os advisories de terça 15/12/2026 antes de mexer; nenhum upgrade/merge antes disso.
- Autoridade por contribuição: quem contribui e responde pelo incremento decide junto; atos externos em nome de Marcos seguem exigindo autorização humana específica.
- Descoberta na prática: hipóteses de formação, permanência, complementaridade/comunidade e continuidade sob limite de IA seguem abertas; próximo movimento é experimentação/realização prática autorizada, com critério e custo pré-registrados, não nova rodada abstrata.
- Fechar PR consolida patrimônio; não encerra investigação, não autoriza publicação, deploy, anúncio, cobrança ou coleta.

## Experimento de memória autorizada · 15/12/2026

No ciclo sintético, passaram 8 testes do toque, 5 do A/B/C/D e 14 do contrato de memória. A verificação final impediu o zoom após revogação. Sem integração à Memória Viva ou homologação. [Contrato, origem e evidências](../experiments/ciclo-operacional/MEMORIA-AUTORIZADA.md) · base adf0b4c.

## Revisão da fila em 15/12/2026

A #16 foi integrada por squash em `029ef33`. Os cinco arquivos conferem com `4ad766d`. A revisão reproduziu os dois exemplos e testou em memória a expressão adicional “atento”. As seis expressões percorreram as 13 fases dos quatro movimentos, totalizando 78 combinações. A limpeza do documento atual não remove versões históricas.

| PR | Condição para concluir o recorte |
| --- | --- |
| #13 | Decidir se o recorte da oficina segue, precisa de correção ou deve ser arquivado. Reexecutar a suíte com o manifesto corrigido antes de integrar. |
| #14 | Preservar evidências e concluir revisão individual de referências e decisão de encerramento sem merge. |
| #15 | Registrar o resultado da exportação e da avaliação de loop e legibilidade. Separar o aceite técnico dos geradores da escolha artística do ícone. |
| #17 | Concluir revisão da minuta e de suas exclusões. A ativação das licenças é outra decisão. |
| #18 | Escopo técnico de memória e custódia. Governança segue separadamente. |

Ao concluir uma revisão, registrar evidência, decisão e SHA de integração ou motivo de fechamento. Se uma hipótese nova não alterar o aceite atual, registrar o próximo trabalho separadamente.

## Evidência da revisão técnica da #18

- GPT Work reconstruiu a árvore de integração pelos arquivos das PRs integradas e da #18, conferindo os identificadores Git de conteúdo. Python 3.12.16, sem instalações. Comando na raiz: `python3 -B -m unittest discover -s tests`.
- A main em `029ef33` reproduziu 86/87. A versão de integração antes da reconciliação atingiu 112/113, com a mesma falha em `test_itens_existem_e_hash`.
- A [correção de pronúncia da #12](https://github.com/MMaia-jr/Digitap-TxAI/pull/12) mudou o glossário e a configuração de voz. Os dois hashes antigos conferem com `5aebf4c`. Os dois arquivos atuais conferem com `2a0ef4f`. Em `b096db0`, foram atualizados somente os dois pares de tamanho e SHA-256 no manifesto. A verificação de integridade foi mantida.
- Após a correção, 113/113 testes passaram, incluindo 39 do ciclo. Os testes anteriores de inventário e transferência ainda emitem avisos de arquivos não fechados. O [guia de revisão](../docs/cooperacao/REVISAO-PR18.md) descreve as três contraprovas, reproduzidas em cópias descartáveis.
- Muse reproduziu os 27 testes anteriores à custódia. Claude revisou o código por leitura. Para a revisão final, consultar os [pareceres na PR](https://github.com/MMaia-jr/Digitap-TxAI/pull/18#issuecomment-7724913359). Solicitação de parecer não equivale a aprovação.

<!-- txai:current:end -->
