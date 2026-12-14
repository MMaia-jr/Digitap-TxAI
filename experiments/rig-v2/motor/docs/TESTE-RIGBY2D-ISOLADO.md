# Rigby2D — teste isolado só-leitura (2026-12-13, aprovado por Marcos)

## Isolamento
- Código: clone já auditado em `/tmp/rigby2d-audit`, commit `20b1f6e` (v0.6.2). Sem `npm install`, sem rede pedida, ambiente limpo (`env -i`, HOME descartável).
- `--root /tmp/rigby-txai-descartavel` (cópia descartável). Nenhuma ferramenta de escrita chamada; só `inspect_project`, `validate_project`, `sample_pose` (readOnly).
- Projeto descartável gerado do nosso `esqueleto-txai.json` (âncoras normalizadas → skeleton JSON 4.3): 19 ossos, 9 slots/regiões, animação `acenar` 1s. SHA-256 `2ad8473d3aa9741caeb3893b60bb83cdc30a5a77e3f7f201e9af1a9eff1b50ec`. Arte original não tocada; attachments são placeholders de região (sem atlas/imagens).

## Resultados
- `inspect_project`: formato json 4.3.0, 19 ossos, 9 slots, 1 skin, 1 animação (`acenar`, 1s), sem warnings.
- `validate_project`: **valid: true**, structure ok, jsonRoundTrip ok, binaryExport ok; warning honesto: imagens não checadas (sem atlas/pasta de imagens).
- `sample_pose` setup: hierarquia avaliada (head y=580, leaf/antena, mãos ±255/225, semente no torso).
- `sample_pose` `acenar` t=0.5: `elbow_r` rotação -35°, `hand_r` moveu para (194.181, 222.105) — runtime aplica a animação como esperado.
- Fuga de raiz recusada: `../rigby2d-audit/README.md` → "Access denied: outside the workspace". `--root` funcionou na prática.

## Leitura
Compatibilidade básica demonstrada: nosso esqueleto traduz para o formato e o runtime avalia poses. NÃO demonstrado: attachments reais da arte ASCII, malha/deformação, IK, render, edição. Rigby2D segue ponte descartável candidata, não dependência do patrimônio. Próximo passo se Marcos quiser: projeto com attachments por região e teste de deformação preservando raízes/detalhes, sempre em cópia.

Artefatos: `teste-isolado-2026-12-13/` (projeto, requests e responses MCP).
