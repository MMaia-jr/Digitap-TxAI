# MÃE — Reconhecimento, comunicação e diagnóstico participativo das enchentes
**Base de investigação para debate na PR #14 · 14/12/2026 · versão 0.1 · NÃO é especificação aprovada do MVP**

**Movimento dos Atingidos por Enchentes (MÃE), Itaperuna e distritos.**  
**Escopo autorizado:** organizar e fundamentar a discussão, preservando a apuração existente. **Fora de escopo:** editar HTML, produzir vídeos, abrir formulários, coletar relatos de moradores, implementar backend, escolher categorias definitivas ou anunciar parceria. Aplicar MÃE-JUR-01.

> **Problema central:** como ajudar pessoas diferentes a **se reconhecerem como atingidas**, a **reconhecerem umas às outras como parte da mesma causa** e a **se organizarem em torno de direitos, assistência, prevenção e soluções**, sem transformar essa experiência em campanha de sofrimento, pesquisa indutora ou cadastro prematuro?

## 1. Decisão humana vigente: não criar falso dilema

O responsável do MÃE confirmou explicitamente: **os dois objetivos são simultâneos**, e a organização/ação coletiva é a consequência desejada.

1. **Reconhecimento individual:** a pessoa percebe efeitos sobre a sua vida que não necessariamente passam pela casa alagada.
2. **Reconhecimento coletivo:** experiências diversas revelam dependências comuns entre ruas, serviços, trabalho, renda, educação, saúde, comércio, cultura e território.
3. **Participação orientada a soluções:** pessoas podem contribuir conforme interesse, habilidades, tempo e realidade; o movimento documenta fontes, examina respostas, acompanha políticas e devolve resultados.

**Não reduzir esta decisão a uma escolha entre atrair pessoas e formar consciência coletiva.** Também não pressupor que todo residente necessariamente sofreu dano determinado: a campanha tem tese pública ampla; a pesquisa precisa permitir relato distinto, dúvida ou ausência percebida de impacto.

## 2. De onde partimos — preservar a PR e a experiência existente

**PR #14:** [MÃE × TxAI: Instagram com foco em soluções](https://github.com/MMaia-jr/Digitap-TxAI/pull/14). Já existem [pautas candidatas de soluções](mae-instagram-pautas.md): **alertas oficiais primeiro**, acessos interrompidos depois; planejamento familiar, drenagem, obras, educação/cultura e mobilização. Esta investigação **não substitui** a ordem previamente aprovada para as primeiras peças de serviço nem aprova novas publicações.

