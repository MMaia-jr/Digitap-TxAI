# Guia reutilizável — Avatar TxAI A (companheiro neon)

Memória de produção para animar o TxAI no filme e nas próximas transmissões.
Aprovado por Marcos em 2026-12-13: pequeno companheiro cyborg fofinho em ASCII,
neon ciano/magenta, folhinha + anteninha, corpo de fibras/raízes virando circuitos,
segurando sementinha luminosa. **É o TxAI, não o Muse. Sem traços étnicos indígenas**
(o TxAI não é indígena nem representa povos originários).

## Arquivos
- Arte-base aprovada: `../avatar-txai-cyborg/avatar-txai-cyborg-a.png` (1080×1350; legenda cortada no uso, recorte 1080×1180)
- Código do rig: `build_avatar_expressoes.py` (nesta pasta) — rodar gera folha + teste
- Folha de expressões: `folha-expressoes-txai.png`
- Teste animado: `teste-expressoes-txai.mp4` (1080×1920, 12fps)

## Método (como fazer, para repetir)
Não redesenhar o personagem a cada cena. Overlay procedural sobre a arte aprovada:
1. Personagem sobre terminal em tela inteira (fundo #040812, grade sutil, moldura, barra `txai@digitap: ~/transmissao_001`, três pontos magenta/dourado/verde).
2. Corpo: respiração (bob senoidal + escala ±0,6%), balanço, inclinação por emoção, pulinho na alegria/despedida.
3. Rosto por camadas desenhadas em caracteres: pupila/brilho nos olhos, pálpebra do piscar, sobrancelhas, boca, bochechas `*`.
4. Vida: semente pulsando (glow dourado), antena piscando, faíscas `*+.` na alegria/carinho, `?` no pensando, `z Z` no sono.
5. Terminal embaixo: comando digitado caractere a caractere + cursor magenta + linha `[ok]` verde. Barulho de tecla na montagem do filme.

## Rig (coordenadas na base recortada 1080×1180)
- Olho esquerdo (335,428), direito (680,428), raios ~100×72
- Boca (508,602) · Semente (545,855) · Ponta da antena (645,82)
- Para cobrir olho/boca originais: elipse na cor do fundo antes de desenhar a expressão.

## Expressões (parâmetros em `render()`)
| Expressão | Olhos | Boca | Corpo/extra | Uso narrativo |
|---|---|---|---|---|
| neutro | pupila centro, pisca | sorriso leve | respiração | escuta, abertura |
| curiosidade | olhar varre, sobrancelha sobe | sorriso | inclina 2,2°, bochecha | descobrir território |
| falando | pupila centro | abre/fecha `talk` 0–1 | — | narração (sincronizar) |
| pensando | olhar p/ cima-lado | `o` lateral | inclina −3°, `?` | dúvida, investigação |
| surpresa | pupila maior, sobrancelha −26 | `o` aberto | — | descoberta |
| alegria | arcos `^ ^` | sorriso grande | pulinho, faíscas, bochecha | celebrar realização |
| carinho | pupila centro | sorriso grande | semente brilha +, faíscas | guardar semente/futuro |
| despedida | pupila centro | sorriso grande | balanço acenando | encerramento |
| triste | olhar p/ baixo, sobrancelha invertida | arco invertido | inclina −1,5° | enchente, perda (com cuidado) |
| sono | arcos `~ ~` fechados | `~` | `z Z` | descanso, pausa |

Transições: trocar expressão por cena com comando terminal (`> txai --sentir ...` / `[ok] ...`),
manter respiração contínua para não "congelar"; piscar a cada ~1,9s (120ms fechado).

## Boca falando / sincronia com voz
- Teste usa `talk = |sin(t·11)|`. No filme: derivar `talk` da amplitude do áudio da locução
  (RMS por janela de 50ms, normalizar 0–1, suavizar) e passar a `render(..., talk=valor)`.
- Pausas da narração = boca fecha e volta ao sorriso; pergunta = curiosidade/pensando no fim da frase.

## Regras de identidade
- Paleta: ciano #00E5FF, magenta #FF2EA6, verde #00EFA3, dourado da semente, preto azulado #050B14.
- Fofinho sempre: cabeça grande, olhos enormes, sorrisinho. Nada de robô genérico nem rosto humano realista.
- Ele trabalha/conta a história no terminal: olha para a câmera ao conversar, para o desenho ao desenhar
  (deslocar `look`), digita comandos que conduzem as cenas.
- Variantes B/C/D (raiz-circuito, constelação, cobre) só como paleta de momento, identidade é a A.

## Limites honestos
Overlay 2D sobre arte estática: sem virar de perfil nem gestos de braço independentes.
Para poses novas, gerar arte-base nova no mesmo personagem e recalibrar o rig.
