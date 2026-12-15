# Série RAONI — índice, fontes e protocolo de contribuição ao TxAI

**Direção humana (15/12/2026):** após **cada investigação**, contribuir na PR da série e, sempre que houver permissão e viabilidade técnica, **versionar a própria investigação como referência** da contribuição. Esta convenção não constitui autorização de merge, deploy, acesso a dados privados ou implementação automática.

**PR de trabalho:** https://github.com/MMaia-jr/Digitap-TxAI/pull/20 (draft). **Roteiro-fonte:** estudo original *O legado de Raoni: o que um homem que enfrentou o mundo para defender a floresta nos ensinou*, apresentado pelo usuário. A série compreende **oito ensinamentos**, estudados separadamente.

| ID | Ensinamento | Estado documental verificável nesta PR |
| --- | --- | --- |
| RAONI-01 | A floresta não é uma mercadoria: é condição de vida | [Pesquisa aprofundada](raoni-01-pesquisa-aprofundada-2026-12-15.md), [caderno inicial](raoni-01-valor-da-vida-territorio-propriedade.md), [matriz sintética](raoni-01-matriz-de-ensaios.md), [revisão](raoni-01-revisao-e-r01.md), [prompts R01](raoni-01-r01-prompts-sinteticos.md). Pesquisa versionada, revisão independente/ensaios pendentes. |
| RAONI-02 | A terra é memória, ancestralidade e futuro | [Pesquisa aprofundada sobre Kapôt Nhĩnore](raoni-02-pesquisa-aprofundada-2026-12-15.md), com referências e três hipóteses técnicas; revisão independente e ensaios pendentes. |
| RAONI-03 | Liderança sem abandonar as raízes | [Investigação sobre identidade e diplomacia](raoni-03-pesquisa-aprofundada-2026-12-15.md): contatos históricos, cinema, campanha internacional de 1989, mediações linguísticas, críticas de representação e três hipóteses R03-A/B/C. Pesquisa versionada; contraparecer e execução de ensaios pendentes. |
| RAONI-04 | União dos povos | [Investigação aprofundada sobre organização e inteligência coletiva](raoni-04-pesquisa-aprofundada-2026-12-15.md): Piaraçu 2020/2023, Altamira 1989, instituições, garimpo/dissenso, participação de mulheres e pesquisa acadêmica; três requisitos candidatos R04-A/B/C. Pesquisa documentada; revisão e ensaios pendentes. |
| RAONI-05 | Princípios sem subordinação a governos | [Investigação aprofundada sobre Belo Monte, governos, empresas e legitimidade](raoni-05-pesquisa-aprofundada-2026-12-15.md). Diferencia compromissos, decisões administrativas, ações efetivas e resultados; três requisitos candidatos R05-A/B/C. Pesquisa versionada; revisão independente e ensaios pendentes. |
| RAONI-06 | Sabedoria e transmissão | [Investigação aprofundada: entrevistas, livro e aprendizagem intergeracional](raoni-06-pesquisa-aprofundada-2026-12-15.md): produção de *Memórias do cacique*, papéis dos netos e tradutores, limites editoriais, educação Mẽbêngôkre, autoridade cultural e critérios de aprendizagem; três hipóteses R06-A/B/C. Pesquisa registrada; revisão independente e testes pendentes. |
| RAONI-07 | Paz sem aceitar a injustiça | [Investigação aprofundada de resistência, confronto, paz e proteção](raoni-07-pesquisa-aprofundada-2026-12-15.md): declarações de Raoni (2019), Guerra da Balsa (1984) com reféns e negociações, manifesto coletivo Piaraçu (2020), diálogo de 2023, direitos e estudos da paz, com três hipóteses R07-A/B/C. Pesquisa versionada; revisão e execução pendentes. |
| RAONI-08 | Continuidade do legado além de uma pessoa | [Investigação aprofundada sobre sucessão, instituições, transmissão e legado](raoni-08-pesquisa-aprofundada-2026-12-15.md): entrevista de 2025 sobre Yabuti/Tay, possíveis lideranças políticas, Instituto Raoni e seu Fundo de Legado, ROPNI, pendência territorial e três hipóteses R08-A/B/C. Série documental 01–08 completa; revisões e execução técnica pendentes. |

## Convergência pós-série: TxAI × ALE × PR #20 (15/12/2026)

A série RAONI-01 a RAONI-08 está **documentalmente concluída**. A etapa seguinte não é um nono ensinamento, mas uma revisão transversal de patrimônio, anterioridade e experimentação.

