# TxAI Rig v2 — patrimônio do personagem articulado

Preservado em 2026-12-13. Objetivo: o TxAI deixar de ser imagem animada e
passar a **atuar** dentro do terminal — anatomia própria, esqueleto, IK,
inércia, olhar direcionado — sem reconstruir a arte aprovada e sem virar
refém de ferramenta de terceiro. **Sem credenciais** em nenhum arquivo.

## Estrutura
- `01-pesquisa-ferramentas/` — Rigby2D MCP, Godot, Rive, Animated Drawings,
  Rhubarb: licença, maturidade, decisão.
- `02-arte-original/` — avatar A aprovado (PNG + matriz ASCII 150×136),
  guia de expressões e rig v1 (overlay). É a fonte; não redesenhar.
- `03-esqueleto/` — `esqueleto-txai.json`: ossos, âncoras, cadeias IK,
  molas de folha/antena, mapa de visemas Rhubarb. Formato nosso de intercâmbio.
- `04-experimento-ascii-articulado/` — código do motor, vídeo-teste
  "O primeiro desenho" (9 s, 1080×1920, 20 fps), prancha e capa.
- `05-rigby2d-mcp/` — auditoria de maturidade/segurança do Rigby2D e
  integração preparada (não executada; ver limite de segurança).
- `06-godot-rive/` — caminho de ambiente interativo e riscos.
- `07-rhubarb-visemas/` — boca a partir da voz, pt-BR, comando previsto.
- `08-testes-evidencias/` — o que foi demonstrado, QC, limites, próximos testes.

## Comandos
```bash
# Regerar o experimento (Python 3 + Pillow + numpy + ffmpeg)
cd 04-experimento-ascii-articulado
python3 build_ascii_articulado.py
# (lê a arte de ../avatar-txai-cyborg/ na árvore original do projeto;
#  nesta pasta a cópia da arte está em 02-arte-original/)

# Rigby2D MCP — NÃO executado; só com aprovação e pasta descartável:
# node src/mcp/server.js --root <pasta-descartavel-do-projeto>

# Rhubarb — quando instalado de fonte oficial:
# rhubarb -r phonetic -f json -o visemas.json locucao.wav
```

## Versões conferidas (2026-12-13)
- Rigby2D 0.6.2, commit `20b1f6e…` (2026-12-12), MIT ou Apache-2.0, public beta.
- Node local v24.22.1 (requisito Rigby: 20+). Godot/Rive/Rhubarb: não instalados.
- Animated Drawings: MIT, repo arquivado em 2025-09-03 (referência apenas).
- Godot MIT; Rive runtimes MIT / editor comercial; Rhubarb MIT.

## Segurança
- Nenhum token, senha ou chave nesta pasta. MCP Rigby é local (stdio) e não
  pede conta; `--root` deve apontar só para cópia descartável do projeto.
- Código de terceiro não foi executado: o clone do Rigby2D foi sinalizado na
  checagem automática de risco; fizemos leitura estática e documental.
  Executar exige aprovação explícita de Marcos, em ambiente isolado.
- Edições via ferramenta externa sempre sobre cópia (`output`), nunca sobre
  a arte original. Export aberto (JSON) guardado do nosso lado sempre.
