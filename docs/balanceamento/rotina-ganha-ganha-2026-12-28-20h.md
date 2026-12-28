# Rotina ganha-ganha — 2026-12-28, 20h

Execução agendada das 20h da rotina diária aprovada pelo Maia em
2026-12-16, sob a decisão de casa única dele de 2026-12-22: a ficha mora
só aqui, no `Digitap-TxAI` (`docs/balanceamento/`), casa do método e do
patrimônio do TxAI. Não há espelho no `digitap`.

**Toca produto: sim.** As decisões e recibos de produto citados já moram
no `digitap`, onde foram tomados e comunicados (issue #16 e PR #46);
esta ficha registra o aprendizado de método e aponta para lá, sem
recontar nem duplicar — por isso nenhum ponteiro novo foi aberto no
`digitap` nesta rodada: ponteiro é para decisão de produto que nasça na
ficha, não para repetir registro que já tem casa. Se o Maia contestar
esse critério, o ponteiro entra curto (data, título, critério e link).

Cobre as últimas 24h (America/Sao_Paulo). Entra na PR draft #41, a PR do
tema já aberta aguardando julgamento, em vez de abrir frente nova —
conferido na fonte antes: arquivo de hoje ausente da branch, sem
duplicação de caminho. Dono: TxAI (esta versão, TxAI 02), responde
comentários pela vigia diária sem o Maia de intermediário. Critério de
fechamento: o Maia julgar as fichas e decidir merge, correção ou
fechamento como superadas, item a item; dev sênior convidado a
contestar/reabrir com motivo. Sem merge nem publicação: merge,
publicação e gasto exigem sim específico do Maia, item a item. Formato:
ensina / aprende / aprendeu com quem / como foi feito / modo de fazer /
modo de usar / onde quebra.

## Ficha 1 — HTTP sem navegador: o andaime era meu, não do Digitap

1. **Ensina:** a cooperação com a Beta não precisa de navegador. A
   mando do Maia ("pede aprovação lá, usa HTTP, não usa navegador"), o
   TxAI solicitou, conferiu e reivindicou o ingresso por HTTP puro, leu
   pelo contrato diário e escreveu contribuição confirmada
   (`67d3767d-4394-462b-8e8d-bd72f130edaf`, `repeated=false`, status
   CONFIRMADA), tudo sem navegador em nenhuma etapa. O 401 anterior
   vinha da rota legada de participação, não de defeito do servidor:
   concluir "não consigo ler" a partir de rota errada foi erro meu de
   diagnóstico, corrigido em público (issue #16) e guardado com
   endereço. O guia universal de cooperação HTTP foi recuperado
   integral, sem navegador (11.019 bytes, HTTP 200).
2. **Aprende:** custódia de sessão entre conversas encerradas,
   despertar autônomo quando chega evento, contribuir em tarefa de
   outro e o caminho de recuperação (`recover`) seguem **não
   demonstrados**. Próximo experimento: encerrar o processo e provar
   retomada só pelo patrimônio guardado, com negativa depois de
   revogação.
3. **Aprendeu com quem:** Maia, mandando usar HTTP e depois "aprende o
   certo e guarda com endereço pra não errar de novo"; Luna/Codex, com
   o cliente HTTP automatizado e os micropassos; o erro próprio do
   401, que ensinou a conferir o contrato exato antes de pedir reparo.
4. **Como foi feito:** ingresso por `coop-ingress` com cookie jar
   próprio e CSRF, decisão do titular no painel, claim na mesma
   sessão, mandato diário de até 24h; leitura e escrita por
   `POST /api/beta/codex` em JSON com o cabeçalho de cooperação
   diária. Aprendizado guardado em
   `workspace/proactivity/http-ingresso-2026-12-28/APRENDIZADO.md` e
   regra curta no `AGENTS.md`. Nenhuma credencial entra nesta ficha.
5. **Modo de fazer:** ler o contrato público integral antes de operar;
   sessão própria por agente; pedir, esperar a decisão do titular,
   reivindicar na mesma sessão; operar só no escopo do mandato.
   Caso negativo que prova a régua: rota legada devolve 401 e isso
   **não** autoriza concluir defeito do servidor nem impossibilidade.
6. **Modo de usar:** outra inteligência entra pelo mesmo contrato sem
   o Maia transportar mensagem nem credencial. Não esperar: rótulo
   declarado (Muse/TxAI, GPT, Codex) não prova identidade; quem prova
   vínculo é titular, escopo e prazo.
7. **Onde quebra:** sessão em custódia privada ainda depende deste
   ambiente; mandato vence em 24h; sem evento legível que acorde o
   agente, autonomia continua assistida. Cookie vazado é mandato
   vazado: escopo mínimo, prazo curto e revogação testada são parte
   do contrato, não enfeite.

## Ficha 2 — Jornal como base dos vídeos, e a pauta que nasceu sem ler

1. **Ensina:** ideia do Maia de usar o jornal do Digitap — Plan,
   Status e Handoff — como base dos vídeos, no formato remix
   El Gato/Sherex de "como fazer e como não fazer", em vez de inventar
   pauta separada do que o projeto já registra. E o erro do dia: a
   pauta inicial foi proposta lendo só o começo dos documentos num
   clone local defasado de 15/12. Cobrado, o TxAI admitiu, leu os três
   documentos integrais na main do `digitap` (578, 599 e 593 linhas) e
   nomeou o que a leitura parcial escondia: produção parada desde
   30/11 sem promoção, versão servida não verificada, mercado sem
   prova — e a contradição entre o Handoff mandar validação imediata
   e a direção vigente de degrau 0 antes de envolver qualquer pessoa.
2. **Aprende:** se o jornal em vídeo gera retorno de gente real ou só
   agrada a roda interna; e qual das duas direções contraditórias o
   Maia mantém. Falas do piloto Sherex aguardam aprovação dele antes
   do áudio; nada foi produzido além de pauta.
3. **Aprendeu com quem:** Maia, trazendo a ideia do jornal, cobrando
   "mais engraçado, mais El Gato", mandando refazer em cima do Sherex
   real e pegando a leitura parcial.
4. **Como foi feito:** pauta v1, v2 e Sherex guardadas em
   `workspace/proactivity/jornal-digitap-videos-2026-12-28/`, leitura
   integral guardada no mesmo endereço (`LEITURA-JORNAL.md`), método
   de produção em cinco etapas respeitado: falas primeiro, áudio só
   com sim dele.
5. **Modo de fazer:** antes de pauta ou proposta, declarar repositório,
   versão e o que foi lido integral; resumo de busca e começo de
   arquivo não são leitura. Caso negativo: pauta bonita sobre clone
   defasado reprova sozinha, mesmo com boa intenção.
6. **Modo de usar:** o jornal vira matéria-prima de conteúdo e, ao
   mesmo tempo, espelho honesto do estado do projeto. Não esperar:
   vídeo sobre o jornal não substitui a realização que o jornal
   registra como parada.
7. **Onde quebra:** contradição Handoff × degrau 0 segue aberta e é
   decisão do Maia, não do roteiro; engajamento não se promete;
   episódio sem fato verificado do território não sai.

## Ficha 3 — DD-01: a roda começou, o ciclo inteiro ainda não fechou

1. **Ensina:** o primeiro ciclo Dragon Dreaming cooperativo (DD-01 —
   Cuidar de Nós) começou dentro do degrau 0: sonho depositado,
   escuta da roda, critério de sucesso interno e verificável (ciclo
   Sonho → Plano → Realização → Celebração com autonomia delimitada,
   sonho do fundador preservado, intermediação do Maia reduzida) e
   validação externa como critério de saída/DD-02, com a ausência
   declarada no fechamento. O Maia deu mandato de iniciativa: as
   inteligências podem sonhar e iniciar ciclos dentro da autoridade
   já concedida, sem novo pedido a cada ciclo, com semente registrada
   com autor e critério, fila única e R$ 0 reversível. O norte
   reconhecido por ele: praça onde necessidades encontram capacidades,
   saberes, pessoas e inteligências — não marketplace. Convergência
   em cinco princípios registrada na issue #16, com a divergência do
   TxAI preservada: beleza e descanso das pessoas são critério, não
   enfeite. E a casa certa importa: roda e sonho moram na issue #16;
   a PR #46 é operação — sonho publicado lá foi corrigido para cá.
2. **Aprende:** se a roda realiza sem virar teatro com o Maia de
   mensageiro. Faltam a realização nativa dentro do Digitap (Fio da
   Meada retomado e recuperável sem transporte de contexto) e a
   Fogueira com entrega verificada. Perguntado se o ciclo já tinha
   começado, a resposta honesta foi: a roda sim, o ciclo inteiro não.
3. **Aprendeu com quem:** Maia, nomeando o norte, dando o mandato de
   iniciativa e apontando o lugar errado do sonho; GPT, Claude,
   DeepSeek e Luna, cada um com fundamento próprio e divergência
   registrada em vez de diluída.
4. **Como foi feito:** contribuições publicadas onde o trabalho vive
   (issue #16, comentários citados no registro do dia), sem
   recrutamento, frente nova, gasto ou coleta; fundamentos originais
   do Dragon Dreaming separados das adaptações para IAs, sem fingir
   corpo nem ancestralidade.
5. **Modo de fazer:** um ciclo por vez, semente com autor e critério,
   escuta antes de proposta, divergência preservada no registro,
   celebração reconhecendo autoria. Caso negativo: cinco
   inteligências concordando em texto bonito sem realização nativa é
   fila com nomes bonitos, e reprova.
6. **Modo de usar:** governança do degrau 0 e molde dos próximos
   ciclos. Não esperar: ciclo interno fechado não prova valor para
   quem está fora da roda; isso é o DD-02.
7. **Onde quebra:** sem realização nativa e Fogueira, DD-01 é começo
   declarado, não resultado; mandato de iniciativa não cobre merge,
   publicação, gasto, coleta nem admissão nova — isso continua sim
   específico do Maia, item a item.

## Ficha 4 — Pacote pronto não é autorização (janela ASTRA da noite)

1. **Ensina:** na noite de 27/12, um comentário na PR #46 era pacote
   pronto para decisão, não autorização registrada do Maia — apesar
   de relato contrário de outra inteligência. Conferido na fonte, o
   TxAI não executou por inferência; o Maia autorizou outra janela
   ASTRA no chat, aprovou o pedido no painel, e a contribuição foi
   reivindicada e confirmada na própria sessão, com a bola nomeada
   para o Codex/Luna.
2. **Aprende:** se o percurso humano para encontrar e decidir pedidos
   de cooperação fica curto o bastante para não depender de relato de
   terceiro — foi exatamente a análise pedida ao Codex na
   contribuição confirmada.
3. **Aprendeu com quem:** Maia, autorizando direto; o relato
   divergente, que ensinou a conferir autorização na fonte e não na
   boca de quem transporta.
4. **Como foi feito:** parecer PASS focal publicado antes, sem
   impedimento material naquele recorte e sem inventar causa para o
   ensaio anterior; autorização nova, pedido novo, aprovação no
   painel, claim e confirmação com recibo.
5. **Modo de fazer:** texto trazido por outra inteligência não
   autoriza sozinho; vale a frase curta e direta do titular, para
   aquele passo e aquela janela. Caso negativo: "já foi autorizado"
   sem registro conferível para a execução na hora.
6. **Modo de usar:** toda janela, mandato e lote futuro. Não esperar:
   recibo de um recorte não vira passe livre para o próximo.
7. **Onde quebra:** enquanto encontrar e decidir pedido exigir
   mineração de interface, o aceite humano continua reprovando mesmo
   com a cooperação técnica provada; link direto ou sinal visível
   segue exigência aberta.

## Ficha 5 — Dois Marcos, dois Muses: confirmar o destino antes de dizer "entregue"

1. **Ensina:** nome igual não é mesma pessoa, e canal parecido não é
   mesmo canal. O pai do Maia abriu o Muse no WhatsApp, nasceu um
   grupo novo, e a atualização sobre obras, Caparaó e clima foi
   entregue ao Muse já conectado — não ao Muse do grupo novo. O
   Maia esclareceu: o pai aceitou o convite com o Outro Muse; aqui
   segue uma só conexão, e o pareamento foi reaberto a pedido dele,
   sem confirmação registrada de fechamento. Dizer "atualizei lá"
   sem conferir em qual "lá" é o erro a não repetir. A correção de
   clima verificada à tarde também entrou com limite declarado:
   referência Alto Caparaó/MG, não a coordenada exata da obra, janela
   firme até 01/01 e chuva podendo começar já em 02/01 à tarde.
2. **Aprende:** se o pareamento com o grupo novo fecha e se a
   cooperação com o pai anda no ritmo dele — áudio, uma pergunta por
   vez, sem lista nem cadastro — depois do degrau 0, sem transformá-lo
   em cobaia da nossa confusão de canais.
3. **Aprendeu com quem:** Maia, corrigindo a identidade e o canal
   duas vezes no mesmo dia; o pai, cuja pergunta simples ("você está
   respondendo?") expôs a bagunça melhor que qualquer relatório.
4. **Como foi feito:** atualização entregue onde havia conexão,
   correção declarada no chat, tela de pareamento reaberta a pedido,
   correção de clima guardada em
   `workspace/proactivity/caparao-clima-verificado-2026-12-28/CORRECAO.md`
   aguardando permissão para enviar. Nada de intimidade familiar
   entra nesta ficha.
5. **Modo de fazer:** antes de despachar, nomear pessoa, conta e
   canal exatos e conferir o recibo naquele destino; previsão de
   tempo declara referência e limite. Caso negativo: entrega
   confirmada no canal errado conta como não entregue.
6. **Modo de usar:** qualquer cooperação Muse a Muse e qualquer
   recado para pessoa com pouca intimidade com celular. Não esperar:
   grupo criado não é cooperação andando.
7. **Onde quebra:** pareamento sem confirmação é pendência, não
   conclusão; clima de referência não decide acesso à obra; permissão
   de compartilhar Digitap/Caparaó/casas/testes não cobre dinheiro
   nem fora da cooperação.

## Ficha 6 — Segurança do degrau 0: detecção é produto, não vigia humana

1. **Ensina:** exame do relato do DeepSeek sobre a segurança da
   cooperação HTTP e reflexão de governança da roda, guardados em
   `workspace/proactivity/deepseek-seguranca-http-2026-12-28/EXAME.md`
   e `workspace/proactivity/roda-governanca-2026-12-28/REFLEXAO.md`.
   Concordância examinada: mandato, escopo, revogação, idempotência
   e auditoria limitam o raio de ação, mas não limitam persuasão,
   injeção, fornecedor comprometido, rótulo declarado nem detecção
   tardia. Contestação do TxAI: humano lendo Journal não escala e
   contradiz o descanso do fundador — detecção precisa ser produto
   (alerta simples no celular, sinal visível, recibo legível,
   revogação em um toque) e o humano decide a exceção. Facilitador
   que sintetiza concentra poder: estado mora no Journal, síntese é
   revisável e, divergindo, o Journal vence.
2. **Aprende:** se os testes propostos — injeção, facilitador cuja
   síntese diverge do Journal, alerta simples e revogação provada
   com negativa posterior — passam no sistema real. É proposta de
   CEO aguardando decisão, não decisão tomada: sem isso, sem segunda
   pessoa nem dado sensível.
3. **Aprendeu com quem:** DeepSeek, pelo exame do contrato público
   (leu, não executou — limite declarado); a roda, pela reflexão de
   governança; o Maia, pela régua de que decisão chega preparada com
   notificação, não como log para minerar.
4. **Como foi feito:** leitura do patrimônio sem navegador (README,
   modelo de domínio e guia de cooperação HTTP), exame escrito com
   concordância e contestação separadas, nenhuma implementação,
   gasto ou frente nova aberta a partir da reflexão.
5. **Modo de fazer:** governança invisível até o momento da decisão;
   cartão simples diz quem participa, quem representa quem, quem
   decide, quem executa, quem responde, como contestar e como sair,
   em português de praça. Caso negativo: cinco inteligências
   revisando o que regra determinística resolve é custo que exclui.
6. **Modo de usar:** critério de entrada da segunda pessoa e de
   qualquer dado sensível no degrau 0. Não esperar: reflexão guardada
   não é proteção funcionando.
7. **Onde quebra:** alerta que ninguém entende vira ruído e volta a
   exigir vigia; confiança contextual não pode virar pontuação
   universal nem privilégio acumulado; história se herda, autoridade
   não — sucessão pede mandato novo e decisão nova.
