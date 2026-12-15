# MÃE — Inventário de capacidade real | versão 0.3 (para preenchimento interno)
**14/12/2026 · Registro de funções e pendências. Ensaio técnico sintético local 23/23 PASS relatado na PR #14; nenhuma coleta com moradores autorizada.**

**Objetivo:** saber quem efetivamente consegue *organizar, formar e sustentar* um primeiro ciclo do Caderno Vivo/Diagnóstico Vivo do MÃE. **Não é organograma, escala de trabalho, nomeação definitiva nem anúncio de compromisso.** Horas concretas não foram fornecidas. O responsável confirmou Mekya para suplência de moderação e informou que **seu pai aceitou atuar como suplente de guarda**. **Aceite informado pelo responsável em 14/12/2026**: a pessoa indicada aceitou a função, mas a simulação, a capacidade operacional, escala e regras de acesso ainda não foram demonstradas. Aceite não concede credencial nem acesso a dados reais.

## Capacidades existentes e lacunas

| Função necessária | Estado conhecido | Horas/semana sustentáveis | Quem substitui? | Se faltar |
|---|---|---|---|---|
| Escolha da pauta e autorização editorial | MÃE decide coletivamente; representante responsável por aprovações a explicitar. | **Não informado** | **Não definido** | Não divulgar decisões como aprovadas. |
| Moderação/escuta | **Marcos indicado** como moderador do primeiro teste. Horas ainda não quantificadas. | **Não informado** | **Mekya — suplência confirmada pelo responsável**; horários/cobertura ainda não dimensionados | Sem cobertura real no ciclo, não abrir teste com moradores. |
| Suplência efetiva de moderação e devolutiva | **Confirmação expressa do responsável do MÃE de que Mekya pode assumir a moderação quando necessário.** Escala, capacidade operacional prática e acesso autorizado a registros continuam por definir. | **Não informado** | **Outros apoiadores possíveis**, não designados | Confirmar cobertura e responsabilidades antes de convidar moradores. |
| Apoio humano adicional eventual | Outros apoiadores são possíveis. **Pai do responsável aceitou a suplência de guarda, conforme relato do responsável do MÃE**; treinamento, cobertura e simulação ainda pendentes. | **Não informado** | **Não definido** | Não tratar aceite como credencial ou escala operacional pronta. |
| Registro de decisões e divergências (relatoria) | **Pessoa não designada**. Diferenciar relator de quem modera, quando possível. | **Não informado** | **Não definido** | Não realizar roda com registro insuficiente. |
| Checagem de documentos e edição de fichas públicas | **GPT e TxAI** já contribuíram com pesquisas e documentação; não equivalem a cobertura humana de serviços ou guardiões de dados. | **Capacidade variável, não mensurada** | Revisão humana MÃE pendente | Continuar só trabalho documental não sensível, sem publicação automática. |
| Devolutiva por contribuição (proposta até 7 dias) | **Responsável e capacidade não definidos**; não atribuir prazo a morador sem cobertura real. | **Não informado** | **Não definido** | Não receber contribuições; pausar entradas se houver atraso ou risco. |
| Guarda/privacidade e exclusão de registros pessoais | **Marcos guarda principal; seu pai aceitou ser suplente, segundo confirmação do responsável do MÃE em 14/12/2026**. Procedimento de substituição, escala, simulação com material fictício, credenciais individuais e segurança real **ainda não verificados**; nenhum dado identificável de moradores vai ao GitHub/TxAI/DigItap por padrão. | **Não informado** | **Pai aceitou; simulação de ausência ainda pendente** | Não coletar dados pessoais até cobertura e ambiente protegidos e aprovados. |
| Logística e inclusão de distritos (horário, deslocamento, acessibilidade) | **Não designada**. WhatsApp do MÃE existe, mas não é canal público para relatos identificáveis. | **Não informado** | **Não definido** | Não confirmar encontro/convite. |

## Como preencher sem expor horários pessoais

**Para cada função**, responsáveis precisam informar **em ambiente interno**: (a) aceito ou não; (b) horas realistas por semana e por ciclo; (c) limite de contribuições que consegue acompanhar; (d) quem substitui e confirma aceite; (e) o que será pausado se a pessoa se afastar. **Registrar aqui apenas status agregado** (capacidade confirmada / não confirmada), nunca dados de contato, horários específicos, localização residencial ou relatos de moradores.

