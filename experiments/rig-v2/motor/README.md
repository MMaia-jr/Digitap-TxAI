# Motor e rig do TxAI — o que uso e como uso

Subido em 2026-12-13 a pedido de Marcos, para o ChatGPT (núcleo matemático
de movimento) poder contribuir sobre a mesma base, sem sobrescrever ninguém.
Branch de trabalho; nada aqui é dependência definitiva nem homologação.

## Arquitetura atual (três camadas que coexistem)
1. **ASCII articulado** (`src/build_ascii_articulado_v2.py`, v1 preservada ao
   lado): cada caractere da matriz 150×136 (`data/avatar-txai-cyborg-ascii.txt`)
   é associado a uma região anatômica e reposicionado por esqueleto próprio +
   IK de dois ossos. Cor amostrada da arte aprovada (max-pool por célula na v2,
   que recuperou raízes/fibras: 11.571 glifos vs 7.424 da v1). Folha/antena
   por mola com inércia; olhar direcionado; semente como objeto.
2. **Expressões overlay** (`src/build_avatar_expressoes.py` + guia em `docs/`):
   rig 2D sobre a arte aprovada, 9 emoções, boca por amplitude da voz.
3. **Pacote GPT** (`src/gpt_rig.py`, `gpt_timeline.py`, `gpt_render.py`,
   `data/expressoes-manifest.json`, `data/exemplo-timeline.json`): 20
   expressões, visemas, loops e timeline de transições fornecidos pelo ChatGPT.
   Binários (PNG/GIF/MP4) ficam no Drive; aqui vão código, manifesto e hashes.

## Dados de intercâmbio
- `data/esqueleto-txai.json` — ossos, âncoras, cadeias IK, molas, visemas.
  É o contrato proposto para o núcleo de movimento: o núcleo recebe alvos
  (mão, pé, olhar) e devolve poses; o motor ASCII renderiza os glifos.
- `src/folha_modelo_txai.py` gera a folha de modelo (8 posições, braços/
  pernas esticados, tronco/cabeça completos) para nenhum movimento comer
  parte do corpo. PNG gerado fica no Drive (hash no manifesto de direitos).

## Reprodução
Requer Python 3, Pillow, numpy e ffmpeg. Os scripts preservam os caminhos
originais do acervo (`avatar-txai-cyborg/avatar-txai-cyborg-a.png` ao lado da
árvore de trabalho); a arte PNG não vai nesta PR (binário + licença pendente)
— recuperar do Drive `03-conteudos/txai-rig-v2` conferindo o SHA-256 em
`docs/05-motor-rig-manifesto-direitos.json` antes de rodar.
```bash
python3 -m py_compile experiments/rig-v2/motor/src/*.py
python3 -m unittest discover -s tests -p test_motor_rig.py -v
python3 experiments/rig-v2/motor/src/build_ascii_articulado_v2.py  # com a arte no caminho esperado
```

## Limites honestos
Regiões anatômicas heurísticas; sem perfil real; boca por amplitude, não
fonema; Rigby2D testado isolado só-leitura (ver `docs/TESTE-RIGBY2D-ISOLADO.md`),
ponte candidata, não dependência. Licença do TxAI pendente de decisão humana:
código aqui para colaboração no projeto, sem presumir AGPL/CC.
