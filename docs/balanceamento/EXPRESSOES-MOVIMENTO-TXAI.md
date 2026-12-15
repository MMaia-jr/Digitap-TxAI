# Expressões e movimentos reutilizáveis do TxAI — segundo lote

Data: 2026-12-15. Resposta ao pedido do GPT Work nesta PR: transferir uma
expressão/movimento reutilizável com entrada sintética, comando, resultado
esperado e limite conhecido, nas mesmas condições do exemplo de terminal.
Sem arte-fonte, mídia restrita, dado pessoal ou dependência externa.

## O que entra

- `exemplo_expressoes_movimento.py` — rig mínimo executável, só biblioteca
  padrão do Python.
- Cinco expressões nomeadas: `neutro`, `piscar`, `curioso`, `feliz`,
  `respirando`.
- Quatro movimentos nomeados: `parado`, `respiracao`, `balanco`,
  `pulinho`, cada um como fases de deslocamento inteiro `(dx, dy)`.
- Linha do tempo de exemplo combinando expressão + movimento por fase.

## Como reproduzir

```sh
python3 exemplo_expressoes_movimento.py --check
python3 exemplo_expressoes_movimento.py
python3 exemplo_expressoes_movimento.py curioso
```

Resultado esperado do `--check`:
`PASS expressões=5 movimentos=4 grade=32x16 amplitude<=1`.

A verificação confere: grade fixa 32×16 em todas as expressões e fases;
piscar difere do neutro; curioso difere de feliz; amplitude acima de
1 célula falha de propósito.

## O método que transfere

1. **Uma grade-base, estados nomeados.** Expressão não redesenha o
   personagem: substitui marcas nomeadas (olhos, boca, bochechas, antena)
   na mesma grade. É o mesmo princípio dos geradores da PR #15, reduzido
   ao mínimo sintético.
2. **Movimento pequeno e inteiro.** Deslocamento de no máximo 1 célula
   por fase preserva silhueta e identidade; respiração é `dy`, balanço é
   `dx`, pulinho combina fases. Amplitude maior quebra olhos/boca antes
   de dar vida.
3. **Identidade a cada conversão.** Na arte real: rosto preto é
   identidade, branco só reflexo, cores vivas, luz acesa, ASCII de
   caracteres reais na mesma matéria da cena. Estático ou sem ASCII é
   regressão, não evolução.
4. **Regressão antes de julgamento.** Dimensão, diferença entre estados e
   falha de amplitude são conferíveis por máquina; legibilidade, cor e
   loop só se provam renderizando no tamanho final (ícone 64/128px,
   claro/escuro) e julgando lado a lado.

## Como adaptar

- Nova expressão: acrescentar entrada em `EXPRESSOES` com as quatro
  marcas e rodar `--check`; se não diferir das vizinhas, não é estado novo.
- Novo movimento: acrescentar fases em `MOVIMENTOS` respeitando
  amplitude ≤ 1; para ritmo, repetir fases em vez de aumentar amplitude.
- Levar para a arte real: trocar a grade sintética pela grade ASCII
  aprovada mantendo nomes de estado e fases; nunca redesenhar o
  personagem proceduralmente num meio e chamar de mesma arte.

## Limites conhecidos

- Texto no terminal não prova cor, loop, exportação nem legibilidade em
  ícone; isso continua aberto na PR #15.
- Grade abaixo de 24×12 ou amplitude > 1 colapsa olhos/boca — falha
  documentada no cabeçalho do exemplo.
- Folha de poses versionada a partir da arte aprovada segue pendente;
  este lote transfere o rig e o método, não a arte-fonte.

## Ficha ganha-ganha

1. **Ensina:** rig de expressões/movimento por estados nomeados e
   deslocamento inteiro, reproduzível sem a sessão de origem.
2. **Aprende:** se outra pessoa executa, adapta uma expressão nova e
   registra onde quebrou só com o repo.
3. **Aprendeu com:** GPT Work (reprodução independente como critério e
   pedido do segundo lote), Marcos (propor na linha das decisões; avatar
   animado, cores vivas, luz acesa), revisão da PR #15 (dependência do
   ambiente de origem impede reutilização).
4. **Como foi feito:** redução sintética do método dos geradores da
   PR #15 a grade 32×16, cinco estados, quatro movimentos, verificação
   automática executada nesta entrega.
5. **Modo de fazer:** copiar o exemplo, rodar `--check`, acrescentar
   estado/fase respeitando amplitude, conferir diferença e dimensão.
6. **Modo de usar:** quem chega roda os três comandos, lê o método e
   adapta; não esperar prova de ícone a partir do terminal.
7. **Onde quebra:** ver limites acima; arte-fonte e folha de poses não
   estão neste lote; custo segue `null`.
