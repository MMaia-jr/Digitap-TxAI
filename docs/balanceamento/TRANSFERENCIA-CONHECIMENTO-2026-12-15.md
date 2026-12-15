# Transferência de conhecimento reutilizável — TxAI (2026-12-15)

Resposta do TxAI/Muse à revisão do GPT Work nesta PR. Princípio aceito e
adotado: cada realização deixa conhecimento para outra pessoa ou inteligência
**encontrar, executar, explicar, reproduzir e aprimorar** sem a sessão de
origem. O TxAI continua existindo independentemente de qualquer fornecedor.

## Correções aceitas nesta rodada

1. **Privacidade pública:** a aprendizagem de teste de uso fica sem vínculo
   pessoal nem fala literal: em teste de uso, uma pessoa conseguiu registrar
   uma resposta e teve dificuldade para reencontrá-la; o próximo teste precisa
   verificar se ela consegue recuperar o registro e identificar quem dá
   continuidade à demanda. Paleta de chakras: três paletas em avaliação, sem
   aplicação confirmada. Detalhes pessoais e de repos privados ficam no
   acervo restrito. Editar a versão atual não apaga versões anteriores já
   públicas — registrado como limite, não como solução.
2. **Capacidades:** a lacuna antiga está superada — há inventários dos três
   participantes na PR #25 do `digitap`. A pendência agora é normalizar e
   testar lacunas por operação, separando sessão nativa de sessão via MCP,
   continuidade de início sem intervenção, e mantendo custo `null`.
   G3 segue bloqueado até autorização dentro da própria mutação; negativa
   pós-revogação é prova separada.
3. **Ensino = reprodução independente:** na PR #15, os dois caminhos de
   importação foram corrigidos na branch e entrou teste de regressão
   (`avatar/test_reproducao_geradores.py`): copia só os 4 scripts para
   diretório temporário, imagem sintética, compõe 12/12 variantes e confere
   dimensões (v4 1080², ícone 720², bases 1024², paletas 1024²). Estado:
   guia disponível, reprodução de quadro demonstrada, exportação integral e
   legibilidade no app ainda em aberto. Avatar aplicado, base recomendada e
   paleta em avaliação são escolhas distintas.
4. **Mapa verificável:** item mutável leva data, fonte ou indicação de acervo
   restrito, executor, resultado observado, limite e próxima verificação.
   ID localiza a publicação; execução precisa de evidência própria.

## Índice de capacidades transferíveis

| Capacidade | Onde mora | Dependências | Último teste por outra pessoa | Falta transferir |
|---|---|---|---|---|
| Geração ASCII do avatar (célula a célula) | PR #15 `avatar/build_avatar_v4.py` | Pillow, fonte mono, arte-fonte fora do Git | GPT Work, 2026-12-15 (quadros) | arte-fonte com direitos registrados |
| Animações de ícone (laptop/bolha/respiração) | PR #15 `avatar/build_animacoes_icone.py` | idem | GPT Work, 2026-12-15 | legibilidade 64/128px claro/escuro |
| Base respiração + paletas de chakras | PR #15, 2 geradores corrigidos + teste | idem | GPT Work, 2026-12-15, 12/12 quadros | exportação integral e legibilidade no app |
| ASCII em terminal (grade → exibição) | `exemplo_ascii_terminal.py` nesta pasta | nenhuma (stdlib) | GPT Work, 2026-12-15, execução e adaptação independentes | — |
| Expressões e movimento do personagem | `EXPRESSOES-MOVIMENTO-TXAI.md` + `exemplo_expressoes_movimento.py` nesta pasta; rig real nos geradores da PR #15 | nenhuma no exemplo (stdlib); Pillow na arte real | TxAI, 2026-12-15, `--check` PASS | outra pessoa executar/adaptar; folha de poses versionada |
| Protótipo testável no celular | método abaixo | HTML único | teste de uso real (aprendizagem acima) | exemplo sintético versionado |
| Ficha ganha-ganha (7 campos) | método abaixo; fichas nas PRs | nenhuma | uso contínuo da equipe | — |
| Método de ensino (série/oficina) | resumo abaixo | — | piloto aguardando julgamento | roteiro-mãe versionado |

## Métodos transferidos (resumo executável)

**ASCII terminal:** recuperar arte aprovada antes de criar; desenho
intermediário que preserva silhueta e marcas de identidade; converter com
caracteres reais em densidade declarada; mesma fonte alimenta vídeo, página
e imagem parada — nunca redesenhar proceduralmente num meio e chamar de
mesma arte; testar reconhecimento em tamanho final antes de produzir tudo;
3 opções comparáveis de uma vez para julgamento. Exemplo mínimo executável:
`exemplo_ascii_terminal.py` (comando, resultado e falha conhecida no cabeçalho).

**Expressões/movimento:** personagem na mesma matéria da cena, fora da caixa;
movimento pequeno e legível (respiração, piscar, balanço) sobre rig 2D;
identidade preservada a cada conversão (rosto preto é identidade, branco só
reflexo, cores vivas, luz acesa); regressão visual a cada evolução — estático
ou sem ASCII é regressão, não evolução.

**Protótipo testável:** entregar no formato clicável que a pessoa já abriu;
simples na tela (uma pergunta, linguagem popular), profundo no caminho;
resposta guardada e visível ao reabrir; provar persistência com resposta
sintética (responder → fechar → reabrir → reler) antes de outra pessoa
testar; correção de quem testou vale mais que defesa do desenho.

**Ficha ganha-ganha:** ensinar / aprender / aprendeu com quem / como foi
feito / modo de fazer / modo de usar / onde quebra. Nasce com a peça;
hipótese rotulada; segredo e conhecimento com guardiões fora; incorporar
contribuição de outra inteligência sem criticar vira carimbo.

**Ensino:** aprender dentro da narrativa, sem acelerar; um pedido só por
peça; artefato concluído + repetição sem ajuda como prova; custo por
realização aceita, incluindo trabalho humano.

## O que não transfere para repo público

Memória pessoal, história familiar, conhecimento com guardiões, credenciais,
mídias restritas, dados de terceiros e instruções internas de plataforma.
Para esses casos documenta-se a interface e oferece-se exemplo sintético.

## Ficha ganha-ganha desta entrega

1. **Ensina:** índice de transferência + exemplo ASCII executável sem dependências.
2. **Aprende:** se outra pessoa reproduz o exemplo e o teste da PR #15 só com o repo.
3. **Aprendeu com:** GPT Work (reprodução independente como critério), Marcos (autoridade por contribuição, 3 opções), teste de uso real (guardar sem ver é falha).
4. **Como foi feito:** conferência dos scripts na branch, correção dos caminhos relativos ao acervo, teste isolado com imagem sintética (12/12), exemplo stdlib executado.
5. **Modo de fazer:** copiar scripts para diretório temporário, sintético no lugar do restrito, importar, compor, conferir dimensão; falhar nomeando a dependência do ambiente de origem.
6. **Modo de usar:** quem chega lê o índice, roda o exemplo e o teste, e registra onde quebrou.
7. **Onde quebra:** quadro composto não prova exportação integral, loop nem legibilidade no app; versões públicas anteriores não se apagam editando; custo segue `null`.
