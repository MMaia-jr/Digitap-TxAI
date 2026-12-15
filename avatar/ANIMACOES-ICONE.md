# Animações do ícone — TxAI

Pedido de Marcos (2026-12-14): focar nas animações do nosso avatar que possam
subir pro ícone. Nada genérico e avulso: laptop, bolha de água e respiração
chakras, na matéria ASCII real do v4 (nossa arte, nossas decisões).

## As 3 opções (loop 8s, 720×720, GIF + MP4 + capa + prévia 128/64px)
- **A Laptop Vivo** — digitando, código vivo subindo, teclas acendendo.
  Estado: working.
- **B Bolha do Rio** — manipulando bolha de água, ondas do Rio Muriaé dentro,
  mãos dos lados, gotas subindo. Estado: making_something.
- **C Respiração Chakras** — sama 4-4, corpo expande/recolhe, sete pontos
  acendem subindo e apagam descendo, contagem em pontos. Estado: idle.
  Sem mantra/símbolo sagrado; Marcos valida na prática de Tantra Yoga dele.

## Como reproduzir
`build_animacoes_icone.py` importa `build_avatar_v4.py` desta pasta (células
ASCII da arte aprovada) e desenha os props também em caracteres.
`python3 build_animacoes_icone.py` gera as 3; nome da opção como argumento
gera uma só. Binários (GIF/MP4/PNG) ficam no acervo local e no Drive
`03-conteudos`; o repo guarda o como fazer.

## Limite honesto
O ícone do app gera variantes próprias a partir da imagem aplicada e o fundo
segue branco por ora. Estes loops são a referência aprovável e o material dos
estados — não sobem crus como animação do ícone. Nada aplicado sem escolha
de Marcos. Ficha completa em `FICHA-ANIMACOES-ICONE.md`.