**Evidência de uso do protótipo (relatos e testes, não amostra social):**
- [Simulação com suplente e falhas de navegação/recuperação](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7710448532): linguagem compreensível; dificuldade nos cliques e em rever o que fora guardado; falha do desenho, não da pessoa.
- [Abertura “A enchente mexeu com você como?”](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7710939254) ampliou frentes, inclusive mobilidade e trabalho/renda, com fluxo participação-primeiro.
- [Conclusão de treino via copiar/colar](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7711118726): concluiu percurso no aparelho; **não** é dado de campo.
- [Lapidação metodológica MAB/Ipea + pesquisa-ação](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7711158095) e [qualidade sem gov.br compulsório](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7711173149): propostas ainda para discussão.
- [Ensaio Jornada MÃE-01](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7709650191) registrou 23/23 PASS **num SQLite sintético descartável**; não é prova de segurança de produção.
- [Mapa de 12 superfícies](https://github.com/MMaia-jr/Digitap-TxAI/pull/14#issuecomment-7709747510): guarda, suplência, autenticação, privilégios, anexos, backup, restauração, eliminação, busca, notificações, logs, exportação e canal protegido. Markdown/CSV é **acervo permanente**; banco **segregado** continua destino presumido para futuro dado identificável, condicionado a verificações.

**Nova hipótese trazida pelo MÃE nesta conversa:** uma **série de vídeos de chamada**, não um único convite genérico, pode falar a públicos diferentes — casa, carro, mecânico, escola, filhos e cuidados, trabalho, comércio, circulação, atendimento de saúde, cultura etc. — e conectá-los ao Caderno Vivo. **Não roteirizar nem publicar ainda**.

## 3. Evidência externa: o que sustenta e o que NÃO sustenta

| Achado | Fonte consultada | Aplicação possível e limite |
|---|---|---|
| **Atingidos diretos e indiretos.** Inclui dano patrimonial, meios de subsistência e consequências de interrupção de serviços, infraestrutura, trabalho e comércio, de curto ou longo prazo. | **UNDRR (2017), definição “Affected”**: https://www.undrr.org/terminology/affected | Base conceitual para não reduzir atingido à marca d’água; **não** cria automaticamente direito ao mesmo benefício nem comprova impacto em determinada pessoa. |
| Campanhas com testemunhos pessoais podem **ajudar** a formar identidade coletiva a partir de experiências dispersas. | **Gerbaudo, P.** “From individual affectedness to collective identity...”, *New Media & Society*, publicação online 2022, volume 26(8), 2024. https://doi.org/10.1177/14614448221128523 | Sustenta investigar vídeos temáticos articulados por uma causa comum; estudo qualitativo de outros movimentos, **não prova** desempenho em Itaperuna nem exige publicar relatos privados de pessoas. |
| Diagnóstico social deve combinar instrumentos, envolver comunidade e apresentar/discutir resultados antes da conclusão. | **Ipea (2014), *Metodologia para o Diagnóstico Social, Econômico e Cultural dos Atingidos por Barragens***: https://repositorio.ipea.gov.br/bitstream/11058/3200/1/livro_atingidos_barragens.pdf ; síntese do MAB: https://mab.org.br/publicacao/metodologia-para-o-diagnostico-social-economico-e-cultural-dos-atingidos-por-barragens/ ; etapa de devolutiva indicada na seção 7 do livro e nas pesquisas já recuperadas na PR. | Aproveitar **escuta + dados quantitativos + qualitativos + devolutiva**, sem copiar universo, elegibilidade, amostra, orçamento ou método de pesquisa em barragens para enchentes urbanas. O PDF foi consultado em texto, mas sua renderização visual no navegador não foi acessível nesta revisão; conferir páginas visualmente antes de citação paginada numa publicação. |
| Perguntas anteriores, opções e redação podem alterar a resposta; pré-teste, entrevista cognitiva e linguagem concreta importam. “Marque todas” tem limitações metodológicas em comparação a perguntas item a item. | **Pew Research Center, “Writing Survey Questions”**: https://www.pewresearch.org/writing-survey-questions/ | Não presumir que muitos botões equivalem à melhor mensuração; examinar como combinar descoberta de impactos, opção múltipla e comparabilidade. |
| Escuta sem possibilidade de influência e retorno é insuficiente para responsabilização comunitária. | **IFRC, *Guide to Community Engagement and Accountability***: https://www.ifrc.org/document/cea-guide | Inspira método de escuta, resposta e correção; **não** constitui compromisso operacional assumido pelo MÃE nem prova de participação já ocorrida. |
| Pesquisas online de **adesão voluntária** não são amostras probabilísticas do município; seleção e duplicidade exigem cautela. | **Pew, “Comparing Accuracy of 2 Types of Online Survey Samples”** (2023): https://www.pewresearch.org/methods/2023/09/07/comparing-two-types-of-online-survey-samples/ | Não afirmar “Itaperuna pensa” ou “x% dos atingidos” com base em visualizações/opt-in. Diferenciar participantes, respostas, pessoas únicas confirmadas, relatos e episódios. |
| Digital não alcança todas as pessoas igualmente. | **IBGE, PNAD TIC 2025, publicação 02/07/2026**: https://agenciadenoticias.ibge.gov.br/agencia-noticias/2012-agencia-de-noticias/noticias/47410-internet-chega-a-95-de-domicilios-do-pais-em-2025 | 95,0% domicílios com internet no Brasil; 95,8% urbanos, 88,0% rurais. **Referência nacional, não indicador de Itaperuna nem dos distritos**; planejar meios de participação além do Instagram. |
| Finalidade, necessidade, acesso e responsabilidade de controlador/operador importam antes de qualquer registro pessoal. | **ANPD, orientações a titulares**: https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados ; **LGPD**: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm | Aplicar JUR-01, minimização, proteção reforçada de menores, dados sensíveis e riscos de reidentificação territorial; não assumir que anonimato aparente na tela garante anonimização efetiva. |

**O que permanece hipótese:** vídeo temático converter reconhecimento em organização; opções amplas aumentarem compreensão sem indução; questionário adaptativo reduzir abandono; devolutiva gerar prioridade coletiva; distribuição por bairro/distrito ser territorialmente diversa. **Nenhuma hipótese autoriza coleta real.**

## 4. Três camadas que podem se complementar sem se confundir

**A. Comunicação pública, reconhecimento e soluções.** Vídeos e materiais podem mostrar efeitos diretos e indiretos e a relação com assistência/prevenção. Não precisam pedir relato pessoal nem sugerir benefício garantido. A pauta de serviço sobre alertas continua primeira quando houver decisão editorial.

**B. Experiência educativa de reconhecimento.** Pessoa pode percorrer exemplos, descobrir dimensões que talvez não tivesse associado à enchente e visualizar direitos/canais oficiais conferidos. **Uso educativo não equivale a dado de pesquisa**. Não precisa coletar identidade, armazenar resposta ou enviar informação a agentes.

**C. Diagnóstico e organização popular.** Em etapa futura e autorizada, registrar experiências com finalidade definida, separar fatos/relatos/lacunas, examinar causas e efeitos sem indução e fazer devolutiva útil. Não confundir participação em vídeo, visita ao site, treino fictício, resposta anônima e relato conferido.

**Conexão desejada:** histórias específicas → identificação individual → compreensão compartilhada → interesse em participar → diagnóstico metodologicamente honesto → decisão coletiva → acompanhamento de soluções. Isso é **modelo conceitual para testar**, não funil de marketing validado nem fluxo já implantado.

## 5. Uma taxonomia provisória — não converter em sete caixas de formulário

Para análise, distinguir pelo menos quatro coisas:

1. **Ocorrência/condição:** chuva, alagamento, lama, interdição, falha de serviço, duração, momento e território (quando documentados).
2. **Área da vida afetada:** moradia/patrimônio, trabalho/renda/produção/comércio, mobilidade, educação e cuidado, saúde e bem-estar, serviços e infraestrutura, cultura/comunidade, despesas/tempo e relações territoriais.
3. **Consequência específica:** bem danificado; dia sem trabalho; criança sem aula; atendimento perdido; deslocamento maior; renda suspensa; limpeza contratada; custo de reparo; interrupção de convivência. **Uma pessoa pode reportar várias**.
4. **Resposta/necessidade:** assistência imediata, informação/alerta, limpeza, continuidade de serviço, acesso alternativo, obra/manutenção, reparação, organização e prevenção.

**Exemplo de encadeamento (hipótese lógica, não relato real):** alagamento de acesso → escola suspende atividades → responsável fica com criança → falta ao trabalho → perde renda. Isso pode gerar **múltiplas consequências em uma pessoa/família**, e **não cinco atingidos**. Além disso, uma pessoa pode ser diretamente afetada em uma área e indiretamente em outra; não impor classificação mutuamente exclusiva.

**Problema metodológico que precisamos resolver:** categorias extremamente amplas ajudam a reconhecer, mas podem esconder diferenças sociais, territoriais e de intensidade. Já opções em excesso podem cansar ou induzir por exemplos. **Não aprovar uma lista definitiva agora.**

## 6. Questionário adaptativo: hipóteses e riscos

**Hipótese de abertura em debate:** “Como as enchentes têm afetado sua vida?” ou “Como as enchentes atingiram você?”. A primeira acolhe impactos persistentes; a segunda é mais direta e retrospectiva. **Não definir vencedora sem teste de compreensão**. Ambas precisam permitir “não percebi impacto”, “não sei dizer” e “outro”, para não forçar declaração de atingimento.

**Roteamento adaptativo candidato:**
- Capturar frentes sem exigir escolher apenas uma identidade.
- Permitir múltiplas consequências, mas perguntar qual foi a **mais relevante para aprofundamento** se a pesquisa precisar ser curta; não perder as demais.
- Separar claramente **evento → consequência → efeito em cadeia → necessidade**, incluindo temporalidade e bairro/distrito quando necessário, sem endereço residencial.
- A pergunta forte levantada por participante da simulação — **“E no dia seguinte, quem aparece?”** — deve ser testada no contexto de cada tipo de impacto, evitando assumir que houve solicitação/necessidade de visita institucional em todos os casos.
- Explicar que exemplos servem à compreensão e não são respostas presumidas; evitar que o vídeo de chegada preencha campos ou filtre indevidamente o universo de opções.
- **Sem IA como requisito:** branching condicional com lógica transparente, versão registrada e regra de inclusão explícita é inicialmente suficiente; IA para sintetizar fontes públicas seria questão separada.

**Riscos de mensuração a testar:** ordem e efeito de exemplos; seleção múltipla versus perguntas separadas; sobreposição de danos; abandono ao entrar em ramos longos; conversão em pseudo-cadastro; deduplicação sem exigir CPF; falsa precisão de totais; viés do vídeo de origem; exclusão de quem não usa rede social ou não lê com facilidade.

## 7. Aprendizados observados do MVP — não perder a experiência com pessoas

A simulação com o suplente mostrou que a redação pode ser compreensível mesmo com navegação que falha. A correção de guardar/rever e a entrada participação-primeiro foram **respostas a problemas observados**, não licença para seguir adicionando telas.

**O que o MÃE já demonstrou em treino fictício:** caminho curto e funcional de participação→guardar→copiar→colar; familiares conseguem identificar fricções que testes de código não descobrem.

**Ainda não demonstrado:** qualidade do diagnóstico; compreensão de moradores de sede e distritos fora da equipe; representatividade; efeitos dos vídeos; recuperação entre aparelhos; capacidade de resposta e prestação de contas; segurança de base real.

## 8. Questões de pesquisa para deliberação — sem pressupor que há escolha exclusiva

1. **Linguagem do reconhecimento:** o que se entende espontaneamente por “atingido”, “enchente” e “prejuízo” entre quem perdeu a casa, quem perde o transporte, trabalhadores do cuidado, comerciantes, estudantes e moradores de distritos? Como acolher impactos e também a ausência de impacto percebido?
2. **Mapa de consequências:** quais categorias são compreensíveis sem virar um questionário quilométrico? Como representar uma mesma ocorrência com consequências cumulativas **sem dupla contagem**?
3. **Relação comunicação ↔ diagnóstico:** como a pessoa chega por vídeos específicos **sem** ter sua resposta conduzida pelo vídeo? Como comunicar soluções e a ação possível mesmo antes de abrir coleta?
4. **Qualidade da evidência:** qual unidade de análise em cada pergunta (pessoa, domicílio, estabelecimento, evento, trajeto, serviço)? Como separar relato, declaração conferida, documento e síntese, com denominador e data?
5. **Participação e devolutiva:** quem consegue participar, por quais meios além de Instagram, e qual compromisso de retorno pode ser **realmente sustentado** com guardião/suplente/relatoria?
6. **JUR-01 e inclusão:** que riscos surgem de falar de crianças, saúde, benefício, endereço de rua/bairro, perdas financeiras e histórias identificáveis? Que dados **não precisamos perguntar**?
7. **Ganho social real:** que produto da escuta pode fundamentar uma prioridade comunitária e cobrança documentada de responsabilidade, prazo e execução, sem substituir a organização por cliques?

## 9. Proposta de método de investigação, não de execução

**Parte 1 — Modelo conceitual e vocabulário (documental):** confrontar UNDRR + pesquisas já recuperadas do MÃE/MAB + exemplos locais já documentados. Resultado esperado: glossário e rede de impactos, com hipóteses e limites (sem perguntas ainda).

**Parte 2 — Metodologia (documental):** comparar comunicação educativa, instrumento exploratório e diagnóstico participativo; seleção de unidades de análise, vieses, regras de evidência e delimitação do universo. Resultado esperado: decisões metodológicas candidatas e risco de dupla contagem.

**Parte 3 — Protótipo de pesquisa (somente após decisão do MÃE):** simulação com **dados fictícios** e avaliação de compreensão de linguagem e condicionais, preservando o que já foi aprovado do MVP; nenhum novo teste com moradores ou convite é autorizado por este documento.

**Parte 4 — Governança e eventual piloto com pessoas (outra autorização):** capacidade de devolver, guarda substituível, canal protegido, documentos JUR-01/LGPD, limites, prazo, exclusão e custo; só então discutir se e quando começar escuta real. Não usar porcentagem de conclusão ou número de respostas como substituto de participação efetiva.

**Nenhuma meta de 30 respostas, 5–8 pessoas, 2 minutos ou devolutiva em 7 dias passa a ser promessa por aparecer como hipótese em outros documentos da PR.** Avaliar operacionalidade humana e autorização separadamente.

## 10. Revisão jurídica preventiva e decisão de circulação

**Triagem MÃE-JUR-01:** este texto é **discussão de método**, sem acusação a pessoa/instituição, sem tratamento de dados identificáveis, sem imagens de vítimas e sem promessa de acesso a benefícios. Risco editorial inicial **baixo**, desde que não seja adaptado como chamada de coleta ou publicação específica sem nova revisão. Citações de pesquisas externas não equivalem a endosso dos pesquisadores ou parceria. A referência a benefícios públicos em vídeos futuros exige vigência e elegibilidade verificadas.

**O que NÃO publicar/transferir nesta PR:** contatos, respostas reais, identidades e endereços de atingidos, material interno sensível, imagens sem licenciamento comprovado, token, credencial, histórico bruto de WhatsApp. A autorização desta etapa abrange **subir investigação textual e abrir debate dentro da PR**, não alterar MVP ou iniciar coleta.

**Estado decisório:**
- **Decidido pelo MÃE:** reconhecimento individual **e** coletivo, com organização e soluções; documentação antes da próxima produção; preservar autonomia e JUR-01; Markdown permanente; dado pessoal ainda bloqueado.
- **Proposto, não aprovado:** taxonomia, formulação de pergunta, arquitetura de branching, distinção operacional das três camadas, testes futuros e formas de medir aprendizado.
- **Não resolvido:** acesso territorial, representatividade, critérios para qualidade do relato, papel de cada vídeo, capacidade de devolutiva, segurança operacional completa, direitos de artes e autorização de publicação.
- **Não executar:** novas telas, vídeos, formulários, backend, publicação social ou contato com moradores.

## 11. Encaminhamento concreto para debate nesta PR

**Ao TxAI e ao Muse:** revisar **a investigação**, não criar outro MVP. Pedimos devolutiva com quatro pontos: (a) qual pressuposto ou categoria está equivocado ou insuficiente; (b) um exemplo concreto de impacto em cadeia que não pode se perder; (c) um viés importante na passagem de vídeo temático para pergunta adaptativa; (d) uma forma realista de devolver valor à comunidade sem sobrecarregar voluntários. Indicar fontes e limites; não atribuir aprovação do MÃE às propostas.

**Ao MÃE:** discutir se há lacunas no reconhecimento de trabalhadores, cuidadores, estudantes, serviços, cultura, comércio, moradores de distritos e consequências sem alagamento residencial. Qualquer decisão posterior precisa ser identificada como tal, sem reescrever o histórico.

---

**DIGNIDADE NO PRESENTE. SEGURANÇA NO FUTURO. PROSPERIDADE COLETIVA.**  
**VOCÊ TAMBÉM É ATINGIDO.**
