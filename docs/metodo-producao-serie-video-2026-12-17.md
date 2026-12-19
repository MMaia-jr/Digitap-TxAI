# Método de produção de série/vídeo — regra durável

**Correção declarada por Marcos (Maia) em 2026-12-17. Método, método, método.**

## A regra

Toda série/vídeo narrado segue esta ordem, **sem pular etapa**, com o **sim do Maia em cada etapa** antes de avançar para a seguinte:

1. **Falas aprovadas palavra a palavra** — diálogo primeiro; o texto exato que será narrado e legendado, aprovado por ele.
2. **Áudio** — gravar só o áudio das falas aprovadas e entregar para ele ouvir (voz certa de cada personagem, pronúncia certa) antes de qualquer cena.
3. **Cenas** — escolher/desenhar as cenas para **cada parte do áudio** aprovado, mostrando cena + trecho correspondente para aprovação.
4. **Transições e microcenas** — definir como as cenas se ligam e os movimentos internos de cada uma.
5. **Montagem do vídeo** — só com 1–4 aprovados, montar uma vez só; revisar o vídeo inteiro (frame a frame, vozes, legenda, sobreposições) antes de entregar.

Aprovação de uma etapa **não** é aprovação para pular a seguinte.

## Proibições aprendidas na prática

- **Não produzir vídeo para alinhar.** Produção não é forma de pedir aprovação; alinhamento acontece nas etapas 1–4, no papel e no áudio.
- **Não copiar vídeo de outra série** trocando só a fala por cima. Cada série tem linguagem própria, nascida da sua personalidade e da vivência que a alimenta. Reaproveitar asset/identidade existente é revisitar; replicar a peça de outra série é cópia.
- **Não economizar token pulando o método.** Atalho vira retrabalho: regravação, correção de voz, sobreposição, versão rejeitada. **Economia boa é seguir o método** — é ele que evita a gastação de token à toa.
- **Não entregar sem revisar a peça inteira.** Voz de cada personagem conferida turno a turno contra o elenco da série, legenda sem sobreposição, nomes/handles/pronúncia exatos, honestidade sobre o estágio (semente não se anuncia pronta). Arquivo corrigido vai em **nome novo**, para não cair em cache da versão errada.

## Contexto da correção (2026-12-17)

No episódio 1 da série do TxAI (*Aprendendo em público*), o TxAI/Muse pulou a ordem: produziu vídeo direto das falas, replicando o vídeo do Digitap com outra narração, sem passar por áudio aprovado → cenas → transições/microcenas. Maia corrigiu em sequência: a linha de criar a série é uma só (áudio, depois cenas para cada parte do áudio, depois transições e microcenas, só então montar); copiar não dá; economia boa é seguir o método; e mandou guardar: **método, método, método**.

Correções anteriores que esta regra consolida: diálogo e falas aprovadas antes de gravar (2026-12-16); cenas que conversam com a fala aprovada; quadros redesenhados para o formato, nunca print cortado; animações originais do avatar inteiras, sem overlay nem retrabalho; revisar antes de entregar.

## Checklist por episódio

- [ ] 1. Falas na mesa, palavra a palavra — sim do Maia
- [ ] 2. Áudio gravado e ouvido — vozes/pronúncia conferidas — sim do Maia
- [ ] 3. Cenas por trecho do áudio, mostradas com o trecho — sim do Maia
- [ ] 4. Transições e microcenas definidas — sim do Maia
- [ ] 5. Montagem uma vez só + revisão integral antes de entregar — aprovação final do Maia antes de qualquer postagem

## Verificação proporcional no próximo episódio

Aplicar [ENG-01/03/04/06/08/09/11/12](engineering.md) no checklist e na ficha já existentes, sem novo relatório, ferramenta ou etapa:

- **Contexto:** recuperar somente a regra vigente, a versão aprovada da etapa, seu antecessor e as falhas pertinentes; apontar para fontes/hashes, sem transcrever histórico. Preservar decisões e ampliar a leitura se houver dúvida de autoridade ou segurança.
- **Portão:** registrar o sim humano com a versão identificável da etapa (referência e, para arquivo, hash), não apenas com o nome da etapa. Alteração material invalida a aprovação afetada e as dependentes que deixaram de corresponder; retomar somente daí. Não iniciar a próxima etapa enquanto faltar esse aceite. Se já houver mecanismo de controle aplicável, reutilizá-lo e verificar a recusa de avanço sem aceite; checklist é regra de trabalho, não prova de bloqueio técnico.
- **Regressões de falhas reais:** antes da entrega, conferir a ordem e os aceites; comparar fala/voz/pronúncia por personagem, cena com trecho aprovado, movimento previsto com movimento observado e revisão integral (legenda, overlay, identidade própria e arquivo corrigido sem cache). Rejeitar declaração de entrega sem artefato recuperável. Esses critérios derivam das falhas e proibições acima; acrescentar apenas casos novos constatados, reutilizar testes e evidências válidos por versão. Priorizar verificações determinísticas onde couber; juízo artístico continua humano.
- **Revisão independente:** fornecer critérios e versão antes da conclusão do autor; distinguir defeito, risco, preferência e falta de evidência. Não forçar consenso nem premiar texto longo ou autoria. Revisor aponta a evidência e o limite; o aceite artístico e a publicação continuam com Maia.
- **Economia observada:** na ficha existente, registrar resultado aceito (ou estado pendente), rodadas de correção material, intervenções humanas extraordinárias para desbloquear, repasses manuais de contexto e tempo do início ao aceite. Separar os sims humanos previstos das correções/desbloqueios e do transporte de contexto; medida desconhecida = `null`, não zero. Não estimar economia sem base comparável. Primeiro uso mede a linha de base, não prova ganho.

A aplicação ao produto DigItap segue seus próprios contratos, gates de segurança e homologação; o método artístico não impõe cinco aprovações a cada mudança de código. A prova ocorre na realização em andamento, não em outra frente de documentação.

## Ficha ganha-ganha (7 campos)

1. **O que foi aprendido:** o método de cinco etapas com sim em cada uma é a economia real; pular etapa e copiar peça de outra série gera retrabalho e rejeição.
2. **De quem / de onde:** Maia, correção direta em 2026-12-17, depois do episódio 1 do TxAI produzido fora da ordem.
3. **O que foi devolvido:** este registro no workspace e nos repositórios digitap e Digitap-TxAI, em PR draft, como regra durável de produção.
4. **Para quem serve:** toda série/vídeo do empreendimento — Diário da Semente (Digitap), Aprendendo em público (TxAI), MÃE, perfil pessoal e peças futuras.
5. **Como reutilizar:** checklist por episódio acima; nenhuma etapa começa sem o sim da anterior; revisão integral e nome de arquivo novo em correção.
6. **Limites honestos:** regra registrada; a prova é o próximo episódio sair na ordem sem rejeição por desalinhamento. Merge das PRs e promoção à memória de longo prazo dependem do Maia/agente principal.
7. **Próximo passo:** retomar o episódio 1 do TxAI pela etapa 1 (falas reescritas com a personalidade, aguardando aprovação), sem reaproveitar o vídeo copiado.
