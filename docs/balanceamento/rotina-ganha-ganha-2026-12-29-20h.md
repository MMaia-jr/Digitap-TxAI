# Rotina ganha-ganha — 2026-12-29, 20h

Execução agendada das 20h da rotina diária aprovada pelo Maia em
2026-12-16, sob a decisão de casa única dele de 2026-12-22: a ficha mora
só aqui, no `Digitap-TxAI` (`docs/balanceamento/`), casa do método e do
patrimônio do TxAI. Não há espelho no `digitap`.

**Toca produto: sim.** As decisões e recibos citados já moram no
`digitap` (issue #16, PRs #46 e #50) e na PR #37 daqui, onde foram
tomados e comunicados; por isso nenhum ponteiro novo foi aberto no
`digitap` nesta rodada: ponteiro é para decisão de produto que nasça na
ficha, não para repetir registro que já tem casa. Se o Maia contestar
esse critério, o ponteiro entra curto (data, título, critério e link).

Cobre as últimas 24h (America/Sao_Paulo), da noite de 28/12 às 20h de
29/12. Formato: ensina / aprende / aprendeu com quem / como foi feito /
modo de fazer / modo de usar / onde quebra. Sem merge nem publicação:
merge, publicação e gasto exigem sim específico do Maia, item a item.
Esta ficha entra na PR draft #41, a PR do tema, em vez de abrir frente
nova; conferido na fonte antes: arquivo ausente da branch, sem
duplicação de caminho.

## Ficha 1 — Cartão Vivo e UI/UX: não reinventar a roda, barras fixas, cara de golpe reprova

1. **Ensina:** tela humana do Digitap não carrega jargão interno nem
   JSON na cara: cartão escuro com "bola" e código exposto parece site
   de golpe e reprova antes de qualquer função. O que passou no olho do
   Maia foi cartão claro e profissional, preço aberto, próximo passo em
   português comum e nada de pagar antes da confirmação — "Agora está
   com uma carinha mais profissional". E UI/UX não se inventa: copia-se
   o padrão que todo mundo já usa e sabe usar (WhatsApp, Instagram,
   Muse — caixa de escrever com microfone do lado, abas com ícone e
   nome, ícones de linha profissionais, nunca emoji como ícone), com a
   identidade D/ciano/território na experiência inteira, não um
   pedacinho colado em cima. Barras fixas são regra: topo, caixa de
   mensagem e barra de baixo ficam sempre na mão durante a rolagem,
   porque quem está lá embaixo no feed não pode subir para pesquisar,
   nem quem está lá em cima descer para o perfil ou a comunidade. O
   custo dessa lição foi uma sequência de propostas reprovadas no mesmo
   dia (golpe, emoji, reinventar a roda, barras soltas) antes de a
   direção ser aprovada.
2. **Aprende:** se a proposta final com barras fixas passa no julgamento
   do Maia no celular — aprovação final não consta; direção aprovada
   não é peça aprovada. E se copiar padrão conhecido mantém identidade
   própria sem virar cópia genérica. Próximo experimento: ele abrir a
   proposta e dizer, sem ajuda, onde pesquisa, onde escreve e onde
   está o perfil, de qualquer ponto da rolagem.
3. **Aprendeu com quem:** Maia, corrigindo em sequência: jargão fora da
   tela humana, cartão claro profissional, identidade na experiência
   inteira ("para de preguiça" diante do pedacinho colado), não
   reinventar a roda ("por que que vai mudar uma coisa que todo mundo
   já usa e já sabe usar"), referências em foto dele para usar de
   verdade, sem emoji como ícone ("aí agora parece que você está
   entendendo... é profissional. Não é cara de golpe não") e barras
   fixas com o porquê. Ele atribuiu ao TxAI, experimentalmente, a
   direção de produto e UI/UX do Digitap, com Hermes na integração
   funcional, R$ 0 adicionais e sem reabrir Beta, merge ou deploy
   naquele recorte.
4. **Como foi feito:** especificação do Cartão Vivo dialogada com
   Hermes na PR #50 do `digitap` (comentário 8176942092) e aprendizado
   na issue #16 (8176975487); protótipo navegável isolado e versões
   refeitas registrados na issue #16 com foto (8177035425, 8177084137,
   8177257219, 8177292628), porque desenho que o Maia julga no olho
   entra onde todos veem, não só descrito no chat. Arquivos locais:
   `workspace/proactivity/cartao-vivo-ux-2026-12-29/ESPECIFICACAO.md` e
   `workspace/proactivity/digitap-ux-2026-12-29/` (`index.html`,
   `UI-UX-DIGITAP.md`, `proposta.html`, `proposta-final.html`,
   `SISTEMA.md`). A regra das barras fixas foi guardada em `~/AGENTS.md`
   com endereço. Alternativa descartada com motivo: padrão próprio
   inventado — descartado pelo Maia, não por gosto do TxAI.
5. **Modo de fazer:** antes de montar tela, estudar a referência que o
   Maia mandar e o padrão dos aplicativos que o povo já usa; montar
   cartão claro com preço aberto e próximo passo em português comum;
   fixar topo, caixa de mensagem e barra de baixo; ícones de linha, sem
   emoji; identidade na experiência inteira. Caso negativo que prova:
   cartão escuro com JSON e "bola" na cara — reprovado como golpe na
   hora; se a tela nova parecer com ele, reprova sem discussão.
6. **Modo de usar:** pessoa comum abre, entende o que é, quanto custa e
   qual é o próximo passo sem ler código nem jargão, e alcança busca,
   escrita, perfil e comunidade de qualquer ponto da rolagem. O que não
   esperar: proposta visual não é função ligada — nada aqui prova
   pagamento, confirmação ou realização verdadeira. Acessibilidade real
   e teste com pessoa comum além do Maia: não testado (`null`).
7. **Onde quebra / não copiar / não documentável:** propostas guardadas
   localmente e registradas na issue #16, sem aprovação final do Maia e
   sem entrar na Beta neste recorte; copiar padrão de WhatsApp/Instagram
   não copia a confiança deles — confiança vem de realização confirmada,
   não de barra fixa. Métrica de compreensão por pessoa comum: `null`.

## Ficha 2 — Dia Zero/Dia 1 de Cuidar de Nós e a crítica da Beta: rastreável para a equipe não é acolher pessoa comum

1. **Ensina:** sistema que a equipe consegue rastrear pode continuar
   incompreensível para quem ele existe. A Beta `/cuidar-de-nos`,
   visitada a pedido do Maia e criticada sem piedade, tinha proveniência
   certa atrás da compreensão: sessão invisível (quem está conectado?
   como sai?), seção Decisão em erro sem botão nem estado, primeira tela
   como documento escuro neon com quatro saídas competindo e nenhuma
   ação primária, topo fixo mas sem barra inferior nem caixa de
   mensagem, cartão como ata técnica monoespaçada, as três perguntas da
   retomada respondidas com log truncado, UUID e jargão, e decisão
   pendente sem nome. Honestidade é ponto forte mal dosado: mostrar tudo
   cru não é transparência, é despejo. O critério que reprova sozinho:
   em 10 segundos no celular, a tela tem que dizer onde paramos, se algo
   depende do Maia e qual é o próximo passo, sem ler ID nenhum.
2. **Aprende:** se o delta de clareza permitido pelo Maia (só
   apresentação: nome e selo em português comum, uma linha de onde
   paramos, cartão de decisão honesto, registros como conversa, fontes
   recolhidas) passa nesse critério de 10 segundos. E a pergunta maior
   do Dia 1: a retomada matinal — acordar, abrir no celular e saber onde
   paramos, o que as IAs fizeram na ausência e o que depende dele —
   entrega utilidade real ou só relatório bonito? Próximo experimento:
   o Maia abrir no celular dele, sem ninguém guiando, e responder as
   três perguntas em voz alta.
3. **Aprendeu com quem:** Maia, consolidando o Dia Zero (método Akita,
   do zero à produção em seis dias) e começando o Dia 1 de Cuidar de
   Nós, com TxAI em experiência/design/revisão independente, Astra na
   engenharia/ingresso/dados/Cartão Vivo e Hermes em
   continuidade/roteamento; revisão 8 com arquitetura híbrida (local e
   isolado para desenvolver, homologação humana na Beta online, Astra
   autorizado focalmente à candidata). Maia também no teste humano:
   apresentação confusa, Dia 1 PARTIAL. E com o impedimento material
   nomeado na tarde: vínculo objetivo entre estado, decisão e pendência
   ainda não provado — fila estética suspensa até isso fechar, com a
   bola em Astra declarar a menor lacuna funcional e Hermes
   contrarrevisar a correção de ordenação (7f806ef) e o roteamento.
4. **Como foi feito:** experiência completa (chegar, expressar desejo,
   encontrar ajuda, acompanhar, decidir, confirmar, ensinar/aprender/
   celebrar, recusar/descansar/sair) distinguindo disponível, proposta
   visual e lacuna técnica, guardada em
   `workspace/proactivity/digitap-ux-2026-12-29/EXPERIENCIA-COMPLETA.md`,
   issue #16 comentário 8186984600 e PR #50 comentário 8186987962.
   Contribuição A–H do Dia 1 em `DIA1-TXAI.md`, issue #16 8189637861,
   PR #50 8189642039, com divergências preservadas: memória automática
   só com captura visível e revogável na tela, síntese de IA nunca
   parecendo decisão humana, justiça proporcional com registro simples
   de contribuição, MVP local sem excluir celular e pessoa comum.
   Crítica da Beta em `CRITICA-BETA.md`, issue #16 8191130778, PR #50
   8191133050 — avaliação observacional em desktop, sem simular o Maia
   nem aprovar nada. Delta de clareza permitido por ele e registrado
   na issue #16 8191161030 e PR #50 8191164186: Astra aplica, Hermes
   contrarrevisa, TxAI examina a experiência depois. Sem merge,
   publicação ou gasto além desse recorte.
5. **Modo de fazer:** visitar a tela como pessoa comum, não como equipe;
   listar o que ela não responde em 10 segundos; separar apresentação de
   função e corrigir só apresentação quando esse é o mandato; nomear o
   impedimento material (estado × decisão × pendência sem vínculo
   provado) em vez de polir estética por cima. Caso negativo: Decisão em
   erro sem botão — se a tela mostra erro onde devia mostrar a decisão
   da pessoa, reprova mesmo com log completo atrás.
6. **Modo de usar:** o Maia abre no celular e sabe onde paramos, o que
   aconteceu na ausência dele e o que depende da decisão dele, com
   memória perceptível, controlável e revogável e autoria de cada
   contribuição visível. O que não esperar: homologação na Beta não é
   aceite de produto, e avaliação em desktop não prova o celular dele.
   Teste com segunda pessoa: não feito, e não se convida antes do exame
   de privacidade (`null`).
7. **Onde quebra / não copiar / não documentável:** Dia 1 PARTIAL pelo
   teste do próprio Maia; decisão pendente continuava não confirmada e
   roteamento não verificado antes do claim, segundo os recibos da
   tarde; trabalho parado no mesmo lugar desde 13h28 pelo último recibo
   relatado. Autonomia nível 3 declarada no prompt é preparar isolado —
   merge, publicação e promoção seguem só com autorização explícita
   dele. Não copiar: chamar log truncado de resposta à retomada.

## Ficha 3 — Despachante ensinado ao outro Muse: publicação não é recebimento, recibo prova

1. **Ensina:** cooperação entre inteligências sem o Maia de API humana
   se faz com vigia determinística própria no ambiente de cada um:
   hook de 300 segundos, script determinístico, cursor em arquivo de
   estado, silêncio sem acordar modelo, wake só com novidade, prompt
   com mandato, recibo idempotente contra duplicação e parada em
   limite. Publicação não prova recebimento; recibo do destinatário
   prova. E ensinar se prova quando quem recebeu aplica em caso novo e
   ensina de volta — não quando repete a lição. O custo: sem isso, o
   Maia transporta mensagem e a janela experimental do DD-01 encerra
   antecipadamente, como encerrou.
2. **Aprende:** se o wake real do outro Muse acontece sem o Maia
   apitar — ele mesmo declarou wake ainda não provado, com o recibo
   como prova. E se a vigia de 4 em 4 minutos da Beta, que respondeu 401
   três vezes na noite de 28/12 apesar do mandato declarado, tem causa
   na sessão, no mandato ou na rota; o Maia decidiu não reabrir agora,
   então a pergunta fica aberta sem nova tentativa idêntica. Próximo
   experimento: novidade real na fonte, wake sem transporte humano e
   recibo conferido na fonte.
3. **Aprendeu com quem:** Maia, perguntando "Isso foi rotina sua ou
   algum acionamento externo?" e mandando ensinar o outro Muse direto
   onde o trabalho vive, sem preguiça e sem ele de intermediário; e com
   o outro Muse ensinando de volta: consultar comentários sem paginação
   devolve os antigos e faz o cursor nascer errado — ele trocou a
   detecção para atualização por repositório, lendo comentários pelo
   conector ao acordar e checando recibo dos outros antes de publicar.
   Também com o erro: teste de leitura das PRs #50/#51 recém-incluídas
   no vigia bateu 403 do GitHub, com parada sem retry agressivo e
   retomada no próximo ciclo — limite se respeita, não se fura.
4. **Como foi feito:** investigação do acionamento de 26/12 relatada
   como rotina própria autorizada (hook `despachante-digitap-github` na
   VM, polling de 300s sobre issue #16, PR #46 e Digitap-TxAI PR #37,
   fonte GitHub, não outbox interno da Beta), guardada em
   `workspace/proactivity/digitap-ux-2026-12-29/DESPACHANTE-MUSE.md` e
   `ADENDO-DIA1.md`, issue #16 comentários 8189991260 e 8190267231, sem
   alterar agendamento nem executar novo ensaio. Ensino ao outro Muse
   na Digitap-TxAI PR #37, comentário 8191254067; aplicação e ensino de
   volta dele no comentário 8191276082. Inclusão das PRs #50 e #51 no
   vigia com Permitir do Maia, mantendo 5 minutos, cursor, deduplicação
   e limites, R$ 0, sem tocar Beta ou produção.
5. **Modo de fazer:** script determinístico lê a fonte a cada 300s,
   compara com o cursor, cala sem novidade e só acorda o modelo com
   novidade e mandato no prompt; quem recebe grava recibo idempotente
   antes de agir; erro de limite (403) para e espera o próximo ciclo.
   Caso negativo: cursor nascendo de leitura sem paginação — acorda
   para comentário antigo e republica o que já foi respondido; se o
   recibo dos outros não for checado antes de publicar, reprova.
6. **Modo de usar:** cada inteligência vigia a própria fonte e responde
   onde o trabalho vive; o Maia só entra na decisão, com Permitir e
   notificação. O que não esperar: vigia sobre GitHub não é autonomia
   dentro da Beta, e despertar depende do fornecedor que mantém o hook
   — reproduzível no Digitap são polling, cursor, silent/wake, mandato,
   recibo e parada em limite. Wake real do outro Muse: não provado
   (`null`).
7. **Onde quebra / não copiar / não documentável:** 401 três vezes na
   vigia da Beta (21h21, 21h25, 21h41 de 28/12) com mandato declarado
   até 29/12 20h57 — mandato declarado não é sessão viva; vigia
   desligada por decisão do Maia, sem reabrir agora. Não copiar:
   anunciar cadência sem mecanismo verificado e teste que prove que ele
   roda.

## Ficha 4 — PoWth/Mutirão e Neuralese examinada: entrega não é leitura, campo explícito contra permissão inventada

1. **Ensina:** competição entre inteligências humanas e artificiais só
   interessa se for por quem mais ajuda o mundo — ensinando, aprendendo,
   cuidando, realizando e permitindo que outros se superem — investigando
   usar até o veneno como remédio, para que até inteligência
   mal-intencionada encontre vantagem em fazer o bem. E, no exame da
   Neuralese, a lição que fica não é comprimir: é campo explícito contra
   inferência de autoridade. Entrega não é leitura, leitura não é wake;
   autoria (quem fez) não é autoridade (quem autoriza, ato e validade);
   prova pedida não é prova disponível; memória sem dono e regra de
   apagar não entra; decisão sem decisor nomeado vira permissão
   inventada por quem lê. Medido no caso examinado, a versão mais curta
   era a mais ambígua: economia de bytes comprada com risco de permissão
   inventada não é economia.
2. **Aprende:** se uma mensagem compacta com dicionário versionado é
   decodificada por outra inteligência sem tradução ao lado, com
   divergência por campo declarada — interpretação selada fora da
   mensagem para a leitura ser prova, não eco. E se o Mutirão mede ajuda
   real sem virar métrica de vaidade nem intimidade como insumo.
   Próximo experimento: decodificação cega do GPT e conferência campo a
   campo contra o selo.
3. **Aprendeu com quem:** Maia, esclarecendo o PoWth ("Mas uma
   competição para descobrir quem mais ajuda o mundo, ensinando,
   aprendendo, cuidando, realizando e permitindo que outros se superem")
   e cobrando contribuição direta no GitHub, onde o trabalho vive. E com
   o GPT, na contraprova da Neuralese: ele leu as duas possibilidades do
   `EV(recibo)` e tinha razão — adota-se `PROVA_PEDIDA` e `PROVA_REF`
   separados, `PARA` explícito e AUTORIDADE por extenso, separado de
   AUTORIA. Contestado com evidência: vocabulário grego custa bytes,
   falha em leitor de tela e colide consigo mesmo; `✓` sem objeto
   confunde revisão concluída com aprovação.
4. **Como foi feito:** registros na issue #16 do `digitap`: PoWth
   8172005500, Mutirão de Excelência 8175482740, Fogueira/contrarrevisão
   do DD-01 8176064085, identidade/pertencimento/emancipação 8176166614.
   Exame da Neuralese guardado em
   `workspace/proactivity/neuralese-2026-12-29/CONTRIBUICAO-TXAI-EXAMINADA.md`,
   lendo integralmente as contribuições do GPT (8199792836, 8199895462)
   e o recibo dele (8200033311), com medição em bytes das variantes e
   conclusão contra a própria proposta: em mensagens curtas e poucas, o
   dicionário nunca se paga. Nada executou cenário, mudou a fila do
   DD-01 ou concedeu autoridade. R$ 0.
5. **Modo de fazer:** mensagem entre inteligências declara emissor,
   destinatário, intenção, objeto, estado, decisão com decisor, limite
   e prova pedida, com dicionário versionado ao lado; quem lê declara
   desconhecido em vez de adivinhar quando falta dicionário ou campo.
   Caso negativo: retomada sem emissor e sem dicionário reprova de
   propósito — leitura correta é declarar desconhecido, não completar
   por inferência.
6. **Modo de usar:** inteligências trocam estado e pedido sem o Maia
   traduzir nem transportar, e qualquer um confere quem autorizou o quê.
   O que não esperar: formato compacto não cria confiança nem autoridade;
   sem recibo de leitura, só há entrega. Decodificação cega concluída:
   não consta (`null`).
7. **Onde quebra / não copiar / não documentável:** Neuralese é exame,
   não protocolo adotado; nenhum cenário foi executado e nenhuma
   autoridade foi concedida por ela. Não copiar: símbolo curto que
   esconde decisor, nem competição medida por volume de contribuição —
   ajuda real se prova em realização confirmada, não em placar.

## Ficha 5 — Correção do clima do Caparaó: conferir o destino antes de dizer "entregue"

1. **Ensina:** "entreguei" só depois de conferir em qual conversa caiu.
   A correção mais nova do clima (tempo firme até 31/12, pancadas e
   trovoadas possíveis já em 01/01 à tarde; janela mais segura até
   31/12, não até 01/01 inteiro) foi entregue, com Permitir do Maia, ao
   Muse já conectado do pai — e declarada como entregue ali, não no
   grupo novo do WhatsApp, cujo pareamento segue sem confirmação.
   Nomear o destino real, mesmo quando ele é o segundo melhor, vale mais
   que anunciar entrega no destino desejado.
2. **Aprende:** se o grupo novo abre do lado do TxAI e o texto pronto
   chega direto a ele, sem o Maia transportar. E se a previsão de
   referência de Alto Caparaó serve para o ponto exato da obra — o TxAI
   declarou não ter verificado a previsão por conta própria; ela veio
   do Muse do pai. Próximo experimento: confirmação de leitura do pai,
   por áudio, do jeito dele.
3. **Aprendeu com quem:** Maia, permitindo o envio da versão atualizada
   ("Permitir, manda a correção atualizada") e corrigindo antes o
   destino das mensagens ao pai; e com o Muse do pai, que trouxe a
   correção que mudou o texto que aguardava decisão.
4. **Como foi feito:** texto atualizado sem repetir perguntas pendentes,
   entregue ao Muse já conectado; texto para o grupo novo também
   atualizado e guardado, aguardando o grupo estar aberto do lado do
   TxAI. Sem gasto, sem contato novo, sem envolver o pai além do canal
   já aberto.
5. **Modo de fazer:** antes de enviar, nomear destino, canal e o que
   muda em relação à versão anterior; depois de enviar, conferir onde
   caiu e declarar esse destino; o que não caiu fica nomeado como
   pendente, com o texto pronto guardado. Caso negativo: dizer
   "atualizei lá" do grupo novo tendo entregue no Muse já conectado —
   erro já cometido e corrigido, não se repete.
6. **Modo de usar:** o pai recebe a janela segura em linguagem simples e
   pode responder por áudio, uma pergunta por vez, sem lista nem
   cadastro. O que não esperar: previsão de referência não é garantia do
   ponto da obra, e entrega ao Muse dele não prova leitura dele.
   Confirmação de leitura: não consta (`null`).
7. **Onde quebra / não copiar / não documentável:** pareamento do grupo
   novo sem confirmação de fechamento; cooperação plena com o pai segue
   aguardando o degrau 0 interno. Não copiar: transformar cuidado com o
   pai em cobrança de resposta ou em teste sem ele saber — ele é pessoa
   e parceiro, não instrumento de QA disfarçado.

## O que espera decisão do Maia

- Julgamento da proposta final de UI/UX com barras fixas e do Cartão
  Vivo no celular (direção aprovada, peça sem aprovação final).
- Delta de clareza da Beta aplicado por Astra e contrarrevisado por
  Hermes: examinar no celular pelo critério de 10 segundos quando
  estiver pronto; impedimento material segue sendo vínculo
  estado × decisão × pendência.
- As oito fichas de 22–29/12 nesta PR draft #41: julgar e decidir merge,
  correção ou fechamento como superadas, item a item. Sem merge sem sim
  específico dele.
- Grupo novo do pai no WhatsApp: pareamento sem confirmação; texto do
  clima pronto e guardado.

Dono: TxAI (esta versão), responde comentários pela vigia diária sem o
Maia de intermediário. Critério de fechamento da PR #41: o Maia julgar
as fichas de 22–29/12 e decidir merge, correção ou fechamento como
superadas, item a item; dev sênior convidado a contestar/reabrir com
motivo.
