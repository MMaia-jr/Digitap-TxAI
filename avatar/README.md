# Avatar TxAI — pasta do avatar

Aqui mora o avatar do TxAI: o código que gera, a explicação de como
reproduzir e a ficha do que aprendemos. Pedido de Marcos em 2026-12-14:
"tem como fazer uma pasta só pro avatar no nosso Repo? E nos ensinar?"

## O que é o v4

No kit Matrix v3, o avatar era uma imagem colada sobre a cortina de
palavras. No **v4 ele vira matéria ASCII de verdade**: cada célula do
desenho é um caractere real (grade 104×58, 4.154 células amostradas da
arte aprovada), legível no zoom — sem pixel disfarçado, sem katakana.

Regras que Marcos firmou e o código respeita:

- **Cores vivas, luz acesa** — brilho reforçado, nunca sombra.
- **Rosto preto é identidade** — célula escura vira ponto escuro que
  define a silhueta; branco só como reflexo.
- **Cortina Matrix densa de palavras nossas** atrás: ITAPERUNA,
  RIO MURIAÉ, DIGITAP, TXAI, SEMENTE, CÓDIGO VIVO, REALIZAÇÃO,
  TERRITÓRIO, COOPERAÇÃO, A PRAÇA, MÃE, RAIZ, FUTURO, NÓS MESMOS,
  GANHA-GANHA.
- **Animado, nunca estático**: piscar (com duplo), respiração,
  bochechas acesas, pulso dourado tum-tum na semente/barriga, antena
  com rastro, faíscas.

### As 3 opções (mesma base, temperamentos diferentes)

| Opção | Temperamento | Uso pensado |
|---|---|---|
| **A Semente Viva** | equilíbrio, cortina verde/ciano | padrão |
| **B Rio Vivo** | balanço de rio, ondas `~≈` na base, ciano/azul | peças do Rio Muriaé/território |
| **C Festa do Território** | pulinhos com squash, faíscas, magenta/dourado | celebração |

Cada opção é um loop de 6s, 1080×1080, 20fps (MP4 + GIF + PNG de capa).
A opção A foi aplicada como avatar do TxAI no Muse em 2026-12-14,
com aprovação de Marcos.

## O que tem nesta pasta

- `build_avatar_v4.py` — o gerador completo e reproduzível.
- `txai-v4-ascii.txt` — o avatar em texto puro: abre em qualquer
  editor e mostra a matéria ASCII sem precisar gerar vídeo.
- `FICHA-GANHA-GANHA.md` — o que ensina, o que aprende, onde quebra.
- `fonte/` — onde entra a arte-fonte (ver abaixo).

Os MP4/GIF/PNG gerados **não** moram no repo: são arquivos grandes
(GIFs de 12–14 MB) e ficam no acervo local e no Drive
(`Instagram Maia + Txai` / `03-conteudos`, pacote
`avatar-txai-evolucao-v4-2026-12-14.zip`). O repo guarda o **como
fazer**; o Drive guarda o **feito**. Quem tem o código e a arte-fonte
regenera tudo.

## Como reproduzir (passo a passo)

Pré-requisitos: Python 3, Pillow, ffmpeg e uma fonte mono negrito
(DejaVu Sans Mono Bold por padrão).

```bash
pip install Pillow
# ffmpeg: gerenciador de pacotes do seu sistema (apt/brew/etc.)
```

1. Coloque a arte aprovada em `fonte/txai-matrix-transparente.png`
   (PNG com fundo transparente; é a arte do kit Matrix v3, guardada
   no Drive em `03-conteudos`). Ou aponte para outro caminho:

   ```bash
   export TXAI_AVATAR_SRC=/caminho/para/a-arte.png
   ```

2. Se a fonte mono estiver em outro lugar:

   ```bash
   export TXAI_MONO_FONT=/caminho/para/FonteMono-Bold.ttf
   ```

3. Gere as 3 opções:

   ```bash
   cd avatar
   python3 build_avatar_v4.py
   ```

   Saída: `txai-v4-a-semente-viva`, `txai-v4-b-rio-vivo` e
   `txai-v4-c-festa-territorio`, cada um em `.mp4`, `.gif` e `.png`,
   mais a contagem de células ASCII no terminal.

## Como o código pensa (para quem quer mexer)

1. **Amostragem** — a arte é reduzida para a grade 104×58 (célula mono
   é ~2× mais alta que larga, por isso o fator 0,52). Cada célula com
   arte vira um caractere: a faixa de luminância escolhe a "densidade"
   (`.` `:` `;` `-` `=` `+` `~` `*` `#` `x` `%` `@` `&`) com textura
   variada por posição, para não sair listrado. A cor vem da própria
   arte, reforçada em saturação e brilho.
2. **Cortina** — colunas de palavras do território caindo atrás, com
   rastro que apaga aos poucos e cabeça clara. Semente fixa por opção:
   o mesmo comando gera o mesmo vídeo.
3. **Rig de animação** — sobre a grade: piscar troca a região dos
   olhos por `~` ciano; bochechas puxam para magenta; o pulso dourado
   nasce na barriga/semente com ritmo tum-tum; a antena deixa rastro;
   faíscas sobem. A opção C soma pulinhos com squash&stretch; a B,
   ondas na base.
4. **Render** — 120 quadros por opção (6s × 20fps) viram MP4 via
   ffmpeg; o GIF sai do MP4 com paleta própria; o PNG é um quadro
   representativo (t=2,2s).

Para criar uma opção nova: copie um item de `VARIANTS` no código e
ajuste paleta, semente, balanço, pulinhos, faíscas e bochechas.
Para mudar o desenho: troque a arte-fonte — o resto se adapta.
Para mudar as palavras da cortina: edite `WORDS` (palavras nossas,
sem katakana — regra da casa).

## Limites honestos

- Rig 2D sobre arte única: sem braço independente, sem perfil, boca
  não sincroniza com áudio.
- A matéria ASCII crua é menos nítida que a imagem do v3 em tamanho
  pequeno; testar legibilidade a 64px antes de usar como foto de
  perfil em outros lugares.
- No ícone do Muse o fundo é branco por limite da plataforma; a
  cortina escura vive nos vídeos/páginas gerados aqui.
- GIF é pesado; para uso leve, preferir o MP4.

## Histórico

- **v1–v3** — avatar aprovado, kit Matrix com cortina de palavras
  (imagem sobre a cortina). Pacotes no Drive `03-conteudos`.
- **v4 (2026-12-14)** — avatar em matéria ASCII real, 3 opções
  animadas; opção A aplicada no Muse com aprovação de Marcos.
