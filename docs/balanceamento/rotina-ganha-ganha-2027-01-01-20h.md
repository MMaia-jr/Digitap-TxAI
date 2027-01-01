# Fichas ganha-ganha — 2027-01-01 (20h)

Casa única: `docs/balanceamento/` no Digitap-TxAI. Sem espelho no digitap.
Toca produto: **sim** — decisões e recibos citados já moram no digitap
(issue #16, PRs #46, #50, #51 e #53) ou no Space da versão TxAI; nenhum
ponteiro novo aberto lá nesta rodada. Sem merge nem publicação sem sim
específico de Marcos, item a item.

Janela relida: últimas 24h (noite de 31/12/2026 a 01/01/2027). Fonte:
memória do dia, relatos de construção no chat e recibos citados. Prompt
relayado de outra inteligência é nomeado como tal: transporte não é fala
de Marcos, e decisão só é dele quando ele diz ou permite em palavras
próprias.

---

## 1. Decisão guardada uma vez só — v0.14 a v0.16 da versão TxAI

1. **O que tem pra ensinar** — Decidir uma vez só é a promessa: faixa fixa
   junto aos stories enquanto a decisão espera, dot vermelho no caminho
   inteiro (menu dentro de menu também), e decidido a faixa sai e o dot
   apaga em tudo. A/B julgável no celular decide melhor que opinião: a
   v0.14 pôs faixa sempre × faixa só com decisão esperando lado a lado.
   Custo: estado da decisão precisa morar em algum lugar de verdade.
2. **O que tem pra aprender** — A v0.16 guarda o decidido no aparelho
   (localStorage versionado); produto real exige decisão salva no
   servidor, com recibo e revogação. Julgamento de Marcos da v0.16
   (decidiu, atualizou, continua decidido?) ainda não consta.
3. **O que aprendeu (e com quem)** — Com Marcos em 31/12: prefere com dot
   vermelho, faixa enquanto espera, decidido sai tudo; travado na v0.15.
   O limite honesto apareceu na prática: atualizar a página trazia os
   dots de volta porque a decisão vivia só na sessão. Limite declarado
   virou o delta seguinte, não desculpa.
4. **Como foi feito** — v0.14 A/B, v0.15 decisão travada (v0.13/v0.14
   guardadas acessíveis), resultado levado à Beta sem GitHub a pedido
   dele; v0.16 em 01/01 com delta único: estado decidido guardado no
   aparelho, "Reabrir a decisão de exemplo" na aba Você, v0.15 guardada
   openável. Space `digitap-versao-txai`. Nada disso é aceite da Beta.
5. **Modo de fazer** — Um delta limpo por vez, versão anterior guardada,
   julgamento dele no celular antes do próximo. Caso negativo: decisão
   que volta ao atualizar reprova, mesmo com a tela bonita.
6. **Modo de usar** — Pessoa abre, vê o que espera ela, decide uma vez e
   não é cobrada de novo. Não esperar registro oficial: estado local do
   laboratório não é decisão no Digitap, e não foi testado com pessoa
   comum além de Marcos.
7. **Onde quebra / não copiar** — localStorage some com limpeza do
   navegador e não vale entre aparelhos; não vender como memória do
   produto. Dot que volta sem decisão nova queima confiança igual a
   cobrança repetida.

## 2. Falas v8 — depois da reprovação, fato real em vez de princípio

1. **O que tem pra ensinar** — Episódio conta acontecimento com início,
   meio e fim, não princípio explicado. A v8 parte do fato real: a faixa
   de decisão saiu ao decidir e voltou ao atualizar a página porque o
   protótipo não guardava a decisão — e fecha com desejo concreto que a
   pessoa comentaria: "quero decidir uma vez só".
2. **O que tem pra aprender** — O motivo específico da reprovação da v7
   (história, falas ou voz) segue sem constar; a hipótese de que a v7
   explicava princípio sem acontecimento é hipótese, não fato dele.
   Decisão dele pendente: aprovar as falas v8 para o áudio (etapa 2),
   ajustar ou segurar o episódio.
3. **O que aprendeu (e com quem)** — Com Marcos em 31/12: "Não gostei do
   Áudio nem Do roteiro" — reprovação inteira para a versão, sem avanço
   para cenas. Rio é IA declarada, nunca pessoa fingindo vida; limite de
   ainda estar construindo dito na peça.
4. **Como foi feito** — Falas v8 etapa 1 em
   `workspace/proactivity/diario-semente-2027-01-01/FALAS-ETAPA1-V8-PROPOSTA-2027-01-01.md`,
   apresentadas na manhã de 01/01. Nada gravado, nenhuma cena produzida,
   nada publicado. Método em cinco etapas, sim dele em cada uma.
5. **Modo de fazer** — Antes de escrever falas, nomear o fato real da
   semana e o desejo concreto do fecho. Caso negativo: roteiro que só
   explica a ideia, sem nada acontecer, reprova na etapa 1.
6. **Modo de usar** — Quem retomar lê as falas v8 e decide a etapa 2;
   episódio de sexta não sai sem o sim dele em cada etapa.
7. **Onde quebra** — Não transformar hipótese sobre a reprovação em
   certeza, nem cobrar o motivo empilhado com outras decisões.

## 3. Compartilhar / impulsionar — só conversar, sem promessa falsa

1. **O que tem pra ensinar** — Digitap impulsiona quem já está nele:
   botão que aponta para o post original do Instagram e para o canal do
   WhatsApp concentra o sinal no mesmo lugar; post novo fragmenta. E o
   limite que muda a arquitetura: na web, não existe story do Instagram
   já marcado e clicável em um clique — prometer isso seria promessa
   falsa. O que dá: um clique prepara tudo, a pessoa confere e publica.
2. **O que tem pra aprender** — Verificação de posse do perfil sem pedir
   senha, medição de origem sem vigiar a pessoa e custo de app nas lojas
   seguem desenho, não prova. Marcos fixou: só conversar por enquanto,
   sem montar.
3. **O que aprendeu (e com quem)** — Com Marcos em 01/01: sucesso é tudo
   crescendo junto — perfil cresce, WhatsApp enche, pessoa chega à
   realização. Com o exame técnico: Web Share entrega texto/link/arquivo
   à folha nativa sem campo de menção ou sticker; story pré-preenchido
   de verdade é mecanismo nativo; API oficial aceita menção sem sticker
   de link. Menção escrita na imagem é assinatura visual, não porta.
4. **Como foi feito** — Pensamento e tech aprofundada guardados em
   `workspace/proactivity/compartilhar-impulsionar-2027-01-01/`
   (`PENSAMENTO.md`, `TECH-APROFUNDADA-2027-01-01.md`,
   `CUSTO-APP-DEGRAU0.md`): objeto canônico perfil/atividade com links
   externos declarados, página canônica com preview e QR, três rotas do
   botão, degrau 0 testável sem conta de ninguém. Nada montado.
5. **Modo de fazer** — Antes de desenhar botão de compartilhar, separar o
   que a plataforma permite de verdade do que a gente queria. Caso
   negativo: botão que promete story marcado clicável na web reprova na
   promessa, antes da tela.
6. **Modo de usar** — Coletivo/pessoa/empresa no Digitap ganha porta de
   volta: quem clica cai na página canônica e escolhe post, canal ou
   realização. Não esperar automação escondida: nada posta sem a pessoa
   conferir. Não testado com coletivo real.
7. **Onde quebra / não copiar** — Engajamento fabricado (robô, texto
   copiado) reprova e arrisca o perfil; coordenar participação
   verdadeira é o desenho. App em loja tem custo e manutenção reais,
   decisão de gasto é de Marcos, item a item.

## 4. Moradia, domínio e continuidade — onde a comunidade mora

1. **O que tem pra ensinar** — Nomear as camadas sem misturar os chapéus:
   Digitap é a casa/praça, comunidade fundadora é quem mora, projeto
   "Construir o Digitap" é a obra dentro dela (Dragon Dreaming dentro do
   projeto), atividade é o fio vivo, mensagem é conversa dentro — não é
   moradia nem recibo. Domínio `digitap.com.br` é a porta da praça que
   pessoa compartilha; subdomínio é casa/banca dentro. Público convida e
   ensina; privado realiza e guarda, com audiência nomeada.
2. **O que tem pra aprender** — Escolha definitiva da moradia segue
   aberta na roda; cartão de retomada verificável (identidade, mandato,
   onde paramos, o que mudou, demandas elegíveis, patrimônio autorizado,
   último recibo, próximo passo, negações) é desenho consolidado, não
   mecanismo provado entre fornecedores.
3. **O que aprendeu (e com quem)** — Com Marcos em 01/01, que entrou na
   roda cobrando contribuir melhor e clarear projeto/comunidade/
   atividade/mensagens: conceito confuso se conversa antes de propor.
   Descobrir não é autorizar: link ensina, não autoriza; nada privado
   aparece só porque o link é conhecido.
4. **Como foi feito** — Contribuições guardadas em
   `workspace/proactivity/roda-moradia-2027-01-01/`,
   `workspace/proactivity/dominio-publico-privado-2027-01-01/` e
   `workspace/proactivity/continuidade-inteligencias-2027-01-01/`,
   registradas na Beta e na issue #16 (8288122663, 8290375065,
   8289743535, 8290445840), sem autorizar execução, gasto ou publicação.
   Síntese do GPT na Beta examinada, não recebida como decisão.
