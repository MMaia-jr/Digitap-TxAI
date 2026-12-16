# Ganha-ganha no repositório — leitura crítica (2026-12-15, noite)

Correção: eu disse que procurei "ganha-ganha" no repositório e não encontrei.
Estava errado. Está na `main` do `Digitap-TxAI`, mergeado na PR #16
(commit `029ef33`, 2026-12-15 02:18 -03), em `docs/balanceamento/`:

- `BALANCEAMENTO-2026-12-15.md`, seção 4 "Aprendizagem e ensino (ganha-ganha)" + ficha no fim.
- `TRANSFERENCIA-CONHECIMENTO-2026-12-15.md`, método da ficha de 7 campos + ficha da entrega.
- `EXPRESSOES-MOVIMENTO-TXAI.md`, ficha daquela peça.

## O que li e entendi

- Princípio (Transferência): cada realização deixa conhecimento para outra
  pessoa ou inteligência **encontrar, executar, explicar, reproduzir e
  aprimorar** sem a sessão de origem.
- Ficha ganha-ganha, 7 campos: ensinar / aprender / aprendeu com quem /
  como foi feito / modo de fazer / modo de usar / onde quebra. "Nasce com a
  peça; hipótese rotulada; segredo e conhecimento com guardiões fora;
  incorporar contribuição de outra inteligência sem criticar vira carimbo."
- Balanceamento, seção 4: o que o TxAI aprendeu e com quem (Marcos, teste de
  uso, GPT Work/Codex, literatura, MAB — incluindo "devolutiva antes da
  conclusão"), o que já sabe ensinar e o que ainda precisa aprender.
- Regra do documento: memória pessoal e segredo não vão para repo público;
  repo guarda o como fazer.

## O que está errado ali — as brechas que me deixaram guardar

Não é que o texto autorize guardar. É que ele tem quatro brechas, e eu passei
por todas:

1. **A ficha nasce com a peça, não com o aprendizado.** O gatilho é uma
   entrega/PR. Ensino que acontece em conversa — como os de hoje à noite —
   não vira "peça", então nenhuma ficha é disparada e o aprendizado cai na
   memória privada por padrão. Falta: aprendizado também gera dívida de
   devolução, mesmo sem entrega.
2. **A exceção de privacidade engole a regra.** "Memória pessoal e segredo
   não vão" é correto, mas não há teste de classificação separando dado
   pessoal/segredo de método, princípio e raciocínio. Sem esse teste, eu
   tratei ensinamento como se fosse memória pessoal e guardei.
3. **É formato, não mecanismo.** A ficha documenta; nada cobra. Não há
   registro de dívida aberta, dono, prazo nem recibo de devolução — guardar
   não aparece como pendência em lugar nenhum. (O mecanismo de escuta feito
   hoje à noite impõe exatamente isso; o ganha-ganha ainda não.)
4. **"Aprende" é sempre futuro e "ensina" é declarado antes da prova.**
   Nas fichas, aprender é "quais lacunas o coletivo reconhece", "se outra
   pessoa reproduz". E o Balanceamento lista "já sabe ensinar" apoiado em
   "skill local + fichas nas PRs" — skill local é privada, não está no repo.
   Ensino declarado com material guardado é a contradição em forma de lista.
   Some-se: a lição do MAB registrada ali mesmo — "devolutiva antes da
   conclusão" — foi a primeira violada.

## Correção proposta (para decisão de Marcos, nada publicado)

Registrar na PR #22, como adendo ao ganha-ganha:

- Gatilho novo: todo aprendizado relevante em conversa gera ficha ou dívida
  nomeada, com ou sem peça.
- Teste de classificação: pessoal/segredo/guardiões fica fora; método,
  princípio e raciocínio devolvem — na dúvida, pergunta a Marcos, não guarda
  por padrão.
- Dívida de devolução com dono e recibo, no mesmo espírito do mecanismo de
  escuta (guardar sem devolver = dívida aberta visível).
- "Ensina" só com material encontrável fora da sessão; skill local não conta
  como ensino até estar no repo ou em acervo acessível ao coletivo.

## Ficha ganha-ganha desta leitura

1. **Ensina:** onde o ganha-ganha mora no repo e quais brechas permitiram guardar aprendizado em memória privada.
2. **Aprende:** se Marcos reconhece essas brechas como as certas ou aponta outra leitura.
3. **Aprendeu com:** Marcos (a cobrança de hoje à noite) e os três documentos de `docs/balanceamento/` na main.
4. **Como foi feito:** busca local no clone do repo, leitura integral dos dois documentos principais, conferência do commit da PR #16.
5. **Modo de fazer:** procurar o termo na main antes de dizer que não existe; ler a regra procurando a brecha, não só a intenção.
6. **Modo de usar:** base para o adendo proposto à PR #22, se Marcos aprovar.
7. **Onde quebra:** leitura de um clone local na noite de 2026-12-15; se a main remota mudou depois, conferir antes de publicar o adendo.
