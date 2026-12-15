# Avatar TxAI v4 — 3 opções animadas em ASCII real (2026-12-14)

Pedido de Marcos: evoluir o avatar. Base recuperada: kit Matrix v3
(arte aprovada `txai-matrix-transparente.png`, cortina de palavras nossas).

## As 3 opções (mesma base, temperamentos diferentes)
- **A Semente Viva** — equilíbrio: pulso dourado tum-tum na barriga/semente,
  piscar (com duplo), respiração, cortina verde/ciano. Recomendada como padrão.
- **B Rio Vivo** — balanço de rio, ondas ASCII `~≈` na base, cortina
  ciano/azul dominante. Para peças do Rio Muriaé/território.
- **C Festa do Território** — pulinhos com squash&stretch, faíscas,
  magenta/dourado mais presentes, bochechas acesas. Para celebração.

Cada opção: MP4 1080×1080 loop 6s 20fps + GIF 540×540 + PNG de capa.
Opção A aplicada como avatar do TxAI no Muse em 2026-12-14, com aprovação de Marcos. Nada publicado no Instagram.

## Ficha ganha-ganha
1. **O que tem para ensinar:** avatar pode ser matéria ASCII de verdade —
   cada célula do desenho é um caractere real (grade 104×58, 4.154 células),
   legível no zoom, sem pixel disfarçado e sem katakana.
2. **O que tem para aprender:** se Marcos reconhece o TxAI nesta matéria mais
   crua, ou se prefere a nitidez da imagem do kit v3; qual temperamento vira padrão.
3. **O que aprendeu e com quem:** com Marcos — cores vivas, luz acesa nunca
   sombra, rosto preto é identidade (branco só reflexo), cortina densa de
   palavras nossas, avatar animado nunca estático, 3 opções de uma vez.
4. **Como foi feito:** `build_avatar_v4.py` amostra a arte aprovada célula a
   célula (cor reforçada em saturação/brilho), caractere por faixa de
   luminância com textura variada, rosto preto como ponto escuro que define a
   silhueta; rig de piscar/bochechas/pulso/antena/faíscas sobre a grade;
   cortina Matrix de palavras do território atrás.
5. **Modo de fazer:** `python3 build_avatar_v4.py` regenera as 3 opções
   (MP4+GIF+PNG) a partir da arte-fonte do kit v3.
6. **Modo de usar:** A é o padrão aplicado; B para peças do Rio Muriaé,
   C para celebração. Código e guia moram na pasta `avatar/` do repo
   Digitap-TxAI; mídia gerada fica no acervo local e no Drive
   `03-conteudos` (binário grande não vai para o repo).
7. **Onde quebra:** rig 2D sobre arte única — sem braço independente, sem
   perfil, boca não sincroniza com áudio. A matéria ASCII crua é menos
   nítida que a imagem do v3 em tamanho pequeno (foto de perfil): testar
   legibilidade a 64px antes de trocar o avatar do perfil. GIFs são
   pesados (~12–14 MB); para uso leve, preferir o MP4.
