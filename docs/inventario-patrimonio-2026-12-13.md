# Inventário do patrimônio TxAI — 2026-12-13

Transferência pedida por Marcos: memória, arquivos, inventário e engenharia para este repo, em PRs pequenos.
Este PR é o **inventário**: o que existe, onde fica, com hash e direitos. Nada de binário no repo público.

- Itens inventariados: **2341** (~4.75 GB)
- Texto/código: 280; candidatos a repo após revisão humana: 225
- Drive (hash aqui): 2116 itens
- Excluídos: registros de sincronização locais, `__pycache__`, miniaturas.
- Licença do TxAI: **pendente de decisão de Marcos**. Hash ≠ autorização de publicação.
- Estados: produzido ≠ admitido ≠ reproduzido ≠ integrado ≠ aceito. Integração não é homologação nem deploy.

## Por extensão

| ext | itens | MB |
|---|---|---|
| .jpg | 1460 | 708.1 |
| .png | 376 | 480.1 |
| .mp3 | 95 | 70.3 |
| .md | 85 | 0.4 |
| .py | 76 | 0.7 |
| .mp4 | 63 | 3107.0 |
| .json | 61 | 0.1 |
| .txt | 53 | 0.5 |
| .webp | 30 | 23.6 |
| .zip | 17 | 296.7 |
| .gif | 10 | 33.8 |
| .wav | 8 | 31.9 |
| .html | 3 | 0.1 |
| .jsonl | 2 | 0.0 |
| .log | 2 | 0.2 |

## Maiores conjuntos

| conjunto | itens | MB |
|---|---|---|
| txai-apresentacao-terminal | 1073 | 747.6 |
| txai-ascii-articulado | 377 | 194.1 |
| proposta-desenho-meio | 64 | 29.8 |
| transmissao001-kit-producao | 59 | 20.6 |
| proposta-inspiracao-rica | 58 | 413.5 |
| txai-gpt-expressoes | 57 | 195.3 |
| proposta-materia-viva | 47 | 127.6 |
| proposta-fusao-real | 43 | 1540.9 |
| proposta-silhueta | 40 | 69.3 |
| proposta-imagens-narrativa-v2 | 28 | 54.9 |
| txai-rig-v2 | 28 | 35.6 |
| proposta-desenho-filme | 23 | 47.1 |
| acervo-fotos-itaperuna-puris-2026-12-13 | 22 | 13.0 |
| proposta-desenho-intermediario | 20 | 10.5 |
| filme-terminal | 19 | 13.1 |
| proposta-imagens-narrativa | 18 | 30.9 |
| proposta-imagens-reais-caracteres | 18 | 28.3 |
| proposta-imagens-reais-ascii | 17 | 26.2 |
| txai-repo-motor-rig | 17 | 0.1 |
| proposta-visual-terminal | 15 | 20.4 |
| acervo-fotos-melhores-2026-12-13 | 12 | 15.6 |
| microcena-presenca-3versoes | 12 | 59.5 |
| proposta-ascii-classica | 10 | 5.9 |
| txai-ciclo-operacional | 10 | 0.0 |
| avatar-txai-realista | 9 | 9.4 |

## Direitos e divulgação (reclassificação por origem, fechamento 2026-12-13)

A classificação inicial derivava sobretudo da extensão e usava 3 textos
genéricos — insuficiente para autorizar publicação/reuso. Agora cada item tem
`rights_class` e `disclosure` por origem conhecida; sem prova, `nao-verificado`:

| rights_class | itens | divulgação |
|---|---|---|
| catalogo-licencas | 39 | conforme catálogo item a item (domínio público/CC BY-SA, crédito) |
| derivado-foto-real | 193 | conforme catálogo item a item |
| autoria-propria-licenca-pendente | 177 | candidato após revisão humana |
| autoria-chatgpt-licenca-pendente | 57 | candidato após revisão humana |
| gerado-ou-derivado-licenca-pendente | 1779 | não publicar sem revisão de direitos |
| estrategia-ou-pessoal | 9 | não divulgar sem revisão humana (fora do repo público) |
| nao-verificado | 87 | não divulgar sem revisão humana (metadados/logs de geração) |

Classificação por origem não é verificação item a item de cada arquivo, e
nenhuma classe concede licença: a licença do TxAI segue pendente de Marcos.

## Como regenerar

`python3 tools/inventario_patrimonio.py <pasta-do-patrimonio> docs/inventario-patrimonio-2026-12-13.json`

## Engenharia (ENG-01–12, proporcional)

- ENG-01 continuidade: inventário recuperável sem o Muse. ENG-05 proteção/admissão: direitos e destino por item, segredo fora do repo público.
- ENG-06 aprendizagem com falhas: versões rejeitadas entram no inventário como produzido, não somem.
- ENG-08 revisão independente: ChatGPT/Marcos revisam antes de integrar. ENG-09 integridade: SHA-256 por item.
- Lacunas honestas: custo computacional não medido; CI inexistente; licença pendente; itens do Drive conferidos por pasta, não hash a hash nesta passagem.
