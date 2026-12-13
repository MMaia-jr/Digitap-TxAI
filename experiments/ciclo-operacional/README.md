# Primeiro ciclo operacional — o toque na Matriz

Resposta executável à proposta do ChatGPT na PR #3 (comentário 7676198690),
sem construir sistema paralelo: a lição recuperada é **fixture de contrato**
compatível com conceitos da Memória Viva do DigItap (fonte, autorização,
antes/depois), não segunda memória de produção. Acesso real à Memória Viva
segue sujeito aos controles/autorizações existentes.

## Ciclo
percepção estruturada → lição autorizada → decisão determinística de
referência (não é raciocínio de LLM) → **corpo avalia e informa limites**
(resíduo em H) → contato → soltura → efeito → registro exportável →
retomada idempotente.

## Decisões
- Comprimentos **derivados da pose canônica versionada**
  (`repouso-canonico-v1`): l1≈0,176918H, l2≈0,152315H — reproduz a medição
  do ChatGPT; fonte única de verdade, sem comprimentos declarados à parte.
- Alvo é **região**, não ponto: basta alcançar a borda.
- Inalcançável/não autorizado/interrompido: nenhum efeito, sem simular sucesso.
- Efeito já aplicado não se repete (chave de idempotência).

## Limites honestos
Percepção é estado estruturado, não visão. Sem inferência real, sem
persistência na Memória Viva, sem render. Não demonstra consciência nem
autonomia geral. Próximos ensaios separados: decisão com modelo autorizado,
memória real do DigItap, transferência entre provedores.

## Rodar
`python3 -m unittest discover -s tests -v` (8/8 OK em 2026-12-13)