**Verificação objetiva antes de convite:**
- [ ] **Disponibilidade por ciclo e cobertura prática** de Marcos e Mekya dimensionadas. O responsável já confirmou Mekya como substituto possível, mas não há escala/hora definida.
- [ ] **Guarda principal disponível (Marcos), aceite do pai como suplente informado pelo responsável**; falta testar a substituição com o kit sintético já preparado, designar relator e definir controle de acesso, retenção e exclusão. **Sem credenciais de produção ou dados reais no ensaio.**
- [ ] Canal individual seguro e texto de finalidade/consentimento aprovados.
- [ ] Carga de trabalho e limite de entradas compatíveis com devolutivas prometidas.
- [ ] Formato acessível para sede e distritos, sem custos/estrutura supostos.
- [ ] Revisão JUR-01 e **autorização expressa do MÃE** para o teste fechado.

**Portão atual: NÃO ABRIR teste com moradores, coleta ou convite.** Mekya está indicada para suplência de moderação e **o pai do responsável aceitou a suplência de guarda, conforme informado pelo usuário**; **a simulação de ausência ainda não foi realizada/confirmada**. Marcos está disponível para guarda principal. Faltam horas/cobertura real, relator, ambiente/canal com permissões verificadas, base legal e aviso aos participantes, retenção/exclusão e autorização comunitária específica. A [Jornada MÃE-01](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7709650191) relatou **23/23 PASS apenas em ambiente local SQLite sintético e descartável**, sem homologação do sistema real. O estudo histórico e a documentação do Caderno Vivo **continuam**, independentemente do MAB.

## Arquitetura candidata, não implantada

O responsável perguntou sobre **banco de dados protegido**. Opção para análise: **projeto de Supabase dedicado exclusivamente ao MÃE**, com PostgreSQL e RLS em toda tabela exposta, autenticação individual e MFA para operadores, Storage privado para documentos, separação lógica entre identificação/contato e fichas documentais (IDs pseudonimizados), trilha de alterações, backup/recuperação testados, retenção e descarte por finalidade. **Não reutilizar por padrão a base do DigItap ou do TxAI nem integrar dados pessoais com seus agentes.**

**Direção arquitetural atual:** Markdown/CSV é **permanente**; a tecnologia DigItap pode ser reutilizada, mas **armazenamento segregado é a referência para futuros dados identificáveis**, não banco físico compartilhado por padrão. O [mapa de 12 superfícies](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7709747510) prioriza guarda e substituição. **Status: PROPOSTA TÉCNICA, NÃO APROVADA PARA IMPLANTAÇÃO OU DADO REAL.** Nenhum projeto, tabela, formulário, conta de morador ou compartilhamento de dados foi criado em decorrência desta nota. Configuração exige escolha institucional, testes de permissões, revisão JUR-01/LGPD e autorização do MÃE. Para testar, usar exclusivamente dados fictícios. O GitHub pode conter documentação técnica **sem** nomes, telefones, endereços, localização de residências, documentos, tokens ou segredos.

## Próxima ação proporcional
1. **O aceite do suplente de guarda foi informado pelo responsável; executar a simulação humana prevista no [kit da PR #14](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7709892603) usando somente duas fichas fictícias.** Verificar que o suplente consegue localizar, compreender e retomar o acervo sem auxílio do guardião; anotar dificuldades como problemas do roteiro, não da pessoa. Não fornecer dados pessoais ou credenciais reais. Depois dimensionar cobertura de guarda/moderação e escolher relator.
2. O inventário permanece **rascunho** até a equipe preencher os dados internos e conferir substituições.
3. Só depois avaliar o tamanho possível do ciclo e submeter convite/teste ao MÃE. Nenhuma informação privada precisa ser adicionada a esta PR pública.

**Base:** revisão TxAI na PR #14, comentário [7708071779](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7708071779); estudo histórico documental [Parte 2](mae-estuda-mab-grupos-formacao-representacao-sustentacao-v1.md); protocolo MÃE-JUR-01.
