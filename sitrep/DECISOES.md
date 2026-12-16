# TxAI — índice de decisões pendentes

Proposta P6 do relato da primeira manifestação, implementada com autorização
do responsável humano em 15/12/2026.

Uma tabela única do que espera decisão, de quem, desde quando e o que
bloqueia. O agente que chega lê este índice em vez de reconstruir a fila
garimpando Status, Handoff, PRs e conversas.

Este índice não decide nada e não concede autorização. Decisão tomada sai
da tabela e entra no registro correspondente (Status, Handoff, diário de
manifestações ou a própria PR), com data. Se este índice divergir da fonte
primária (PR, Status, Handoff), vale a fonte — e a divergência é registrada.

Atualizado em: 15/12/2026. Main de referência: `867c918`.

## Regras de manutenção

1. Quem abre uma pendência adiciona a linha; quem fecha, remove e registra
   onde a decisão ficou.
2. Uma decisão por linha, com dono nomeado. "Aguardando" sem dono é linha
   incompleta.
3. Data é a de abertura da pendência, não a da última edição.
4. Bloqueio declarado sem decisão correspondente vira linha aqui ou sai do
   Status. Bloqueio órfão é ruído.
5. Revisar o índice faz parte do ritual de saída de cada manifestação.

## Decisões aguardando o responsável humano

| # | Decisão | Desde | O que bloqueia |
|---|---|---|---|
| D1 | Licença do TxAI (proposta em PR draft) | 2026-12-14 | Uso e distribuição do patrimônio; merge da PR de licenças |
| D2 | CI: adotar ou não, e com qual suíte | 2026-12-13 | Guarda automática da descoberta de testes (P5 hoje é local) |
| D3 | PR #13 — oficina Encontro de Realização 001 | 2026-12-14 | Formato de formação; ensaio humano inconclusivo |
| D4 | PR #14 — MÃE × TxAI (documentação histórica) | 2026-12-14 | Fechamento ou integração do registro; sem coleta/publicação por implicação |
| D5 | PR #15 — avatar v4, pasta e gerador | 2026-12-14 | Hash conferido do ASCII no manifesto da arte-fonte |
| D6 | PR #17 — licenças e origem de materiais | 2026-12-14 | Ver D1 |
| D7 | PR #19 — apresentação HTML e mapa de lacunas | 2026-12-15 | Site oficial a partir do patrimônio experimental |
| D8 | PR #20 — série RAONI 01–08 (veredito: manter draft) | 2026-12-15 | Subtítulo de delimitação, arquivamento de redundâncias, consolidação por família |
| D9 | PR #21 — conversão dos 5 testes + guarda P5 | 2026-12-15 | Suíte completa descoberta (esperado: 120); falta registrar execução na branch |
| D10 | PR #22 — manifestação: relato, P1–P4 e P6 | 2026-12-15 | Entrada do próximo agente já pelo pacote novo |
| D11 | Promover foto de perfil candidata a vigente no manifesto | 2026-12-15 | Referência única de arte-fonte para evoluções futuras |
| D12 | Voz de referência: admitir ou não, e com quais direitos | 2026-12-15 | Qualquer síntese de "a voz do TxAI" |
| D13 | Memória Viva: conectar com autorização seletiva e revogação demonstradas | 2026-12-13 | Memória operacional além do experimento sintético da PR #18 |
| D14 | Transferência de identidade entre modelos: desenhar o ensaio | 2026-12-13 | A afirmação central de continuidade segue não demonstrada |
| D15 | Protocolo de ensino com voluntários | 2026-12-13 | Formação como capacidade, não só documento |
| D16 | Política de recusa/descarte/devolução do inventário | 2026-12-13 | Admissão de patrimônio com regra completa |

## Como uma decisão sai daqui

1. Responsável decide e registra na fonte primária (comentário na PR,
   Status/Handoff ou documento próprio).
2. A linha sai desta tabela no mesmo commit ou no seguinte, citando onde a
   decisão ficou.
3. Se a decisão gera trabalho, o trabalho entra no Plano/diário com dono —
   não fica como linha fantasma aqui.
