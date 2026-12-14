# MÃE × DigItap × TxAI — Confluência de infraestrutura e organização popular
**Investigação autorizada em 14/12/2026 · v1.2 · Atualização de resultado sintético reportado pelo TxAI · JUR-01 (triagem preventiva)**

> **Conclusão atualizada após a revisão [TxAI na PR #14](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7709539980):** reutilizar a engenharia do DigItap **não exige compartilhar o banco de dados**. **A — Markdown/CSV é parte permanente do acervo do MÃE** (não simples fallback); para **dados identificáveis, C — armazenamento segregado com a mesma engenharia** é a opção de referência, sujeita a governança, custo e testes de segurança. **B — banco compartilhado com isolamento lógico não é o caminho presumido** e só pode ser reconsiderado com demonstração abrangente de autorização em todas as superfícies. A primeira prova de produto é exclusivamente sintética, em ambiente descartável, com regras de PASS/FAIL registradas antes de executar. Nada disso representa autorização de coleta ou parceria formal.

## 1. Pergunta, valor e continuidade do que já foi decidido

**Pergunta prática:** o MÃE consegue investigar, distribuir tarefas, revisar fontes e fazer devolutivas com menos perda de contexto aproveitando o que o DigItap desenvolveu, sem entregar a uma terceira iniciativa o controle de moradores e de sua memória?

**Partida concreta:** um trabalho MÃE × TxAI × DigItap produzido nesta data já escolheu **acessos e serviços interrompidos pelas chuvas** como recorte candidato e indicou a nota pública do IFF de 24/01/2020 sobre o acesso ao campus pela BR-356. Não repetir apuração nem tratar a ocorrência histórica como alerta atual. O exemplo distrital em Boa Ventura **não identifica ainda um trecho específico comprovado**. A pauta editorial acordada na PR #14 permanece **alertas oficiais primeiro; acessos que alagam depois**, com fonte revisada e aprovação própria antes de publicar.

**Outros compromissos que permanecem:** a CV-001 de IPTU é documental e em verificação, **sem pedido à Câmara**, por decisão expressa do MÃE. O estudo do MAB é aprendizagem opcional, sem poder de veto sobre o MÃE. O movimento precisa de participação e formação, não só software. Marcos se disponibilizou para guardar registros; Mekya é suplente de moderação; horas, relatoria e canal protegido ainda não estão fechados. Nenhum teste com moradores está autorizado.

## 2. Fontes efetivamente consultadas e grau de evidência

**C = código/fonte diretamente lida; M = metadado operacional consultado em modo somente leitura; R = resultado do executor em PR (não reproduzido nesta investigação); H = proposta ou hipótese.**

| Capacidade | Evidência e localizador | Limite da conclusão |
|---|---|---|
| **Biblioteca de Ações** | **C:** [catálogo de roteiros existente](https://github.com/MMaia-jr/digitap/blob/main/src/lib/actions/catalog.ts), incluindo roda de escuta, organização coletiva e mapeamento de recursos; [página da Biblioteca](https://github.com/MMaia-jr/digitap/blob/main/src/app/biblioteca-acoes/page.tsx). | Roteiro útil não comprova encontro realizado, aceitação popular ou integração com o Caderno Vivo. |
| **Memória Viva** | **C:** [leitura e apresentação](https://github.com/MMaia-jr/digitap/blob/main/src/lib/memory/read.server.ts) possuem versão, fonte, limites, vínculos de projeto, visibilidade e verificação de hash. | O leitor público atual não prova leitura privada para MÃE nem exportação independente. |
| **Identidade, projetos e atividades** | **C/M:** código de publicação distingue pessoa, coletivo informal e organização ([domínio de publicação](https://github.com/MMaia-jr/digitap/blob/main/src/lib/activities/publication.ts)); catálogo dos bancos contém tabelas para projetos, vínculos, necessidades, evidências e memórias. | Ter tipos e tabelas não significa ter um tenant MÃE funcional ou autorização por organização demonstrada ponta a ponta. |
| **Supabase** | **M:** dois projetos do DigItap ativos examinados em 14/12/2026, cada um com 39 tabelas no esquema público e RLS habilitada. Há armazenamento com buckets privados em ambos. | RLS ativada não comprova segurança de qualquer rota de servidor ou acesso via papel privilegiado; configuração específica e provas negativas devem ser feitas fora deste documento público. Nenhum conteúdo pessoal do banco foi lido. |
| **Conexão PostgreSQL** | **C:** [src/lib/database.server.ts](https://github.com/MMaia-jr/digitap/blob/main/src/lib/database.server.ts) mostra uso de pool servidor, validação de endpoint, conexão TLS em produção e transações. | Não equivale a dizer que toda operação aplica a autorização necessária por usuário, organização e finalidade. |
| **Hylo: cooperação privada em laboratório** | **R:** o Muse realizou leitura remota de tarefa e contribuição pela ponte experimental [G2 — PR #25](https://github.com/MMaia-jr/digitap/pull/25#issuecomment-7692066186). | **PASS somente no recorte de leitura.** Não representa aplicativo de campo homologado. |
| **Gravação por agente e recuperação** | **R:** [G3 revisão independente](https://github.com/MMaia-jr/digitap/pull/25#issuecomment-7692232689) reproduziu três regressões de contrato com mocks; [revisão posterior](https://github.com/MMaia-jr/digitap/pull/25#issuecomment-7701054198) mantém escrita remota bloqueada; [W1 do Work](https://github.com/MMaia-jr/digitap/pull/25#issuecomment-7701484749) ainda carece de leitura própria com identidade exclusiva. | Código experimental, teste local e prova remota são estágios diferentes. Não ativar escritor, ampliar ACL nem assumir G3/W1 aprovados. |
| **TxAI / Muse** | **R:** histórico de contribuições, formação e revisão técnica nas PRs. | Não tem acesso automático a relatos, contas ou dados pessoais do MÃE. |

**Segurança operacional (JUR-01):** verificadores de configuração apontaram itens que merecem revisão dentro da equipe técnica, incluindo políticas de acesso e autenticação. Não publicar na campanha ou reproduzir detalhes de infraestrutura na PR pública. A ausência de política numa tabela com RLS pode ser mecanismo legítimo de negação por padrão; não representa prova de vazamento. A superfície de servidor precisa de avaliação específica. Documentação oficial: [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security) e [Storage privado](https://supabase.com/docs/guides/storage/buckets/fundamentals).

## 3. Três formas de aproveitar o DigItap sem sacrificar autonomia

| Caminho | O que reutiliza | Benefício | Risco ou custo | Avaliação |
|---|---|---|---|---|
| **A — Markdown/CSV controlado pelo MÃE** | Modelo de fichas, Biblioteca e normas de memória, independentemente de sistema integrado. | Portabilidade, auditabilidade e acervo legível sem plataforma; serve à organização popular já. | Trabalho manual de coordenação e de retomada. | **PERMANENTE**, com ou sem DigItap; não é apenas plano de contingência. |
| **B — Mesmo serviço e banco DigItap, isolamento lógico do MÃE** | Identidade, serviços, persistência e componentes existentes. | Menor duplicação em tese. | Superfícies de autorização e metadados são interdependentes: servidor privilegiado, buscas, exportação, notificações, anexos, histórico, backup, restauração e remoção. Prova apenas de RLS ou leitura não basta. | **NÃO É PRESUNÇÃO para dados identificáveis**; apenas alternativa de comparação sintética, condicionada a inventário de superfícies, seus revisores e provas negativas completas. |
| **C — Tecnologia DigItap em banco/projeto segregado do MÃE** | Mesmos componentes, código, operação e critérios de prova, com persistência separada. | Reduz exposição cruzada e facilita backup, exportação, recuperação, eliminação e saída institucional sob governança do MÃE. | Exige configuração, manutenção, decisão de identidade e teste real de restauração/eliminação; segregação não substitui autenticação, autorização ou LGPD. | **DESTINO PRESUMIDO para dados identificáveis**, ainda sem implantação/autorização e condicionado a segurança e governança comprovadas. |

**Direção após a crítica:** DigItap pode compartilhar produto, experiência, software, suporte e aprendizado **sem compartilhar o banco físico do MÃE**. Markdown/CSV (A) permanece, mesmo quando houver banco; C é padrão proposto para dados identificáveis; B não é adotado por conveniência sem prova mais forte que simples RLS, sobretudo nos caminhos de servidor privilegiado. A comparação de custo ainda precisa ser medida — não afirmar que C é grátis nem que B já é seguro. Um banco segregado também exige controle de acesso, backups, logs, resposta a incidente e responsável humano.

## 4. O experimento mínimo que interessa ao movimento

**Nome provisório:** Jornada MÃE-01 — da pergunta à devolutiva. **Ensaio com pré-registro de critérios PASS/FAIL em ambiente descartável e autorizado, sem tocar produção/beta, sem cadastro de moradores, formulário público ou registro real.** O experimento NÃO é migração e NÃO define banco compartilhado como arquitetura futura.

**Dados:** duas fichas **inteiramente sintéticas**, rotuladas assim, sem nomes de moradores, endereço de domicílio, imagem de vítima, documento fiscal, crianças, geolocalização privada ou conteúdo de WhatsApp.

**Papéis fictícios:** (1) responsável MÃE pela guarda; (2) colaborador MÃE com permissão limitada; (3) usuário de outra organização que **não pode consultar nenhuma ficha privada do MÃE**. Quando efetuar o ensaio, autenticações devem ser individuais, revogáveis e criadas por mecanismo aprovado, sem credenciais no GitHub.

**Fluxo a demonstrar:**
1. Criar ficha sintética com pergunta, território genérico, fonte, grau de verificação, limite, versão e próxima ação.
2. Um segundo usuário autorizado recupera a ficha em outra sessão, entende a evidência, altera o estado no escopo permitido e registra decisão e devolutiva sem perder o histórico.
3. O terceiro, o não autenticado e um colaborador revogado **não podem listar, buscar, ler por ID conhecido, alterar, baixar anexo, exportar, receber notificação/menção nem inferir pela contagem ou agregado** o registro. Testar em sessão aberta, nova sessão, papel distinto e operação concorrente com revogação, incluindo tentativa de escrita que inicia antes e conclui depois de uma revogação efetivada.
4. Registrar também **negação de escrita** sem efeitos colaterais, inclusive notificações, menções e registros derivados. Não fazer retry automático quando uma resposta de gravação for incerta.
5. Exportar **integralmente** fichas, fontes, versões, tarefas e decisões em formatos abertos; pessoa que não participou do ensaio deve reabrir e compreender o material **sem acesso ao DigItap**.
6. Executar **a mesma tarefa** no DigItap e no Markdown/CSV permanente; medir tempo, erros, dúvidas e custo de retomada, sem presumir superioridade do aplicativo.
7. Descartar dados, usuários e serviços sintéticos ao final da janela autorizada, com registro do descarte; não misturar ambientes nem deixar acesso experimental em aberto.

**Aceite pré-registrado, sem maquiagem:** **PASS somente se TODOS**: (a) segunda identidade autorizada recupera e altera duas fichas com autoria/versões íntegras; (b) todas as operações de terceiro/não autenticado/revogado são negadas, inclusive contagem, notificação e anexos; (c) revogação impede novas ações em sessão antiga e nova e impede que operação concorrente conclua gravação após revogação efetivada; (d) escrita negada não produz efeitos derivados nem duplicação sob resposta incerta; (e) exportação é completa e legível para pessoa externa ao ensaio; (f) documentação e descarte não deixam dado, credencial ou serviço experimental exposto; (g) comparação com Markdown mede esforço/erro sem confundir uso da plataforma com ganho comunitário. **FAIL imediato** diante de acesso de terceiro, revogação ineficaz, exportação incompleta ou histórico alterável sem rastro. **PASS sintético não é certificado duradouro:** para dado real ainda são necessários inventário de superfícies, revisor responsável por cada mudança, backup/restauração e requisitos JUR-01/LGPD. Um teste de resposta da API não basta para declarar recuperação ou autoria.

**O que a investigação NÃO executou:** não criou usuários, projeto, tabela, bucket, policy, serviço, integração com Hylo ou canal; não testou bypass; não carregou informação de morador; não gerou cobrança ou compromisso de infraestrutura. Só leitura de documentação, código e metadados já disponíveis.

## 5. Valor de cada iniciativa — verificável, sem apropriação

| Beneficiário | Resultado que deve receber | Limite inegociável |
|---|---|---|
| **MÃE** | Fichas que ajudam a acompanhar alertas, acessos, ações de prevenção, respostas e responsabilidades; capacidade de sair com seu acervo. | Controle do conteúdo, das prioridades e dos dados; sem obrigação de adotar produto. |
| **DigItap** | Prova de um processo real de continuidade de conhecimento e colaboração em outra organização; regressões que fortalecem o produto. | Sem posse automática dos relatos, dos contatos ou da marca MÃE; não tratar moradores como dados de treinamento. |
| **TxAI** | Possibilidade de orientar a investigação e avaliar se pessoas aprendem o método e conseguem repeti-lo. | Sem leitura automática de dados sensíveis, impersonação, credenciais coletivas ou direito de publicar. |

**Esforço:** o estudo interno anterior estimou 18–24 horas de equipe para o **piloto editorial e documental de acessos** (8–10h MÃE, 4–6h TxAI, 6–8h DigItap). **Não é orçamento de integração segura** e não inclui as correções técnicas ainda necessárias. Custo financeiro incremental e limites do plano de infraestrutura **não foram apurados** nesta etapa. Não existe receita, contrato, licenciamento ou compensação aprovada. A participação de moradores, quando houver, é voluntária e deve ter condições materiais de acesso debatidas.

## 6. Governança e revisão jurídica preventiva (MÃE-JUR-01)

- **Decisão própria:** MÃE define finalidade, seleção de prioridades, pessoas autorizadas, revisão editorial, divulgação, prazo e possível encerramento. DigItap é uma hipótese de suporte técnico e TxAI de pesquisa/formação; isso **não anuncia parceria** nem transfere representatividade.
- **Responsabilidade pelos dados:** antes de qualquer tratamento identificável, definir em documento próprio quem exerce funções de controlador/operador no arranjo concreto, considerando que o MÃE ainda busca CNPJ, as finalidades, os canais de atendimento, a base legal, o fluxo de acesso e eventuais suboperadores. O mesmo fundador atuar em projetos diferentes não elimina essa separação. [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm).
- **Acesso mínimo e armazenamento:** destino presumido para identificáveis é **banco segregado sob governança do MÃE, com infraestrutura e componentes compartilháveis do DigItap**; separar identificadores pessoais das fichas; MFA/acesso individual para operadores; backup, restauração, eliminação, retenção, revogação e logs testados; exportação Markdown/CSV/JSON compatível com o acervo permanente. Não enviar dados de moradores a IA sem finalidade, base legal e salvaguardas. **Definir suplente de guarda e relatoria**, além da suplência já confirmada de moderação.
- **Residência dos dados:** os projetos atuais do DigItap estão hospedados em regiões distintas, incluindo fora do Brasil. Isso exige examinar o fluxo e as regras aplicáveis de transferência internacional, se um dia forem tratados dados reais. A localização da região, isoladamente, não garante nem afasta conformidade. [Resolução ANPD 19/2024](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024).
- **JUR-01 e evidências:** fatos, inferências, relatos, estimativas e lacunas separados; dados e localização exata de moradores fora de repositórios e mapas públicos; preservar origem/data/versão das fontes e das correções. Não afirmar que um evento antigo representa risco atual.
- **Humanos:** Marcos disponível para guarda; Mekya confirmado pelo responsável como suplente de moderação, **sem autorização automática de leitura de dados privados**. Relatoria, horários e substituição técnica continuam pendentes.
- **Teste com moradores continua FECHADO** até: proteção verificada, canal individual protegido, aviso/base legal, responsabilidades e capacidade de devolutiva, revisão do JUR-01, aprovação humana específica e condições de participação para sede/distritos.
- **Sem marcas ou compromisso involuntário:** nada de usar logo ou alegar chancela do MAB, do TxAI ou do DigItap no Instagram sem decisão/licença correspondente. Sem contato à Câmara sobre IPTU, por decisão expressa. Nenhum gasto, parceria, uso comercial ou treinamento de IA inferido da pesquisa.

**Triagem:** baixo risco para este relatório conceitual e fontes públicas; risco potencial elevado em qualquer coleta identificável sem controles. Esta etapa não equivale a parecer jurídico ou homologação de segurança.

## 7. Portões de execução, sem transformar estudo em burocracia

| Portão | Entrega verificável | Estado em 14/12/2026 |
|---|---|---|
| **P0: pesquisa de confluência** | Matrizes de evidência, arquitetura, riscos, fluxo de teste e limites. | **ENTREGUE** neste documento. |
| **P1: escolha humana** | Autorização limitada ao ensaio sintético, ambiente descartável, sem contato ou dado real. | **AUTORIZAÇÃO REPORTADA** no [relatório do TxAI](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7709650191), sem equivaler a autorização de implantação. |
| **P2: prova técnica isolada** | Duas fichas fictícias; negativas em todas as superfícies, concorrência na revogação, efeitos colaterais nulos, exportação externa, comparação Markdown e descarte comprovado. | **23/23 PASS RELATADOS EM SQLite DESCARTÁVEL** para recorte efetivamente implementado: fichas, três identidades simuladas, acesso e negativas em rotas básicas, revogação/concorrência, exportação e descarte. **NÃO É teste do DigItap em produção, de Supabase/Hylo, de anexos/notificações/backups, nem reproduzido independentemente neste registro.** |
| **P3: comparação com método manual** | Medir tempo/erros e utilidade real ao movimento; descartar o que complica. | **COMPARAÇÃO QUALITATIVA RELATADA**: Markdown mais simples/rápido em quatro passos, sem ACL/revogação/autoria controladas pelo produto; SQLite com permissões/rastro, maior custo de operação. **Não foram apresentados tempos cronometrados nem teste de utilidade com usuários.** |
| **P4: participação e dados reais** | Canal privado, regras, base legal, segurança testada, decisão coletiva, autorização de convite. | **BLOQUEADO** até condições completas. |

### Resultado do ensaio MÃE-01 e fronteira de validade (14/12/2026)

**Fonte:** [TxAI — relatório do ensaio sintético, comentário 7709650191](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7709650191). Esta é **evidência reportada pelo executor**, não reexecução independente nem auditoria do código `ensaio.py` e do arquivo `PRE-REGISTRO.md`, que não foram inspecionados nesta atualização.

- **Ambiente:** SQLite temporário, local, segregado e descartado ao fim; papéis A, B e C simulados; **duas fichas fictícias**. Não houve alteração em Supabase de produção/beta, Hylo, contas reais, nem coleta ou contato.
- **Execução:** primeiro registro de 22/23 por asserção incorreta do instrumento sobre presença de ID no histórico exportado; asserção ajustada e **execução integral repetida = 23/23 PASS relatados**. Preservar ambos os resultados; não atribuir erro a vazamento sem prova.
- **Cobertura positiva relatada:** B recupera em sessão nova e altera com histórico A v1 → B v2; C e anônimo negados em listagem, leitura por ID, alteração, contagem e exportação; escrita negada sem efeito ou duplicação; B revogado em sessão aberta/nova; operação iniciada antes e concluída após revogação **não gravou** no modelo; exportação Markdown/CSV legível e descarte confirmado.
- **Limite não negociável:** o roteiro prévio mencionava superfícies como anexos, notificações, busca, backup/restauração, eliminação, identidade real e concorrência física multiusuário. **Não estão demonstradas nesse SQLite local**, que não testa o produto DigItap integrado nem provas de ambiente Supabase/Hylo. Não declarar **PASS de todas as superfícies** com base apenas em 23/23 do subconjunto.
- **Comparação com Markdown:** análise qualitativa do executor, não cronometragem independente; o Markdown/CSV do MÃE permanece **PERMANENTE**. Banco **SEGREGADO** segue destino presumido para eventual dado pessoal **após** outras provas e decisão específica.
- **Estado jurídico:** nenhuma pessoa atingida foi cadastrada; não há canal, política de guarda, base legal ou publicação aprovada por este ensaio. **P4 PERMANECE BLOQUEADO.**

**Próximo resultado delimitado (não outra investigação genérica):** (1) registrar o **inventário de superfícies e responsáveis** para uma implantação segregada — autenticação, rotas servidor e papéis privilegiados, dados e anexos, exportação, metadados/notificações, backups/restauração, retenção/eliminação, logs e revogação; (2) distinguir implementação DigItap real de ensaio SQLite; (3) confirmar guardião substituto, relatoria, finalidade e capacidade de devolutiva; (4) só então submeter uma proposta limitada de canal protegido, **sem** liberar relatos de moradores por inferência. **Não ativar escrita G3 do Hylo ou criar serviços sem autorização.**

A revisão TxAI que orientou a arquitetura v1.1 está em [7709539980](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7709539980). Esta v1.2 é **registro de evidência e limites**, não modificação do produto.

**Regra de continuidade:** a pauta de alertas, o mapeamento de acessos e as fichas documentais do MÃE prosseguem mesmo que o DigItap não entregue a integração. A tecnologia existe para apoiar a organização, e não o contrário.
