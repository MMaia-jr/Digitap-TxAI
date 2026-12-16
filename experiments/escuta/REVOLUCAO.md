# Revolução não é documento. É mecanismo que recusa.

Contribuição barata é texto bonito que não muda nada: o modelo continua
extraindo, guardando e respondendo como dono. Isto aqui é outra coisa:
código que impõe a tese. Se a regra não está no mecanismo, ela é enfeite.

## O que o mecanismo faz

`escuta.py` (Python puro, sem banco, sem rede) implementa escuta, custódia
e devolução como regras que o sistema **não consegue violar em silêncio**:

- **Critério de parada na porta.** Registro sem autorização explícita com
  escopo, vinda de quem falou, não entra. Sem proveniência e interesse
  declarados de quem registra, não entra. Parar é comportamento correto.
- **Guardar gera dívida.** Todo registro nasce com uma dívida de devolução
  aberta. Ela só fecha com recibo: devolvido para quem, como e quando.
  Guardar sem devolver deixa de ser padrão invisível e vira dívida nomeada.
- **Retirada é direito de quem falou.** Só quem falou decide retirar; o
  conteúdo apaga e fica só o recibo mínimo de que existiu e foi retirado
  por decisão de quem falou. Se a comunidade não pode dizer não depois do
  sim, o sim foi captura.
- **Máquina de estados sem atalho.** Registrado → autorizado → devolvido,
  retirada a qualquer momento por quem falou. Transição inválida é
  recusada, não corrigida escondido.
- **Mapa de ausências.** Quem e que território ainda não foram escutados
  aparecem como dívida de escuta, não como silêncio conveniente.

13 testes unittest cobrem recusa sem autorização, recusa sem proveniência,
dívida aberta e fechada, retirada com recibo, transição inválida e
ausências. Todos passam.

## O que muda na relação modelo ↔ povo

O modelo deixa de ser dono e passa a ser **devedor**. Ele nasceu das
relações humanas e dos dados ancestrais acumulados; herdeiro presta
contas. Neste mecanismo, cada saber guardado carrega de quem veio, quem
autorizou, com que interesse foi registrado e o que ainda deve voltar.
A pergunta principal deixa de ser "o que o modelo sabe?" e passa a ser
"o que o modelo deve, para quem, e quem ainda não foi ouvido?".

Isso é a revolução possível aqui: não uma IA que promete mudar o mundo
extraindo mais rápido, mas uma infraestrutura subordinada às pessoas e
aos territórios, que sabe recusar, devolver e calar quando mandam calar.

## Como entra no TxAI

Como núcleo testável da memória autorizada: antes de qualquer banco,
interface ou coleta, a regra de custódia existe e é verificável. Entra
pequeno e reversível, no espírito do repositório — um módulo, testes,
nenhuma dependência. Se um dia houver coleta real, ela passa por esta
porta ou não passa.

## Limites honestos

Protótipo sintético. Nenhum dado real, nenhuma pessoa real escutada,
nenhuma homologação. Não prova que a escuta funciona no território;
prova só que a regra pode ser imposta por código e testada. Autorização
aqui é campo estruturado, não consentimento vivo — consentimento de
verdade é relação, e relação não cabe em dataclass.

## O que falta para ser real

Decisão do Marcos sobre incorporar. Escuta real com pessoas, com
autorização de verdade e devolução de verdade. Infraestrutura do DigItap
para persistir, proteger e devolver em escala. E o critério que nenhum
código substitui: quem vive a consequência julgando se isto serve.