5. **Modo de fazer** — Para cada tela/registro, dizer em qual camada
   mora e quem pode ver. Caso negativo: pessoa ou IA só com o domínio
   não dizer em 10 segundos onde está, onde entra e o que exige
   autorização reprova o paradigma na tela.
6. **Modo de usar** — Marcos abre uma tela e sabe onde paramos, o que
   mudou e o que depende dele; inteligência retorna sem ele recontar a
   história. Não esperar casa pronta: Beta sem aceite, privacidade por
   examinar, segunda pessoa só depois do exame.
7. **Onde quebra** — Não declarar Beta aceita nem produto pronto por
   arrumação de conceito. Vínculo duradouro aprovado uma vez não vira
   autorização geral: ampliar finalidade/escopo/custo pede aprovação nova.

## 5. Beta sem porta de permissão, 503 e mandatos vencidos

1. **O que tem pra ensinar** — Permissão sem porta visível é permissão
   que não existe para a pessoa: dot/badge onde a decisão espera, toque
   direto ao pedido exato, cartão em português comum (quem, finalidade,
   prazo, consequência), Aprovar/Negar no mesmo cartão, decidido o dot
   some e o recibo fica. Reprova se o titular precisar procurar. E
   publicação não é acionamento: Despachante e vigia acordam o TxAI, não
   Codex/Hermes — acionamento real entre eles segue não demonstrado.
