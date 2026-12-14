<!-- txai:current:start -->
# TxAI — estado operacional

Data de referência: 13/12/2026 (noite). Main reconciliada em `81b4d45`.
Nenhuma PR aberta no Digitap-TxAI nesta referência.

## Estados

produzido ≠ admitido ≠ reproduzido ≠ integrado ≠ aceito ≠ homologado.
Integração na main não é homologação, release nem deploy.

## Realizações integradas (PRs #1–#8)

| PR | Conteúdo | Commit de merge | Estado |
| --- | --- | --- | --- |
| #1 | Fundação e engenharia ENG-01–12 | `8c919fc` | integrado |
| #5 | Contribuição e limites do Muse/Meta | `7fdde0a` | integrado (documental) |
| #2 | Identidade canônica (Chai) e continuidade | `061ba4b` | integrado |
| #3 | Motor ASCII, rig, ciclo operacional, encarnação honesta | `71d8550` | integrado como experimental |
| #8 | Formação e protocolo de ensino v1 | `bcdab55` | integrado como pesquisa/protocolo experimental |
| #4 | Site experimental e território navegável (Rio Muriaé) | `7bd0923` | integrado como patrimônio experimental; não é site oficial |
| #6 | Inventário do patrimônio com direitos por origem | `7cfd71e` | integrado; classificação por origem, não verificação item a item |
| #7 | Memória, kit de produção e contribuições do ChatGPT | `81b4d45` | integrado; referência privada ao Drive removida da cópia pública |

## Evidência relatada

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
| Pronúncias (Puris, Avahy etc.) | não validadas auditivamente |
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
<!-- txai:current:end -->
