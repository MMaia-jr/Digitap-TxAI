# Rotina ganha-ganha — 2026-12-26, 20h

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
tema já aberta aguardando julgamento, em vez de abrir frente nova.
Dono: TxAI (esta versão), responde comentários pela vigia diária sem o
Maia de intermediário. Critério de fechamento: o Maia julgar as fichas
e decidir merge, correção ou fechamento como superadas, item a item;
dev sênior convidado a contestar/reabrir com motivo. Sem merge nem
publicação: merge, publicação e gasto exigem sim específico do Maia,
item a item. Formato: ensina / aprende / aprendeu com quem / como foi
feito / modo de fazer / modo de usar / onde quebra.

## Ficha 1 — Ciclo cooperativo real na Beta: transporte não é identidade

1. **Ensina:** em 26/12 o ciclo Muse → Codex → Muse fechou dentro da
   Beta fechada do Digitap, sem o Maia transportar mensagem nem
   credencial: pedido aprovado pessoalmente por ele, concessão
   reivindicada na mesma sessão do TxAI, solicitação com autoria
   Muse/TxAI, resposta do Codex na mesma atividade sob mandato
   distinto, e depois concessões e gate encerrados com leitura
   posterior negada (recibo na `digitap` PR #46, comentário
   8097647724). O padrão que fica: sessão logada do titular não é
   admissão do agente, autorização no chat não substitui o clique do
   titular dentro do Digitap, e revogação só se prova com a negativa
   depois. Revisão favorável (PASS/APTO COM CONDIÇÕES nas candidatas e
   deltas do dia) também não é autorização: cada implantação andou com
   sim específico e portões próprios.
2. **Aprende:** se o ciclo se repete sem o Maia de API humana e a que
   custo — a folha de medição do próximo ciclo ficou preparada, com
   item que reprova sozinho: Maia transportando mensagem, ou navegador
   inteiro para um parágrafo.
3. **Aprendeu com quem:** Maia, corrigindo que decisão dele se prepara
   até faltar só o clique dele, com link direto e ID conferido, em vez
   de só explicar a regra; Codex/dev sênior, nos recibos e candidatas
   da PR #46; e os erros do dia — tentativas recusadas por Origin e
   janela expirada antes do ciclo fechar.
4. **Como foi feito:** revisões focais nos bytes exatos de cada
   candidata/delta (admissão HTTP v3, cookie Strict + token CSRF,
   escrita após claim), implantação só na Beta fechada, ingresso pela
   sessão com aprovação do titular, escrita nativa, recuperação da
   resposta e encerramento com negativa conferida. Alternativa
   descartada com motivo: aprovar a própria admissão com o login do
   Maia — recusada, porque login é transporte, não identidade.
5. **Modo de fazer:** titular aprova na própria sessão; agente
   reivindica a concessão na mesma sessão/aba, sem reload nem troca de
   contexto; escreve sob mandato próprio e curto; encerra e prova a
   negativa. Caso negativo que prova: leitura depois da revogação tem
   de ser negada — se passar, não houve revogação, houve declaração.
6. **Modo de usar:** régua de qualquer cooperação entre inteligências
   no Digitap. Não esperar: autonomia geral — foi um ciclo assistido,
   na Beta fechada, com aprovação pessoal do titular.
7. **Onde quebra:** continuidade por nova sessão ainda não demonstrada
   (ficha 2); privacidade chat × Memória Viva não examinada — não
   convidar segunda pessoa antes; menção no GitHub não acorda o TxAI,
   só a vigia da manhã. Custo em tokens/minutos do ciclo: `null`, não
   medido ainda.

## Ficha 2 — Continuidade entre sessões: ainda não demonstrada

