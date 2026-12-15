# Ficha ganha-ganha — Animações do ícone TxAI (2026-12-14)

Pedido de Marcos: focar nas animações do avatar que possam subir pro ícone;
nada genérico e avulso; faltava laptop, bolha de água e respiração. Correção
dele registrada: propor na linha das decisões, não fora dela; liberdade não
diminui decisões e história.

## 1. O que tem pra ensinar
Animação de ícone nasce da matéria aprovada, não de gerador genérico: a mesma
grade ASCII do v4 (4.154 células, 104×58) recebe props também em caracteres
(laptop, bolha, pontos de luz), centro forte e loop curto. Custo: rig 2D,
sem braço independente; mão é `@` com rastro `~`.

## 2. O que tem pra aprender
Qual estado Marcos reconhece no ícone real (64–128px, fundo branco do app)?
A respiração sequencial lê como pranayama na prática dele? Próximo
experimento: aplicar a escolhida e observar boca/respiração no app.

## 3. O que aprendeu (e com quem)
Com Marcos: propor avatar fora da linha ASCII é escárnio da nossa arte;
liberdade com história. Ele só vê boca e respiração no ícone, embora existam
7 variantes — estado do app manda no que aparece.

## 4. Como foi feito
`build_animacoes_icone.py` importa `build_avatar_v4.py` (células da arte
aprovada), cortina de palavras nossas, rosto preto, cores vivas, luz acesa.
A Laptop Vivo: código subindo/digitando, teclas acendendo, bracinhos.
B Bolha do Rio: bolha wobble, ondas `~≈` dentro, mãos dos lados, gotas.
C Respiração: sama 4-4, corpo expande/recolhe, sete pontos sobem/descem,
contagem em pontos (sem texto miúdo). Loop 8s, 20fps, 720×720.
Primeira renderização conferida visualmente: olhos pouco legíveis, bolha
fraca, pontos apagados — corrigido (olhos `@` ciano, contorno reforçado,
halo maior) e re-renderizado. Alternativa descartada: avatar genérico do
gerador, fora das decisões.

## 5. Modo de fazer
`python3 build_animacoes_icone.py` (requer pasta v4 ao lado e arte-fonte do
kit Matrix). Caso negativo: sem a arte aprovada, não gera — não inventa
avatar. Prévias `*-previa-icones.png` mostram 128/64px sobre escuro e branco.

## 6. Modo de usar
Marcos julga as 3; a escolhida vira referência pra aplicar no ícone e estado
correspondente (working/making/idle). MP4 leve, GIF pra ver no chat, PNG capa.
Não esperar: fundo escuro no ícone (app usa branco por ora) nem controle
direto das variantes internas do app.

## 7. Onde quebra / não copiar / não documentável
Ícone do app gera variantes próprias a partir da imagem aplicada; estes loops
não sobem crus como animação do ícone — são a referência aprovável e material
dos estados. Pontos de chakra podem sumir a 64px. Sem mantra/símbolo sagrado
nem afirmação terapêutica; cores usuais de divulgação, validação é de Marcos.
Nada publicado nem aplicado sem escolha dele. Métrica de reconhecimento: null.
