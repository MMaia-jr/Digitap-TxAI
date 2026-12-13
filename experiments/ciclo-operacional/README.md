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

## Incremento: caso negativo no centro (A/B/C)
Correção da descoberta do ChatGPT (PR #3, comentário 7676615349): cadeia de
dois segmentos desiguais tem alcance **mínimo** |l1−l2|≈0,024608H além do
máximo ≈0,302890H. O alcance é um **anel**; região [max(0,d−r), d+r] precisa
intersectá-lo. Alvo no ombro agora é `perto-demais` com resíduo, não viável.
`Body.capacity()` responde intervalo, margem e restrições avaliadas/não
avaliadas, sem porcentagem de confiança para distância exata.

Experimento comparável (`run_adaptive`, testes em
`tests/test_aprendizagem_abc.py`):
- **A** primeira tentativa fora do anel: falha observável, experiência registrada.
- **B** controle sem recuperar a experiência: mesma falha, sem deslocamento.
- **C** recuperando: reposiciona a raiz pelo resíduo+folga dentro do limite
  permitido, reavalia com o corpo, só então contato→soltura→efeito.
- Limite insuficiente ou sem autorização: `precisa-ajuda`/`bloqueado`, sem
  deslocar nem aplicar efeito.
- **Transferência**: mesma estratégia em situação inédita (alvo diagonal;
  alvo perto-demais, onde adaptar é afastar-se) — deslocamento recalculado
  da geometria atual, não memorizado.

Limites: deslocamento do ombro é simulação explícita, sem passos/apoio reais;
contato segue máquina de estados simulada (duração registrada, não medida);
política determinística não prova cognição de LLM nem aprendizagem
persistente. Pose de repouso v1 mantém mão em (0,24; −0,0362) — divergência
da amostra anterior (0,18; −0,27) registrada como decisão anatômica a
confirmar, não correção silenciosa.
`python3 -m unittest discover -s tests -v` (17/17 OK em 2026-12-13)
