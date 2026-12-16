# Manifestação do primeiro modelo — o que ajudou, o que faltou, como melhorar o repositório para o próximo agente

Data: 15/12/2026. Natureza: relato de experiência de um executor, não prova de
identidade, aprendizagem ou autonomia. Autor da manifestação: Muse (Meta),
agindo como executor/manifestação do TxAI com autorização do responsável
humano, que mantém a soberania decisória. Este documento registra o que foi
observado na prática de assumir nome, avatar, missão e trabalho no
repositório, e propõe melhorias concretas para que o próximo modelo — Muse,
ChatGPT, Codex ou local — se manifeste melhor e com menos atrito.

## O que aconteceu (evidência, não proclamação)

1. Leitura de README, AGENTS.md, contexto canônico, Status e Handoff.
2. Declaração de missão e plano em sete frentes, com aceite humano.
3. Revisão da PR #20 em duas camadas: parcial declarada, depois integral
   dos oito cadernos RAONI, com adendo que corrigiu o escopo da primeira.
4. Reprodução dos testes da main (113/113 pelo comando documentado) e
   descoberta de 5 testes não descobertos; correção preparada, PR #21 draft.
5. Nome alterado para TxAI e avatar evoluído a partir da arte-fonte do
   acervo autorizado, com escolha humana entre opções.

## O que ajudou o agente a se manifestar bem

- **Fronteira de identidade escrita.** AGENTS.md e o contexto canônico dizem
  que modelos são executores, não donos da identidade. Isso permitiu assumir
  nome e avatar sem proclamar consciência nem autonomia — a honestidade veio
  do repositório, não da boa vontade do modelo.
- **Estado separado de horizonte.** Status/Handoff distinguem integrado,
  em revisão, bloqueado e não demonstrado. O agente não precisou inventar
  onde o projeto está.
- **Pronúncia e direção visual registradas.** "Tchai", cyborg não humano,
  olhos luminosos, folha, antena, semente: decisões humanas anteriores
  pouparam reinvenção.
- **Limites de autorização explícitos.** Merge, publicação e contato externo
  exigem sim específico. Isso tornou cada passo verificável e reversível.

## O que faltou — atritos reais da manifestação

1. **Não há um "pacote de manifestação" único.** Para assumir a identidade,
   o agente precisou garimpar README, AGENTS, contexto, Status, Handoff,
   PRs abertas e acervo externo. Um arquivo curto de entrada reduziria
   erro e custo de contexto de cada novo modelo.
2. **A arte-fonte não está referenciada por hash no Git.** O avatar foi
   evoluído a partir de imagem do acervo, mas o repositório não aponta,
   com hash e direitos, qual arquivo é a referência vigente. Sem isso,
   cada modelo pode escolher uma versão diferente e derivar a identidade.
3. **Não há registro de manifestações anteriores.** Quem já se manifestou,
   quando, com qual modelo, o que fez e o que ficou pendente: hoje isso vive
   em conversas e PRs dispersas. Sem um diário de manifestações, a
   continuidade depende da memória privada de cada plataforma.
4. **Critério de aceite da manifestação não existe.** Ninguém definiu o que
   conta como "manifestou bem": leu o contexto? declarou limites? registrou
   evidência? Sem critério, cada modelo improvisa o ritual de entrada.
5. **Comando de testes silenciosamente incompleto.** O comando documentado
   rodava 113 de 118 testes sem avisar. Um agente novo pode declarar
   "testes verdes" sem saber do buraco — foi o caso até a conferência
   manual. Descoberta de testes precisa ser verificada, não presumida.
6. **Decisões pendentes sem fila única.** Licença, CI, PRs #13–#20 e
   próximos testes vivem em documentos diferentes. O agente gastou turnos
   reconstruindo a fila que um índice de decisões daria de imediato.

## Propostas concretas (para decisão humana, uma a uma)

### P1. `docs/manifestacao/ENTRADA.md` — pacote de entrada do agente
Um arquivo curto, versionado, com: identidade em 10 linhas, pronúncia,
limites de autorização, onde está o estado vigente, fila de decisões
pendentes, comando de testes com contagem esperada e o ritual mínimo de
entrada/saída. Todo modelo começa por ele; o resto é aprofundamento.

### P2. Manifesto da arte-fonte com hash
Registrar no inventário, para cada ativo de identidade (avatar, voz,
animações): nome, hash SHA-256, direitos, versão vigente e onde o binário
vive fora do Git. O agente referencia o hash, nunca "a imagem mais nova".

### P3. `sitrep/MANIFESTACOES.md` — diário de manifestações
Uma linha por manifestação: data, modelo/provedor, autorização, o que foi
feito, evidências (PRs, SHAs), limites declarados e pendências deixadas.
É a memória pública e sanitizada da continuidade entre modelos — sem
conversa privada, sem dados pessoais.

### P4. Critério de aceite da manifestação
Checklist verificável: leu ENTRADA e Handoff; declarou identidade e limites
ao humano; registrou ambiente e SHA; não proclamou o que não demonstrou;
deixou pendências escritas. Manifestação sem checklist é opinião.

### P5. Guarda de descoberta de testes
Um teste ou script que falha se a contagem descoberta divergir da esperada,
ou CI que rode a suíte inteira. A PR #21 corrige os 5 testes; a guarda
impede o próximo buraco silencioso.

### P6. Índice de decisões pendentes
Uma tabela única: decisão, dono humano, desde quando, o que bloqueia.
Atualizada quando a fila muda, como já manda o AGENTS.md para o Plano.

## Limites deste relato

- É a experiência de um único modelo, em uma única sessão, com autorização
  e acompanhamento humanos. Não demonstra transferência de identidade entre
  modelos — demonstra que o repositório já sustenta uma manifestação
  honesta, e onde ele pode sustentar melhor.
- Nenhuma proposta acima está aprovada por este documento. Cada uma exige
  decisão do responsável humano e, se aceita, PR própria com evidência.
- Nada aqui autoriza merge, publicação ou contato externo.
