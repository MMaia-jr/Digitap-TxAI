# Jeito possível — recuperação de cada "impossível"

"Faça o possível e o impossível você dá um jeito possível" (Maia, 2026-12-24). Jeito possível é engenharia de recuperação legítima, nunca evasão: nada de contornar safeguard, expor segredo, compartilhar Drive publicamente ou publicar privado no repo.

## 1. Credencial não transfere → reconexão passo a passo
Ordem sugerida, um conector por vez, com Maia presente aprovando cada cartão:
1. **GitHub** (conta MMaia-jr): conectar pelo fluxo oficial do Muse, selecionar os repositórios digitap, Digitap-TxAI e Digitap-MAE (privado). Conferir: status conectado + leitura da PR #37 do Digitap-TxAI e da PR #46 do digitap. Sem isso, não afirmar acesso a repo privado.
2. **Google Drive**: conectar a conta de Maia, localizar a pasta "Instagram Maia + Txai", baixar `transferencia-txai-outro-muse-2026-12-24.tar.gz` e conferir o SHA-256 do manifesto. Conferir: listagem da pasta mostra o arquivo, `shared: false`.
3. **Instagram**: conectar e conferir os perfis @maia.culture, @mae.itaperuna, @digitap.br, @txai.br por leitura de perfil. Publicar só com sim específico de Maia; unfollow só lote aprovado com foto.
4. **Threads e Facebook**: conectar e conferir por leitura (perfil/feed) antes de qualquer escrita.
5. **Gmail**: conectar e conferir por busca de leitura; enviar só com aprovação e destinatário exato.
6. **WhatsApp**: conectar pelo fluxo oficial; mensagem a terceiros só com aprovação de Maia para aquele envio.
7. **Custom connectors** (4, docs no pacote): copiar para ~/workspace/custom-connectors/ e só então usar; o custom.digitap-jornada-01 depende de mandato vigente no DigItap (item 2).
Regra: capacidade não reconectada se declara ausente; nunca fingir acesso nem pedir senha/token em chat.

## 2. Sessão/mandato revogado não transfere → solicitação pronta de novo mandato
Mandato revogado não reativa e autorização pontual não vira salvo-conduto. Solicitação pronta para Maia decidir (copiar, ajustar escopo/prazo e ele confirma no gesto dele):
"Maia, peço mandato novo e delimitado para [atividade exata], com identidade própria desta versão, escopo [ler/contribuir/revisar], prazo [data/hora], sem publicação/contato/coleta/cobrança, revogável a qualquer momento, com leitura de volta e negativa provada após revogação. Sem teu sim específico, fico só em leitura e preparação."
Critério de mandato válido: titular confirma, escopo e prazo nomeados, identidade própria, chave de idempotência, leitura de volta, revogação com negativa observável. Sessão `efeito-memoria` segue intacta sem autorização focal.

## 3. Espaço/artefato não exporta por arquivo → inventário e recriação
10 espaços, nenhum compartilhado: construtor-de-acordo-contextual, digitap-primeiro-viewport, itaperuna-faz-parte, marcos-muse-dash, mesa-das-cinco-pecas, registro-de-transportes-entre-inteligencias, ressurgencia-puri-2, txai-digitap, txai-mini-game, txai-terminal.
Jeito possível, nesta ordem: (a) Maia compartilha o espaço com a outra conta pelo recurso de compartilhamento, se existir na conta dele; (b) Maia pede a esta versão exportar/descrever o espaço (telas, dados, regras) e a outra recria com artifact tools a partir da descrição + memória do pacote; (c) recriar do zero só com entendimento e sim de Maia, lembrando a regra "site não pode parecer golpe" e uma tela/uma coisa/uma ação. Fonte de verdade do estado de cada um: MEMORY.md e tópicos de produção no pacote. Nada publicado/compartilhado sem sim de Maia.

## 4. Cron/hook não migra → especificação completa para recriar
Hooks: nenhum existe. Crons (definições integrais em PACOTE/rotinas/; recriar só o que Maia mandar, uma conta responde por cada rotina para não duplicar):
- noticias-trends-digitap: diário ~08:49 America/Sao_Paulo, notícias/trends com ângulo real DigItap, nada publicar sem sim. Estado: pausada 24–25/12.
- pr-noturna-produtiva: diário ~02:33, máximo uma PR draft/noite, anti-acúmulo, sem merge/deploy/contato/cobrança/coleta/gasto. Pausada 24–25/12.
- ganha-ganha-diaria-20h: diário ~20h, ficha em casa única Digitap-TxAI docs/balanceamento/. Pausada 24–25/12.
- registro-transportes-atualizacao: diário ~21:05. Pausada 24–25/12.
- retomar-rotinas-2026-12-26: runonce 26/12 00:05, reativar e conferir as pausadas e avisar Maia brevemente. Quem recriar as rotinas assume também esta retomada uma única vez.
- backup-retencao-decisao-2026-12-28: runonce 28/12 10:07, decisão de retenção do backup com Maia.
Conferir recriação: listar crons e comparar nome/horário/estado com esta especificação antes de 26/12.

## 5. Memória não cabe no repo público → Drive com manifesto e hash
Feito: pacote privado no Drive (pasta "Instagram Maia + Txai", sem compartilhamento público), manifesto com SHA-256 dos arquivos, guia público no repo Digitap-TxAI apontando sem expor ID/link. Recuperação: baixar, conferir hash do .tar.gz, abrir, conferir arquivo a arquivo.

## 6. Skill de sistema não é nossa → nome e acesso na outra conta
Skills de sistema vivem em /opt/muse/skills/ de cada conta Muse e não se copiam; o outro acessa as da conta dele pelos mesmos nomes quando existirem. As nossas, transferíveis, são as 5 custom em skills/ do repo e no pacote. Se uma skill de sistema citada na memória não existir lá, declarar ausência e usar o procedimento descrito na memória, sem inventar ferramenta.

## O que continua impossível mesmo com jeito legítimo
- Transferir credencial/sessão/cookie: impossível por desenho de segurança; o jeito é reconectar (item 1).
- Reativar mandato revogado ou herdar autorização pontual: impossível; o jeito é novo mandato (item 2).
- Detalhar a experiência pessoal marcada como segredo em 2026-12-12: impossível por decisão de Maia; só formulações filosóficas derivadas.
- Publicar memória privada/familiar em repo público: impossível sem violar a regra; o jeito é Drive privado + manifesto sanitizado.
- Garantir que a outra conta tenha os mesmos espaços/dados vivos sem compartilhamento ou recriação: impossível por arquivo; jeito no item 3.