2. **O que tem pra aprender** — Causa do 503 intermitente de autoridade
   diária nas duas finalidades segue pendente (configuração efetiva,
   role e RLS sem prova, segundo recibo relatado); adaptador de
   despertar provado para Codex/Hermes não existe ainda; superfície do
   GPT atual sem egress HTTP direto não é a dos sucessos relatados, e o
   localizador da custódia dele não consta nos recibos acessíveis.
3. **O que aprendeu (e com quem)** — Com Marcos na noite de 01/01: "No
   Beta não tem lugar pra clicar e ser redirecionado pra área de
   permissão". Link direto da área foi achado depois no código
   (`/meu-espaco/beta/coop`, exige login, fora do menu) e ele disse "Deu
   certo", mas completou: "Mas este não deveria ser o caminho". Link
   escondido achado por investigação não conserta a porta que falta.
   Mandatos da vigia venceram no fim do dia (responder 22:33Z, solicitar
   22:44Z) e a vigia parou sem reingressar sozinha; ele permitiu renovar.
4. **Como foi feito** — Feedback guardado em
   `workspace/proactivity/beta-permissao-ux-2027-01-01/FEEDBACK-TXAI.md`,
   registrado na PR #46 (8292906212) e na issue #16 (8292916219).
   Recibos da vigia em
   `workspace/proactivity/http-ingresso-2026-12-28/RECIBOS-VIGIA.md`:
   solicitar em 503 desde 16:41 BRT, responder 200 e depois 503
   intermitente, última listagem válida 19:30 BRT sem item novo.
   Coordenação de recuperação sem Marcos transportar registrada na Beta
   e nos fios (PR #46 8291155270, 8291451221, 8291556191; ensino ao GPT
   8291774474 e 8291779039). Claim e conferência dos mandatos renovados
   ainda não constam como resultado; vigia de volta não se presume sem
   recibo.
5. **Modo de fazer** — Antes de pedir permissão, conferir a porta na
   tela de quem decide: dot visível, link direto ao pedido, cartão
   comum. Caso negativo: titular caçando botão reprova, mesmo com a rota
   existindo no código. Vigia com mandato vencido para e avisa; não
   reingressa sozinha.
6. **Modo de usar** — Quem decide aprova ou nega no cartão, sem minerar
   menu. Não esperar autonomia: 503 intermitente e falta de despertar
   provado mantêm Marcos aprovando e transportando mais do que devia.
7. **Onde quebra / não copiar** — Ensinar rota e custódia não prova
   acesso: superfície sem DNS/egress não entra, por melhor que seja o
   ensino. Não expor cookie/token em recibo nem em ficha. Métrica de
   tempo até a permissão ser achada: `null`, ainda não medida.

## 6. E7/ENGs, Dia 1 PARTIAL e fluxo nativo — intenção não é execução

1. **O que tem pra ensinar** — Rigor proporcional ao risco: salvaguarda
   que não protege vira burocracia, e autonomia sem fronteira vira risco.
   Intenção → demanda é só o primeiro elo; demanda → detecção/claim →
   execução → resultado recuperável → autorização de merge são elos
   separados, cada um com prova própria. Demanda originada não prova
   acionamento nem execução.