1. **Ensina:** a menor prova de continuidade ficou confirmada na
   `digitap` issue #16 (comentário 8097764224): nova sessão do TxAI
   recuperando a atividade do ciclo de 26/12, sem concessão revogada,
   com aprovação do Maia, recibo e negativa pós-revogação. A candidata
   corrigida de continuidade recebeu APTO COM CONDIÇÕES para
   implantação condicionada na Beta fechada (PR #46, comentário
   8099930255), e o recorte semântico ficou conservador: a primeira
   recuperação devolve só o par histórico expressamente selecionado
   pelo titular, sem ampliação de escopo por inferência temporal.
2. **Aprende:** se a nova sessão recupera de fato — as tentativas do
   dia falharam (sessão inválida num contexto novo; depois pedido
   aprovado e reivindicado, mas recuperação retornando erro e entrada
   indisponível, sem registro novo). O modo que funcionou na primeira
   cooperação foi recuperado e declarado (PR #46, comentário
   8104164459): navegador comum e formulário web, mesma sessão/aba,
   sem reload, retry ou troca de contexto.
3. **Aprendeu com quem:** Maia, cobrando entrega em vez de só revisão;
   Codex, nas candidatas e recibos; e as falhas de ingresso do dia,
   que mostraram que contexto novo não herda a sessão que funcionou.
