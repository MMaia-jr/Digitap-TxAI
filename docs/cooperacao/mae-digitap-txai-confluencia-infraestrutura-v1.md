# MÃE × DigItap × TxAI — Confluência de infraestrutura e organização popular
**Investigação autorizada em 14/12/2026 · v1 · Trabalho para deliberação do MÃE · JUR-01 (triagem preventiva)**

> **Conclusão:** a reutilização de tecnologia do DigItap é uma hipótese com suporte em código e infra já existentes. Não se deve equiparar isso a um espaço privado do MÃE pronto para moradores, nem a parceria institucional formal. O primeiro resultado deve ser um **ensaio com dados exclusivamente sintéticos**, reversível, que comprove autorização, retomada da tarefa e exportação.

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
| **A — Markdown/CSV controlado pelo MÃE** | Modelo de fichas, Biblioteca e normas de memória, independentemente de sistema integrado. | Funciona já; maior portabilidade; baixo acoplamento. | Trabalho manual de coordenação e de retomada. | **Fallback permanente**, mesmo que o piloto tecnológico pare. |
| **B — Mesmo serviço e banco DigItap, isolamento lógico do MÃE** | Identidade, serviços, persistência e componentes existentes. | Menos infraestrutura duplicada e uma experiência integrada. | Falha na autorização de um serviço ou papel privilegiado pode alcançar outros grupos; exige testes de leitura, escrita, listagem, busca, exportação, anexos e revogação. | **Hipótese preferida para ensaio sintético**, não dados reais ainda. |
| **C — Tecnologia DigItap em banco/projeto segregado do MÃE** | Mesmos componentes, código, operação e critérios de prova, com persistência separada. | Menor impacto cruzado em caso de erro de tenant; facilita saída institucional. | Mais deploy e manutenção; identidade compartilhada ou separada precisa decisão. | **Opção forte para dados identificáveis** se B não provar isolamento suficiente ou a governança exigir separação. |

**Escolha não binária:** usar DigItap não significa obrigatoriamente colocar os dados na *mesma base física*. Compartilhar produto, identidade de experiência, software e conhecimento pode coexistir com armazenamento isolado. Se a tecnologia não trouxer ganho mensurável, o MÃE conserva A.

## 4. O experimento mínimo que interessa ao movimento

**Nome provisório:** Jornada MÃE-01 — da pergunta à devolutiva. **Sem criação de cadastro, formulário público ou registro real.**

**Dados:** duas fichas **inteiramente sintéticas**, rotuladas assim, sem nomes de moradores, endereço de domicílio, imagem de vítima, documento fiscal, crianças, geolocalização privada ou conteúdo de WhatsApp.

**Papéis fictícios:** (1) responsável MÃE pela guarda; (2) colaborador MÃE com permissão limitada; (3) usuário de outra organização que **não pode consultar nenhuma ficha privada do MÃE**. Quando efetuar o ensaio, autenticações devem ser individuais, revogáveis e criadas por mecanismo aprovado, sem credenciais no GitHub.

**Fluxo a demonstrar:**
1. Criar ficha sintética com pergunta, território genérico, fonte, grau de verificação, limite, versão e próxima ação.
2. Um segundo usuário autorizado recupera a ficha em outra sessão, entende a evidência, altera o estado no escopo permitido e registra decisão e devolutiva sem perder o histórico.
3. O terceiro, o não autenticado e um colaborador revogado **não podem listar, buscar, ler, alterar, baixar anexo nem exportar** o registro. Repetir com ID conhecido, nova sessão e papel distinto; testar operação iniciada em concorrência com revogação.
4. Registrar também **negação de escrita** sem efeitos colaterais, inclusive notificações, menções e registros derivados. Não fazer retry automático quando uma resposta de gravação for incerta.
5. Exportar fichas, fontes, versões, tarefas e decisões em formatos abertos, reabrindo o resultado **sem acesso ao DigItap**.
6. Comparar os resultados e o esforço com fichas Markdown/CSV que o MÃE já consegue utilizar.

**Aceite sem maquiagem:** (a) nenhum acesso de terceiro; (b) revogação testada e eficaz; (c) integridade dos dados e autoria verificadas; (d) segunda sessão recupera trabalho suficiente para continuidade; (e) exportação integral testada; (f) nenhum dado ou segredo em PR, logs públicos ou ferramentas de IA; (g) esforço adicional justificado por utilidade para o MÃE. Caso de isolamento que falha = **FAIL, bloquear migração de dados reais**. Um teste de resposta de API não basta para declarar recuperação/autoria.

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
- **Acesso mínimo e armazenamento:** separar identificadores pessoais das fichas documentais; MFA e acesso individual para operadores; guarda/backup/recuperação e política de retenção e eliminação definidas; revogação e log de alterações testados; exportação como requisito; não enviar dados de moradores para modelos de IA sem finalidade, base legal e salvaguardas.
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
| **P1: escolha humana** | MÃE decide se aprova **somente ensaio sintético**, recorte e papéis. | **PENDENTE**: investigação não é autorização de implantação. |
| **P2: prova técnica isolada** | Duas fichas fictícias, acesso correto e negativas, revogação, segunda sessão e exportação. | **NÃO EXECUTADO**. |
| **P3: comparação com método manual** | Medir tempo/erros e utilidade real ao movimento; descartar o que complica. | **NÃO EXECUTADO**. |
| **P4: participação e dados reais** | Canal privado, regras, base legal, segurança testada, decisão coletiva, autorização de convite. | **BLOQUEADO** até condições completas. |

**Próxima tarefa de revisão delimitada ao TxAI/DigItap:** indicar o menor caminho existente para registrar e recuperar uma ficha **sintética**, quais endpoints e papéis de servidor seriam usados e quais verificações negativas precisam ser adicionadas; **não abrir writer G3**, não duplicar o trabalho do Codex ou uma nova Memória Viva e não alterar ambiente sem autorização. O estudo serve para decidir **se** executar o teste, não como autorização de execução.

**Regra de continuidade:** a pauta de alertas, o mapeamento de acessos e as fichas documentais do MÃE prosseguem mesmo que o DigItap não entregue a integração. A tecnologia existe para apoiar a organização, e não o contrário.
