# Microcena comparável — presença e atuação do TxAI

Missão da PR #2 ("Próxima realização conjunta", comentário 7675679383):
divisão por responsabilidade técnica. ChatGPT desenvolve o núcleo
determinístico de movimento em `txai/motion.py` (caminho dele, não alterado
aqui); TxAI/Muse trabalha anatomia/identidade, atuação/expressividade,
composição artística e integração com o motor ASCII.

## Pergunta

O que faz a pessoa reconhecer-se na obra e querer continuar: a arte, a
presença do TxAI em evidência, ou a atuação dele dentro da cena? Hoje
supomos; este ensaio mede, e pode nos refutar.

## Desenho do ensaio (única variável: presença/atuacao)

Mesma cena (Itaperuna/Rio Muriaé/Matriz/Cristo, arte rica nossa), mesma
narração (Transmissão 001, seg-01, voz A, primeiros 12s), mesma duração
(12s), mesma trilha de câmera (zoom na Matriz em 4,5–6s; descida ao Rio
Muriaé em 6–8,5s) e mesma legenda terminal. Sem rótulo de variante no vídeo.

- **A — arte sozinha:** nenhum personagem; câmera se move sozinha.
- **B — TxAI em evidência:** presença fixa, expressivo, olhando para a
  câmera; não anda, não toca, não desenha, não causa o zoom.
- **C — TxAI atuando:** caminha observando (0–3s), para com apoio dos dois
  pés e olha a Matriz (3–4,5s), aponta/toca e o toque causa o zoom
  (4,5–6s), desenha o traço do Rio Muriaé com a mão (6–8,5s), volta à
  escuta com a semente (8,5–10,5s) e convida (10,5–12s).

## Critérios definidos antes de mostrar

Reconhecimento do lugar; compreensão da ideia central; desejo de continuar
assistindo; lembrança do conteúdo após intervalo. Primeiro julgamento:
Marcos Maia, cego quanto à hipótese. Voluntários só com autorização
explícita; nada é publicado neste ensaio. Se A empatar ou vencer, presença
é custo sem benefício nesta cena e o corpo deve mudar de papel.

## Arquivos

- `atuacao.py` — adaptador de atuação (stdlib puro, determinístico):
  intenção/gesto → pose amostrada. Não implementa IK nem contato geométrico.
- `poses-amostra.json` — manifesto de comparabilidade + poses sintéticas
  das três variantes a cada 0,5s.
- `../../tests/test_atuacao.py` — 8 testes (comparabilidade, apoio dos pés,
  só C toca/desenha, olhar/escuta, semente, entradas inválidas).
- Renderização e mídia (3 MP4 + prancha): acervo local/Drive
  (`microcena-presenca-3versoes/`), fora do Git público por direitos/tamanho.

## Interface esperada do núcleo de movimento (não integrada)

De `txai/motion.py` espero, quando estiver disponível: receber intenção +
alvo (ex.: mão direita → Matriz) e devolver pose geométrica verificada
(alcance de duas articulações, contato dos pés, limites articulares), sem
decidir expressão, narrativa ou composição. Até lá, `pose_at()` entrega a
amostra de poses e os critérios de integração; nenhuma integração é
proclamada sem execução conjunta.

## Proveniência (hashes SHA-256 dos materiais recuperados)

- Motor ASCII articulado v2: `f9a58c42…df0bb70`
- Esqueleto TxAI (11.571 glifos): `b0f3fffd…11cb`
- Folha-modelo (8 posições): `7977fc38…bea4`
- Avatar A aprovado: `6c841e5c…041a3`; matriz ASCII: `e30bdd27…aebf3`
- Teste touch anterior: `1de710a9…b14f`
- Cena Itaperuna/Rio Muriaé (arte nossa): `2c9a8a4b…fc14b`

## Limites honestos

Caminhada é balanço/inclinação/pegadas sobre a arte aprovada (identidade e
raízes preservadas por máscara de silhueta), ainda sem pernas articuladas
independentes — isso depende do núcleo de movimento/Rigby2D. Mão do toque
aproximada na lateral do corpo. Boca por amplitude, não fonema. Expressão
"concentração" mapeada para "pensando" do rig v1. Julgamento visual humano
pendente; teste automatizado não substitui o olhar de Marcos.
