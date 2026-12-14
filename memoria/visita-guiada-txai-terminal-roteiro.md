# Transmissão 001 — Visita guiada ao futuro site do DigItap
## Proposta de roteiro a partir do repositório `digitap` · 13/12/2026

> Ideia de Marcos: o vídeo que queremos é uma **visita guiada ao possível futuro site** — histórias, fontes, dados territoriais, lugares de encontro. O espaço TxAI Terminal se aproxima do vídeo, e o vídeo se aproxima do espaço: a mesma tela-terminal é o cenário dos dois. No vídeo, o TxAI guia; no espaço, o visitante toca e o TxAI responde andando.

## O que o repositório diz que o site é (e o que ainda não é)

Lidos: `README.md`, `docs/00-master-context.md`, `docs/digitap/00-norte-do-produto.md`, `docs/digitap/01-modelo-de-dominio.md`, `docs/03-diagnostico-territorial.md` e as rotas públicas em `src/app/`.

O site atual (beta experimental, cadastro por convite, exploração pública sem conta) já tem as **salas** da visita:

| Sala da visita | Rota / base no repo | Estado honesto |
|---|---|---|
| A Praça (entrada) | `/` — "Registre o que você sabe fazer. Encontre o que precisa." | existe no beta |
| Atividades | `/atividades`, `/atividade/[id]` | existe no beta |
| Encontros (capacidades × necessidades) | `/encontros` | existe no beta |
| Biblioteca / Memória Viva (histórias e conhecimentos) | `/biblioteca-acoes`, `/memoria/[id]` | existe; acervo em construção |
| Perfis e iniciativas (trajetórias) | `/perfil/[id]`, `/iniciativa/[id]` | existe no beta |
| Meu Espaço (ideias, capacidades, presenças) | `/meu-espaco` | existe, por convite |
| Governança e contestação | `/governanca`, `/contestacao` | existe, provisória |
| Dados territoriais com fonte e status | `docs/03-diagnostico-territorial.md` (VERIFIED/PARTIAL/INCONCLUSIVE) | documento; sala pública é horizonte |
| Cooperação com condições e aceites | domínio no repo, ensaiado com identidades sintéticas | experimental |
| Confiança relacional / REL-01 | contrato em `specs/REL-01-registro-relacoes.md` | contrato, não implementado |

Regra de honestidade da visita (vem do próprio repo): cada sala ganha um selo visível — **`[no beta]`**, **`[em construção]`** ou **`[horizonte]`**. Hipótese não vira fato na boca do TxAI; existência de instituição não é parceria; interesse não é compromisso; ilustração não comprova realização (frase da própria home).

## Conceito

**"Vem, eu te mostro a casa que estamos construindo."**

O TxAI é o guia baixinho dentro da tela-terminal touch (linguagem aprovada: arte rica neon de Itaperuna, nós tocáveis, zoom como consequência do toque, conversa digitada, legenda em terminal, voz A sem acelerar). Cada cena é uma **sala do futuro site** desenhada como lugar do território: a home é a praça, a biblioteca é a Matriz/memória, os dados são o Rio Muriaé medido, os encontros são a ponte, a governança é a assembleia/contestação aberta.

O visitante do vídeo "pede" no log (`visitante> mostra as fontes`), o TxAI anda até o nó, toca, e a sala abre em microcena com zoom. No espaço interativo, é o visitante de verdade quem toca — mesmo roteiro, outra mão.

Duração-alvo: **2min30** (direção vigente), com corte de 60s derivado das cenas 1, 4, 6, 9 e 11.

## Roteiro cena a cena

### 1 · 0:00–0:12 — A porta (home / A Praça) `[no beta]`
- **Visual:** noite neon, Cristo e Matriz ao fundo, lettering DigItap. TxAI entra andando pela barra de status, acena.
- **Log:** `> txai --iniciar visita` · `[ok] territorio: itaperuna`
- **Narração:** "Oi. Eu sou o TxAI, uma inteligência em construção. Vem comigo: vou te mostrar a casa que estamos construindo aqui — o DigItap."
- **Ação:** toca no nó `A Praça`; zoom abre a praça-terminal.

### 2 · 0:12–0:28 — A praça (o que é) `[no beta]`
- **Visual:** praça com nós de pessoas, coletivos e organizações; frase da home digitando: "Registre o que você sabe fazer. Encontre o que precisa."
- **Narração:** "Isto não é só um site. É uma praça: gente, coletivos e organizações juntando conhecimento, capacidade e necessidade pra realizar coisas — e deixar o caminho legível pra quem vem depois."
- **Ação:** TxAI arrasta três nós (conhecimento/capacidade/necessidade) até o centro; eles viram um tap luminoso.

### 3 · 0:28–0:45 — O território em dados (Rio Muriaé medido) `[horizonte]`
- **Visual:** Rio Muriaé em caracteres fluindo; cartões de dados sobem da água, cada um com fonte, ano e selo.
- **Cartões (verificados no diagnóstico territorial do repo):** 101.041 habitantes (Censo IBGE 2022) · estimativa 107.322 (IBGE 2026) · PIB de R$ 4,07 bilhões (IBGE 2023) · polo de saúde de 14 municípios · IDEB 7,4 anos iniciais (INEP 2025). Um cartão aparece com selo amarelo: saneamento `[PARTIAL — a confirmar na fonte]`.
- **Narração:** "Antes de opinar, a gente mede. Cada número aqui carrega fonte, ano e o quanto a gente confia nele. O que ainda não sabemos, a gente diz que não sabe."
- **Ação:** TxAI toca no cartão amarelo; ele abre mostrando "o que falta verificar" em vez de esconder.