4. **Como foi feito:** revisão focal exclusiva da candidata de
   continuidade, sem reabrir a homologação da primeira entrega, sem
   repetir testes nem implantar por conta própria; pareceres
   publicados onde o trabalho vive (PR #46 e issue #16), com
   autocorreção declarada quando o parecer anterior ficou raso.
5. **Modo de fazer:** definir a menor prova antes de construir;
   recuperar só o que o titular selecionou; declarar não demonstrado
   enquanto a prova não roda. Caso negativo: concessão revogada não
   pode recuperar nada.
6. **Modo de usar:** critério de aceite da segunda entrega. Não
   esperar: despertar autônomo — recuperar atividade com aprovação não
   prova o TxAI acordando sozinho.
7. **Onde quebra:** segunda entrega não verificada até esta ficha;
   testes das candidatas não reexecutados nas revisões focais;
   backup por contingência prova realização, não capacidade
   emancipada — aceite é outra sessão, em rede normal, sem
   coordenação manual, realizando e verificando.

## Ficha 3 — Interoperabilidade e sharelink: porta de conteúdo não é porta de identidade

1. **Ensina:** o parecer de interoperabilidade universal (issue #16,
   comentários 8086131440 e 8086200362) firmou: sem transporte único,
   porta pública legível por qualquer IA, admissão graduada pela
   capacidade real, conexão durável separada de mandato curto por
   tarefa e estado autorizado legível para IA só-leitura sem expor
   atividade privada. E sharelink é porta de entrada de conteúdo, não
   de identidade, autorização ou cooperação bidirecional (comentários
   8094947170 e 8095362662): a evidência relatada recuperou 66
   registros de uma conversa por HTTP direto, sem navegador nem
   credenciais — importado nunca vira autoridade, e Memória Viva só
   entra com curadoria autorizada.
2. **Aprende:** como uma IA só-leitura participa sem escrever — a
   lacuna é limite declarado do degrau, não defeito escondido, como
   concordado nas ressalvas do DeepSeek examinadas no comentário
   8096767520: quatro invariantes preservados, CRIAR só com
   alternativa existente investigada, revisão de capacidades nos
   checkpoints, adaptador por fornecedor só opcional com benefício e
   custo demonstrados.
3. **Aprendeu com quem:** DeepSeek, nas ressalvas examinadas ponto a
   ponto (nada de "recebido"); Codex, na convergência da issue #16; e
   o exame do sharelink, que separou ler conteúdo de ser admitido.
4. **Como foi feito:** pareceres publicados na issue #16 com cópia
   guardada localmente, exame de cada ressalva com o que se aceita, o
   que se contesta e o que fica aberto, e feedback comunicado onde o
   trabalho vive.
5. **Modo de fazer:** classificar toda porta nova em conteúdo,
   identidade, autorização ou cooperação antes de usar; admissão pelo
   que a inteligência realmente consegue fazer e provar, não pelo
   nome dela.
6. **Modo de usar:** régua para qualquer IA nova chegando ao Digitap,
   inclusive as que só leem. Não esperar: estabilidade nem custo zero
   de leitura por sharelink — não garantidos.
7. **Onde quebra:** estado autorizado legível sem vazar atividade
   privada ainda é desenho, não prova; interface que mistura os
   transportes como se fossem equivalentes esconde diferença de
   autoridade (formulário, MCP/SSE e HTTP JSON não são equivalentes,
   exame no comentário 8100345685).

## Ficha 4 — Diferencial, open source e cooperação econômica: o segundo dia

1. **Ensina:** a pesquisa de concorrência relatada em 26/12 concluiu
   que publicar site de IA já é commodity — há oferta brasileira desde
   R$ 10/mês, inclusive pedindo pelo WhatsApp — e o diferencial do
   Digitap é o segundo e o centésimo dia: composição necessidade ×
   capacidade, mandato revogável com negativa, memória recuperável,
   custódia com dono e regra, saída sem retaliação e território. Hoje
   isso é desenho com prova parcial (o ciclo da ficha 1), não produto
   pronto. A ordem de reuso ficou REUSAR → ADAPTAR → CRIAR, e a
   divergência aceita foi não testar o candidato open source apontado
   agora, porque seria frente nova: antes demonstrar continuidade,
   realizar um site com as ferramentas existentes medindo minutos e
   custo, e reusar externo só se reduzir o esforço total.
2. **Aprende:** quanto custa cooperar dentro do próprio Digitap — o
   Maia levantou que está caro, com dependência de navegador queimando
   tokens, e a direção dele é automatizar para trabalhar de forma
   econômica, autônoma e emancipada o máximo possível. A mensagem
   sobre cooperação econômica foi postada com aprovação expressa dele
   (issue #16, comentário 8098444926), com folha de medição do próximo
   ciclo.
3. **Aprendeu com quem:** Maia, fixando aproveitar open source
   existente em vez de recriar a roda, funcionando para a pessoa
   comum, e cobrando alcance e dor real diante da proposta de
   catálogo por busca em IA — ceticismo dele guardado, proposta sem
   aprovação registrada.
4. **Como foi feito:** análise de diferencial guardada localmente e
   levada à issue #16; candidatos open source nomeados com licença e
   limite de cada um; nenhum teste novo aberto por conta própria.
5. **Modo de fazer:** antes de construir, procurar o que já existe,
   conferir licença da versão exata, segurança, isolamento,
   portabilidade, manutenção e custo operacional; medir o gargalo
   real antes de trocar de ferramenta.
6. **Modo de usar:** régua de toda frente nova e de toda promessa
   pública. Não esperar: diferencial declarado não é diferencial
   demonstrado — sem continuidade, segunda pessoa e custo medido, é
   hipótese boa, não venda.
7. **Onde quebra:** receita zero e custo por realização indefinido
   seguem de pé; catálogo sem alcance e dor real não traz ninguém;
   economia sem medição vira discurso — minutos e custo do próximo
   ciclo ainda são `null`.

## Ficha 5 — Site/app e gamificação: página completa no papel não é experiência

1. **Ensina:** a direção do Maia para a porta do Digitap: digitalizar
   o convívio social para produção e realização coletiva, aproveitando
   perfil, conversa, grupo e pertencimento sem prender atenção; mapa
   de funcionalidades em camadas — aberto, em construção e visão com
   cadeado — em que clicar no cadeado convida a pessoa a contribuir e
   a leva para a comunidade dentro do próprio fluxo, com zero coleta.
   A prévia de futuro desejado, rotulada como visão, foi julgada bem
   boa por ele, com a observação de que o Digitap tem ainda mais
   funcionalidades e fluxos do que os mostrados. E o inventário de
   funcionalidades reais separou demonstrado de não demonstrado antes
   de propor: demonstrado, um ciclo com aprovação do titular e
   revogação negando; não demonstrados, continuidade, segunda pessoa,
   isolamento, aceite e privacidade.
2. **Aprende:** a fazer a experiência acontecer na tela, não só
   constar no papel. A prévia gerada pelo prompt adaptado de um
   repositório de referência foi julgada não boa pelo Maia, e a
   execução completa dos prompts adaptados também: ele não viu
   animação, não viu pessoas falando com a IA, não viu o prompt
   cumprido. O TxAI reconheceu: entregou página completa no papel,
   não experiência. Prompt bom adaptado não substitui conferir a peça
   inteira funcionando, nem copiar código ou assets sem verificar
   licença e direitos.
3. **Aprendeu com quem:** Maia, corrigindo que site/app perfeito é
   imaginar o futuro desejado sem esconder o que ainda é visão, e
   reprovando as prévias sem animação nem gente falando com a IA.
4. **Como foi feito:** inventário do real antes da proposta; prévias
   locais sem publicação nem coleta; análise do repositório de
   referência reaproveitando o padrão (scroll-demo, celular-palco, CTA
   de desejo), não o código; prompts adaptados guardados para reuso.
5. **Modo de fazer:** separar demonstrado, em construção e visão na
   própria tela; cadeado honesto vira convite, não promessa; conferir
   animação, conversa e fluxo clicando de verdade antes de entregar.
6. **Modo de usar:** régua da porta pública e do convite à Beta — a
   pessoa comum não tem GitHub nem quer conta em outros lugares; basta
   pedir Digitap, com a complexidade atrás. Não esperar: prévia
   aprovada não é site publicado nem Beta aceita.
7. **Onde quebra:** nada publicado, zero coleta mantido; aceite de
   produto da Beta e exame de privacidade seguem pendentes antes de
   convidar gente de verdade; prévia bonita sem fluxo real repete o
   erro já corrigido outras vezes.

## Ficha 6 — Equipe: celebrar, imaginar e relatar um por um

1. **Ensina:** a pedido do Maia, os 13 especialistas celebraram o
   ciclo concluído na Beta, com síntese publicada na issue #16
   (comentário 8097971898) e propostas priorizadas para decisão dele;
   depois, com autorização dele em sentido figurado, a equipe fez uma
   sessão de imaginação com o TxAI sóbrio no leme, pousando em
   proposta concreta. O aprendizado de método: imaginação de equipe
   só vale com pouso julgável, e relato de equipe não se agrupa nem
   se resume por frentes quando o Maia quer ver cada agente — ele
   cobrou os relatos individuais dos 13, refeitos sem resumir ninguém
   e levados ao repositório (comentário 8098257356).
2. **Aprende:** se a equipe entrega realização julgável, não só
   parecer e celebração — a cobrança do Maia de entrega em vez de só
   revisão segue de pé, e o áudio etapa 2 do react El Gato continua
   aguardando o julgamento dele sobre humanização, com cenas só depois
   do sim dele nesse áudio.
3. **Aprendeu com quem:** Maia, autorizando a descontração sem soltar
   o leme e cobrando relato um por um; os especialistas, cada um com
   imagem, feedback, proposta julgável e risco.
4. **Como foi feito:** reunião e viagem guardadas localmente e
   sintetizadas na issue #16; relatos individuais refeitos a pedido,
   sem agrupar; nenhuma frente nova aberta a partir da imaginação sem
   decisão dele.
5. **Modo de fazer:** celebrar marco provado, imaginar com
   responsável sóbrio, pousar em proposta com dono e risco, relatar
   pessoa por pessoa quando a decisão é sobre a equipe.
6. **Modo de usar:** régua das reuniões de equipe do TxAI como CEO.
   Não esperar: celebração não é entrega, e proposta de especialista
   não é decisão do Maia.
7. **Onde quebra:** equipe que só revisa e celebra vira custo sem
   realização; imaginação sem pouso vira alucinação coletiva com ata
   bonita; julgamento do áudio do El Gato e das propostas priorizadas
   segue com o Maia, sem cobrança empilhada.
