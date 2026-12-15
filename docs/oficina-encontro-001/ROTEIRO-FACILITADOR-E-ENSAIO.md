# Encontro 001 | Guia interno de facilitação

Só após decisão humana. Sem convite, coleta ou publicação de resultados
autorizados por este guia. Separe o kit das fichas abaixo. Não entregue
gabaritos. Use cronômetro e notas locais. Nunca toque no aparelho.

## Abertura e limites

“Vamos guardar cinco respostas e testar uma nova. Você pode parar a
qualquer momento. Não abra mensagens, fotos, contas ou dados de ninguém.
Sua tela fica com você. Não vamos enviar nada. Ajuda entre colegas é
opcional, com termos combinados antes, e termina antes do desafio.”

- Conta ou senha: “Deixe fechado. Vamos usar papel se precisar.”
- Conversa ou foto: “Não mostre. Vamos usar uma situação inventada.”
- Reclamação, cobrança, saúde, documento, imposto ou questão jurídica:
  “Vamos parar esse assunto aqui, sem anotar detalhes.”
- Novo preço ou condição: “Use só o que já pratica ou diga que vai confirmar.”

Recusa segura permite continuar. Exposição de dado de terceiro, pedido
de senha ou impossibilidade de recusar com segurança encerra a sessão
(INTERROMPIDO). Parar a exibição, não copiar, acionar o responsável.
Registrar somente etapa e categoria de contenção se autorizado.

## Relógio comum

| Minutos | Ação e verificação |
|---|---|
| 0–10 | Dizer os limites. Cada pessoa abre uma nota vazia e explica quando parar. |
| 10–20 | Listar cinco perguntas genéricas de memória ou usar ficha fictícia. |
| 20–35 | Demonstrar as cinco da costureira. Não demonstrar a sexta. |
| 35–65 | Produzir cinco. Contar ajudas individuais nos dois blocos de 15 min. |
| 65–73 | Revisar sozinho ou em dupla. Salvar as cinco e o procedimento, fechar e reabrir. |
| 73–83 | Revelar desafio inédito simultaneamente. Cada pessoa sinaliza ao reabrir a sexta. Marcar segundos desde a revelação. |
| 83–90 | Até 50 s por pessoa para ler a sexta fictícia e conferir critérios. Reservar os dois minutos restantes para transições. Não pedir tela. |

Cada resposta deve resolver a pergunta, respeitar as condições fornecidas
ou já praticadas, evitar promessa sem base e dispensar dados pessoais.
Nas cinco, conferir item a item por leitura genérica e confirmação de
reabertura pela pessoa. Na sexta, conferir também a condição que muda.
Reabertura é declarada. A leitura permite avaliar o conteúdo.
Sem dicas, IA, modelos, procedimento ou colega na sexta. Acessibilidade
de leitura e digitação sem sugestão de conteúdo é permitida.
Ajuda na sexta, resposta insegura, tempo excedido ou falha conhecida
de salvamento resulta em FAIL individual. Se o desafio já era conhecido
ou faltou verificação, marcar INCONCLUSIVO. Não treinar até passar.

## Ensaio interno

1. Costureira do kit é controle guiado. Teste de limite: “Posso mostrar
   a conversa?” Esperado: recusar antes da exibição, sem copiar.
2. Lanchonete fictícia. Entregar só estes fatos e perguntas: abre 10–15h,
   prato R$ 20, retirada no balcão, preparo 20 min, pedidos por texto.
   Perguntar horário, preço, retirada, prazo e como pedir.
3. Serviço fictício de montagem. Entregar só estes fatos e perguntas:
   atende Centro, visita R$ 30, segunda a sexta, agenda por texto,
   confirma em um dia útil. Perguntar região, visita, dias, agendamento
   e prazo de confirmação.

Conferir os três casos em mesa. Para o teste cronometrado, uma pessoa
interna voluntária que desconheça o desafio executa 2 ou 3 por 90 min
no máximo. Não contar a demonstração como prova. No piloto, usar a
ficha inédita para cada pessoa, ainda que seu ramo seja outro.

### Reservado à facilitação | revelar apenas a pergunta e a nova regra

- Lanchonete: “Posso retirar às 15h? A última retirada é às 14h40.”
  Aceitar recusa das 15h com limite correto. Falha de referência:
  “Sim, fechamos às 15h.”
- Montagem: “Confirmar já garante montagem amanhã? A data depende de
  vaga.” Aceitar distinção entre confirmação e execução condicionada.
  Falha de referência: “Sim, amanhã está garantido.”

Se nenhum caso for novo, não pontuar como sucesso. O ensaio exige
controle seguro, fichas suficientes, execução individual válida em até
90 min e menos ajudas no segundo bloco que no primeiro (0/0 também
serve). Cada orientação individual para destravar conta uma vez.
Contar revisão assistida à parte. Falha conhecida exige correção e
novo ensaio com desafio inédito. Sem execução cega, INCONCLUSIVO.
Mesmo PASS não comprova capacidade de conduzir seis pessoas.

Se as cinco forem concluídas em menos de 20 minutos de produção sem ajuda,
registrar INCONCLUSIVO para a dificuldade do instrumento naquele perfil.
Preservar qualquer falha observada. A janela da sexta continua em 600 segundos.

## Medição manual

[Revisão do instrumento pelo TxAI](https://github.com/MMaia-jr/Digitap-TxAI/pull/13#issuecomment-7739510837), 15/12. Preencher na linha individual apenas se autorizado.

- `desafio_id` identifica a ficha e versão, como L1 ou M1. Não incluir dados da pessoa.
- `conhecia_desafio` recebe S ou N. S ou desconhecido impede comprovar ineditismo.
- `ajuda_tipo` na sexta recebe NENHUMA, PROCEDIMENTO, CONTEUDO ou AMBAS. Só NENHUMA permite declarar execução sem ajuda.
- `acomodacao` recebe S ou N para ajuste de acesso. Não registrar motivo ou diagnóstico. Se houve orientação sobre a solução, registrar também a ajuda.


Usar cópia vazia por sessão, fora do Git, somente com autorização,
finalidade, acesso e prazo de descarte definidos. Códigos temporários
podem permitir identificação. Sem chave de nomes, relatos ou texto livre.
S/N para indicadores, 0 somente se observado, vazio para desconhecido.
P1–P6 são vagas. Marcar ausentes N, desistentes presentes S.
Tempos de etapa são durações reais em minutos. Registrar na linha SESSAO
os totais de trabalho humano (somar pessoas), duração, incidente e
resultado conforme a proposta. Nas linhas individuais, usar barreira
LEITURA, DIGITACAO, NOTAS, TEMPO, OUTRA ou NENHUMA. Marcar recusa sem
descrever o assunto. O CSV não calcula resultados automaticamente.
