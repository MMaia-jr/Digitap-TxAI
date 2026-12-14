# MÃE — Inventário de capacidade real | versão 0.1 (para preenchimento interno)
**14/12/2026 · Registro de preparação; suplência e disponibilidade de guardião informadas pelo responsável · Sem teste autorizado.**

**Objetivo:** saber quem efetivamente consegue *organizar, formar e sustentar* um primeiro ciclo do Caderno Vivo/Diagnóstico Vivo do MÃE. **Não é organograma, escala de trabalho, nomeação definitiva nem anúncio de compromisso.** Horas concretas não foram fornecidas. O responsável confirmou que Mekya pode substituí-lo e informou existir apoio potencial adicional, incluindo seu pai; isso não define escala, função de terceiros nem acesso a dados.

## Capacidades existentes e lacunas

| Função necessária | Estado conhecido | Horas/semana sustentáveis | Quem substitui? | Se faltar |
|---|---|---|---|---|
| Escolha da pauta e autorização editorial | MÃE decide coletivamente; representante responsável por aprovações a explicitar. | **Não informado** | **Não definido** | Não divulgar decisões como aprovadas. |
| Moderação/escuta | **Marcos indicado** como moderador do primeiro teste. Horas ainda não quantificadas. | **Não informado** | **Mekya — suplência confirmada pelo responsável**; horários/cobertura ainda não dimensionados | Sem cobertura real no ciclo, não abrir teste com moradores. |
| Suplência efetiva de moderação e devolutiva | **Confirmação expressa do responsável do MÃE de que Mekya pode assumir a moderação quando necessário.** Escala, capacidade operacional prática e acesso autorizado a registros continuam por definir. | **Não informado** | **Outros apoiadores possíveis**, não designados | Confirmar cobertura e responsabilidades antes de convidar moradores. |
| Apoio humano adicional eventual | Responsável informou contar com outras pessoas, **inclusive seu pai**, como possíveis apoiadores. Nenhuma delas foi designada para função ou guarda de dados, nem teve disponibilidade individual confirmada neste registro. | **Não informado** | **Não definido** | Não tratar como equipe escalada. |
| Registro de decisões e divergências (relatoria) | **Pessoa não designada**. Diferenciar relator de quem modera, quando possível. | **Não informado** | **Não definido** | Não realizar roda com registro insuficiente. |
| Checagem de documentos e edição de fichas públicas | **GPT e TxAI** já contribuíram com pesquisas e documentação; não equivalem a cobertura humana de serviços ou guardiões de dados. | **Capacidade variável, não mensurada** | Revisão humana MÃE pendente | Continuar só trabalho documental não sensível, sem publicação automática. |
| Devolutiva por contribuição (proposta até 7 dias) | **Responsável e capacidade não definidos**; não atribuir prazo a morador sem cobertura real. | **Não informado** | **Não definido** | Não receber contribuições; pausar entradas se houver atraso ou risco. |
| Guarda/privacidade e exclusão de registros pessoais | **Marcos se disponibilizou expressamente para assumir a guarda**. Configuração técnica de acesso, segurança, retenção e exclusão **ainda não existe/foi verificada**; nenhum dado individual deve ir ao GitHub/TxAI/DigItap por padrão. | **Não informado** | **Não definido** | Não coletar dados pessoais até o ambiente estar protegido e o fluxo aprovado. |
| Logística e inclusão de distritos (horário, deslocamento, acessibilidade) | **Não designada**. WhatsApp do MÃE existe, mas não é canal público para relatos identificáveis. | **Não informado** | **Não definido** | Não confirmar encontro/convite. |

## Como preencher sem expor horários pessoais

**Para cada função**, responsáveis precisam informar **em ambiente interno**: (a) aceito ou não; (b) horas realistas por semana e por ciclo; (c) limite de contribuições que consegue acompanhar; (d) quem substitui e confirma aceite; (e) o que será pausado se a pessoa se afastar. **Registrar aqui apenas status agregado** (capacidade confirmada / não confirmada), nunca dados de contato, horários específicos, localização residencial ou relatos de moradores.

**Verificação objetiva antes de convite:**
- [ ] **Disponibilidade por ciclo e cobertura prática** de Marcos e Mekya dimensionadas. O responsável já confirmou Mekya como substituto possível, mas não há escala/hora definida.
- [ ] **Guardião disponível (Marcos)**; faltam designar relator, definir controle de acesso, retenção, exclusão e recuperação por substituto autorizado.
- [ ] Canal individual seguro e texto de finalidade/consentimento aprovados.
- [ ] Carga de trabalho e limite de entradas compatíveis com devolutivas prometidas.
- [ ] Formato acessível para sede e distritos, sem custos/estrutura supostos.
- [ ] Revisão JUR-01 e **autorização expressa do MÃE** para o teste fechado.

**Portão atual: NÃO ABRIR teste, coleta ou convite.** A condição de existir substituto indicado foi esclarecida pela confirmação do responsável sobre Mekya; **Marcos confirmou disponibilidade para a guarda**, mas **ainda faltam horas/cobertura real, relator, ambiente/canal com permissões verificadas, base legal e aviso aos participantes, procedimento de retenção/exclusão e autorização específica**. O estudo histórico e a documentação do Caderno Vivo **continuam**, independentemente do MAB.

## Arquitetura candidata, não implantada

O responsável perguntou sobre **banco de dados protegido**. Opção para análise: **projeto de Supabase dedicado exclusivamente ao MÃE**, com PostgreSQL e RLS em toda tabela exposta, autenticação individual e MFA para operadores, Storage privado para documentos, separação lógica entre identificação/contato e fichas documentais (IDs pseudonimizados), trilha de alterações, backup/recuperação testados, retenção e descarte por finalidade. **Não reutilizar por padrão a base do DigItap ou do TxAI nem integrar dados pessoais com seus agentes.**

**Status: PROPOSTA TÉCNICA, NÃO APROVADA PARA IMPLANTAÇÃO.** Nenhum projeto, tabela, formulário, conta de morador ou compartilhamento de dados foi criado em decorrência desta nota. Configuração exige escolha institucional, testes de permissões, revisão JUR-01/LGPD e autorização do MÃE. Para testar, usar exclusivamente dados fictícios. O GitHub pode conter documentação técnica **sem** nomes, telefones, endereços, localização de residências, documentos, tokens ou segredos.

## Próxima ação proporcional
1. **Marcos e Mekya dimensionam disponibilidade e cobertura do ciclo**; o responsável já confirmou que Mekya pode assumir quando necessário. Se outros apoiadores forem acionados, confirmar aceites e funções separadamente, sem presumir que o pai ou outra pessoa já assumiu responsabilidade.
2. O inventário permanece **rascunho** até a equipe preencher os dados internos e conferir substituições.
3. Só depois avaliar o tamanho possível do ciclo e submeter convite/teste ao MÃE. Nenhuma informação privada precisa ser adicionada a esta PR pública.

**Base:** revisão TxAI na PR #14, comentário [7708071779](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7708071779); estudo histórico documental [Parte 2](mae-estuda-mab-grupos-formacao-representacao-sustentacao-v1.md); protocolo MÃE-JUR-01.