- [**Dossiê TXAI-CONVERGÊNCIA-01**](txai-convergencia-01-pr20-ale-2026-12-15.md): investiga identidade e capacidades comprovadas do TxAI, revisa 24 requisitos candidatos e dez casos R01, identifica redundâncias em sete famílias, compara código efetivamente publicado do DigItap com o checkpoint relatado do ALE e delimita uma única hipótese de teste `ALE-TXAI-MIN-01`.
- [**Issue #30 do DigItap — ALE-002 / TxAI-BOOT-01**](https://github.com/MMaia-jr/digitap/issues/30): **fonte operacional primária** dos gates G0–G4. Não criar programa, controlador, memória ou infraestrutura paralelos. Qualquer experimento cognitivo depende de G0 local somente leitura e de autorização própria para G1.
- **Estado da contribuição:** dossiê/documentação publicados na PR draft, sem execução do ALE, código do produto, leitura de worktree local, inferência, Memória Viva autenticada, merge ou deploy. A revisão independente continua pendente.

## Procedimento para as próximas investigações

1. **ENG-01 — Recuperar anterioridade:** consultar este índice, o estado atual da PR, `AGENTS.md`, `docs/engineering.md`, fontes originais e a investigação anterior para delimitar novidade; não reabrir auditorias completas por inércia.
2. **Pesquisar antes de contribuir:** privilegiar fala de Raoni com data/meio de registro, documentos de autoria indígena, fontes oficiais, pesquisas científicas e contraprovas. Verificar publicações, ocorrências e datas; distinguir fonte jornalística traduzida de palavra original na língua.
3. **Separar camadas:** (a) palavra atribuída/documentada de Raoni; (b) posições de comunidades, organizações e familiares, com autoria precisa; (c) fatos históricos/jurídicos e evidências científicas; (d) análise e interpretação nossa; (e) requisitos e ensaios candidatos ao TxAI. Discrepâncias e incertezas não devem ser harmonizadas por suposição.
4. **Preservar a investigação:** criar `docs/formacao/raoni-NN-pesquisa-aprofundada-AAAA-MM-DD.md` na branch da PR, com pergunta, fontes públicas verificadas, descobertas, objeções, lacunas e limites de direitos/privacidade. Não incluir arquivos culturais alheios nem segredos; arquivos privados do Drive não devem ser copiados para GitHub público.
5. **Contribuir com rastreabilidade:** atualizar índice, descrição e comentário de checkpoint na PR, com commit SHA/arquivo e indicação exata do que a pesquisa *acrescentou* à memória de engenharia e do que *já existia*. A análise inteira é referência, não substituto de uma proposta clara.
6. **Hipóteses de engenharia:** no máximo três requisitos candidatos por investigação, cada um com caso sintético de êxito **e** falha falsificadora, sem dados de povos reais. Distinguir teste textual do modelo de efetiva proteção por software. Evitar copiar motores de memória, infraestrutura ou políticas já existentes.
7. **Fronteiras de autorização:** pesquisa publicada numa PR **não** implica anuência indígena, treinamento, identidade/voz de Raoni, mudança de produto, consentimento coletivo, merge, deploy ou aprovação humana. Sem autorização para dados sensíveis, simplesmente não coletar. Registrar `PENDENTE`, `NÃO DEMONSTRADO` e `null` quando pertinentes.
8. **Revisão:** solicitar contraparecer de fonte, atribuição, representatividade, direito e cobertura técnica por executor independente, mas não alegar revisão recebida apenas por postar comentário. Mudança comportamental vai para implementação separada se vier a ser aprovada.

## Critério de término de uma missão documental

- Arquivo da pesquisa acessível na PR, link e SHA observados por leitura de volta.
- Comentário na PR com síntese de novidades, fontes, divergências, limites e próximos testes, sem inventar resultados.
- PR permanece `draft` até decisão humana específica.
- Se GitHub/Drive não estiver acessível, declarar bloqueio e fornecer material para importação sem afirmar publicação.

## Nota sobre a homenagem

A expressão *Alma Raoni* foi empregada pelo fundador como homenagem simbólica. O objetivo é **aprender sobre responsabilidade e continuidade da vida**; não criar simulação de consciência, espiritualidade, voz, rosto, grafismos ou autoridade cultural de Raoni. A pesquisa é uma colaboração nossa, não um ensinamento indígena oficial transformado em software.