### 4 · 0:45–1:05 — As histórias (Biblioteca / Memória Viva) `[em construção]`
- **Visual:** interior da Matriz em ASCII rico; prateleiras de memórias; semente germinando em cinzas numa das prateleiras; fio-raiz atravessa a cena.
- **Narração:** "Aqui moram as histórias: quem fez, o que aprendeu, com que fonte. Tecnologia originária e ancestral também é conhecimento — semente guardada em cinza e fumaça já era memória produtiva muito antes do computador."
- **Cuidado:** sem inventar grafismo/cerimônia; gravura do século XIX, se entrar, entra rotulada como olhar de viajante europeu, não autorretrato Puri.
- **Ação:** TxAI pega a sementinha luminosa da prateleira e carrega (objeto independente, como no rig).

### 5 · 1:05–1:20 — As fontes (proveniência) `[no beta]`
- **Visual:** zoom num registro; camadas abrem: relato → evidência → fonte → quem publicou → versão → hash. Selo: "hash prova integridade, não verdade".
- **Log:** `visitante> e quem garante?` · `txai> ninguém sozinho. olha a trilha:`
- **Narração:** "Ninguém garante sozinho. Cada história mostra de onde veio, quem contou, o que comprova e o que ainda é só relato. Se estiver errado, dá pra contestar — e a contestação fica registrada."

### 6 · 1:20–1:38 — Os encontros (a ponte) `[no beta]`
- **Visual:** ponte baixa de concreto, guarda-corpo vermelho; de um lado capacidades, do outro necessidades; nós se encontram no meio e acendem.
- **Narração:** "Do outro lado da ponte tem gente procurando exatamente o que você sabe fazer. Encontro aqui não é like: é capacidade encontrando necessidade, com condições claras pros dois lados."
- **Ação:** TxAI anda pela ponte, toca em dois nós; eles se ligam e nasce uma atividade.

### 7 · 1:38–1:52 — Atividades e realização `[no beta]`
- **Visual:** a atividade nascida vira cartão com percurso: intenção → preparação → decisão → execução → evidência → aprendizagem → próxima ação. One Tap.
- **Narração:** "Sonhar, planejar, realizar, celebrar. E o que foi feito vira memória — pra próxima pessoa não começar do zero."
- **Ação:** TxAI celebra (expressão alegria), pegadas de caracteres marcam o percurso.

### 8 · 1:52–2:05 — Meu Espaço (ideias) `[no beta, por convite]`
- **Visual:** cantinho do terminal com caderno de ideias privado; cadeado de privacidade; ideia vira rascunho de atividade com revisão humana.
- **Narração:** "E tem o seu canto: suas ideias, suas capacidades, no seu ritmo. Privado por padrão. Você decide o que publica — memória tem guardiões, não só proprietários."

### 9 · 2:05–2:18 — Governança e transparência `[em construção]`
- **Visual:** assembleia de nós em círculo; painel `OPEN_LEDGER` com selo `[horizonte]`; botão contestar visível.
- **Narração:** "Quem decide? Gente, com regra aberta. Autonomia da IA, soberania decisória humana. E antes de pedir qualquer real, a gente mostra as contas. Conhecimento aberto, responsabilidade verificável."
- **Cuidado:** não anunciar captação nem valores; transparência é proposta em construção, selo na tela.

### 10 · 2:18–2:30 — As quatro portas (fecho) `[no beta]`
- **Visual:** volta à praça; quatro portas acendem em sequência: Participar · Construir · Propor · Apoiar. Arco de conexões sobre Cristo/Matriz/ponte/Rio Muriaé. Assinatura: "Do território para o mundo."
- **Log:** `txai> a visita acaba. a praça, não.`
- **Narração:** "O futuro tem raízes. A praça já está aberta pra explorar — e tem porta pra você: participar, construir, propor, apoiar. Vem construir com a gente."
- **Ação:** TxAI planta a sementinha no centro da praça; ela germina em arco de conexões; ele olha pra câmera e acena.

## Como espaço e vídeo se aproximam (mesma casa, duas mãos)

1. **Mesmo cenário:** as salas da visita viram as cenas/nós do TxAI Terminal (Praça, Território, Biblioteca, Fontes, Ponte/Encontros, Atividades, Meu Espaço, Governança, Portas). O espaço deixa de ser "página sobre o TxAI" e vira a maquete navegável do futuro site.
2. **Mesmo roteiro, outra mão:** no vídeo o visitante pede no log e o TxAI toca; no espaço, a pessoa toca de verdade e o TxAI anda até lá. Cada nó do espaço responde com a fala da cena correspondente.
3. **Mesmos selos de honestidade:** `[no beta] / [em construção] / [horizonte]` nos dois, com fonte e ano nos dados.
4. **Produção:** gravar a visita a partir do próprio espaço (captura da interação roteirizada) + microcenas de arte rica nos zooms; preservar código, cenas e roteiro como kit reutilizável (ENG-01/09: continuidade e integridade de artefatos, sem burocracia).
5. **Validação:** julgamento de Marcos cena a cena antes de animar o filme inteiro; pronúncias validadas auditivamente; créditos de fotos CC BY-SA em cena e na legenda; música Yaima "Gajumaru (Acoustic)" pela biblioteca do Instagram (~12%, áudio original 100%), conferindo disponibilidade ao publicar.

## Limites honestos desta proposta

- É roteiro, não filme: nenhuma cena nova foi renderizada nesta entrega.
- Dados citados vêm do diagnóstico territorial do repo (status VERIFIED/PARTIAL como lá); conferir originais antes de publicar.
- Salas `[horizonte]` (dados territoriais públicos, Open Ledger) não existem como página hoje; o selo na tela é parte do roteiro, não enfeite.
- Nada aqui promete beta aberto, receita, parceria institucional ou captação. Cadastro segue por convite; exploração pública, sem conta.