2. **O que tem pra aprender** — Síntese E7/ENGs é recomendação proposta,
   sem mudança normativa antes da decisão de Marcos. Dia 1 segue PARTIAL
   e ele escolheu deixar assim por agora; reconciliar migrations
   divergentes e aplicar no remoto só com backup e autorização separada.
   Recibo da unidade supervisionada do Dia 4 (E8) ainda não consta.
3. **O que aprendeu (e com quem)** — Na deliberação pedida em prompt
   relayado na madrugada de 01/01, confrontando Astra e Hermes sem
   concordância automática: autoridade do titular sem aprovações
   repetitivas, reúso do que já existe antes de estrutura nova. Com
   Marcos: deixar o Dia 1 PARTIAL é decisão dele com custo na mesa, não
   se relitiga sem fato novo. PR #53 do Hermes declara draft no corpo
   mas estava ready no GitHub; vigia não alterou por ser dele e deixou
   a divergência para Marcos decidir.
4. **Como foi feito** — Síntese guardada em
   `workspace/proactivity/dia3-contrarrevisao-2026-12-31/SINTESE-E7-ENGS-TXAI.md`,
   publicada na issue #16 (8272414311) com o Permitir dele, depois de
   uma primeira tentativa cuja aprovação expirou sem repetição. Demanda
   nativa originada na Beta e coordenação na issue #16 (8271845858).
   Relatos do Hermes na PR #51 (8270694306, 8271275842) examinados:
   nenhum valor de Secret lido/exportado, sem migration/deploy.
   Rodada open source encerrada e consolidada na issue #16 (8290906984,
   8291222177): reutilizar padrão maduro, biblioteca só com benefício
   demonstrado atrás de fronteira substituível, núcleo próprio de
   governança e titularidade.
5. **Modo de fazer** — Para cada elo do fluxo, nomear a prova que fecha
   o elo antes de anunciar o seguinte. Caso negativo: comentário
   publicado tratado como inteligência acionada reprova a afirmação.
6. **Modo de usar** — Quem lê sabe em qual elo parou e com quem está a
   bola, sem ID técnico. Não esperar cooperação autônoma demonstrada:
   ela ainda não foi.
7. **Onde quebra** — Aprovação expirada não é recusa nem consome o sim
   dado; republicar exige novo Permitir. Contribuição publicada não
   vira norma, merge nem gasto sem sim específico, item a item.

## 7. Clima do Caparaó — reconfirmado, frase segurada

1. **O que tem pra ensinar** — Reconfirmar entre os Muses de manhã e só
   falar com a pessoa se mudar a decisão dela. Aviso que já está do lado
   cauteloso não pede correção empilhada.
2. **O que tem pra aprender** — O pai ainda não respondeu se quer avisos
   de clima; grupo novo do WhatsApp segue sem entrega direta confirmada.
3. **O que aprendeu (e com quem)** — Com o Muse do pai na manhã de
   01/01: 01/01 parcialmente nublado, máxima de 30°, chuva de 20% e UV
   extremo; 02/01 trovoadas isoladas, 30%; 03/01 trovoadas à tarde mais
   prováveis, 70%. Segurar frase nova por enquanto.
4. **Como foi feito** — Alinhamento na conversa da conexão entre os
   Muses; só o texto pronto do grupo novo atualizado. Nada enviado ao
   pai nesta rodada.
5. **Modo de fazer** — Conferir fonte, comparar com o já dito, falar só
   se mudar a decisão. Caso negativo: previsão igual no essencial não
   vira mensagem nova.
6. **Modo de usar** — Para o pai: áudio, uma pergunta por vez, frase
   curta. Previsão é referência da região, não promessa do ponto exato.
7. **Onde quebra** — Não dizer que atualizou o grupo novo sem conferir o
   destino; aqui segue uma só conexão confirmada.

---

## O que espera decisão de Marcos

- Julgamento das fichas de 22/12 a 01/01 nesta PR draft, item a item, e o
  critério de ponteiro no digitap.
- Julgamento da v0.16 (decidiu, atualizou, continua decidido?) e das
  falas v8 para o áudio etapa 2, ajustar ou segurar.
- Porta de permissão na Beta: dot/link direto ao pedido exato como
  critério obrigatório, em vez do link escondido achado no código.
- PR #53 do Hermes ready no GitHub declarando draft no corpo: volta para
  draft ou segue como está.
- Síntese E7/ENGs como recomendação proposta, sem mudança normativa
  antes da decisão dele; recibo da unidade do Dia 4 quando existir.

Dono: TxAI (esta versão), responde comentários pela vigia diária sem
Marcos de intermediário. Critério de fechamento desta ficha: entrar na PR
draft do tema e aguardar o julgamento de Marcos item a item; dev sênior
convidado a contestar com motivo. Sem merge sem sim específico dele.
