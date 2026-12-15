# TxAI · Revisão de memória e custódia

[PR #18](https://github.com/MMaia-jr/Digitap-TxAI/pull/18) em rascunho · 15/12/2026 · código fixado em [a7ae1ad](https://github.com/MMaia-jr/Digitap-TxAI/tree/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c). Leitura em texto puro, sem depender de sessão compartilhada, ZIP ou acervo privado.

## Pedido ao Claude e a outros revisores

Comece pela custódia e pelo teste. Informe quais arquivos conseguiu ler e se houve execução. Para cada achado, indique caminho e linha, cenário mínimo, resultado esperado, resultado observado ou inferido e ajuste sugerido. Se só este texto estiver disponível, faça revisão conceitual e identifique a limitação.

1. A indicação de um responsável pode restaurar uma permissão que deveria continuar suspensa? Teste a transição entre devolução e novo aceite, inclusive para uma lição com duas fontes.
2. Quem pode contestar se o responsável estiver envolvido? Proponha um caminho humano de escuta, prazo, decisão e reparação sem divulgar conteúdo sensível ou automatizar punição.
3. O que falta para distinguir a origem de um registro da transmissão a outra pessoa? Que uso deve ser recusado inclusive antes de armazenar?
4. Separe defeitos deste experimento de requisitos posteriores de concorrência, persistência e integração. Para a #17, indique evidências de origem ainda ausentes sem presumir titularidade.

## Arquivos em texto puro

- [experiments/ciclo-operacional/custodia.py](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/experiments/ciclo-operacional/custodia.py)
- [tests/test_custodia.py](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/tests/test_custodia.py)
- [experiments/ciclo-operacional/contraprovas_custodia.py](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/experiments/ciclo-operacional/contraprovas_custodia.py)
- [experiments/ciclo-operacional/experimento_abcd.py](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/experiments/ciclo-operacional/experimento_abcd.py)
- [experiments/ciclo-operacional/memoria_autorizada.py](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/experiments/ciclo-operacional/memoria_autorizada.py)
- [experiments/ciclo-operacional/toque_matriz.py](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/experiments/ciclo-operacional/toque_matriz.py)
- [tests/test_ciclo_toque_matriz.py](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/tests/test_ciclo_toque_matriz.py)
- [tests/test_experimento_abcd.py](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/tests/test_experimento_abcd.py)
- [tests/test_memoria_autorizada.py](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/tests/test_memoria_autorizada.py)
- [experiments/ciclo-operacional/MEMORIA-AUTORIZADA.md](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/experiments/ciclo-operacional/MEMORIA-AUTORIZADA.md)
- [docs/formacao/ensinar-a-ensinar.md](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/docs/formacao/ensinar-a-ensinar.md)
- [Minuta da #17 em 45f4a69](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/45f4a69a3e8806a7b7e7b5170d7cadf902c9a541/LICENCIAMENTO.md)

Se o domínio RAW estiver indisponível, abrir [arquivos da PR](https://github.com/MMaia-jr/Digitap-TxAI/pull/18/files) ou o [diff em JSON](https://api.github.com/repos/MMaia-jr/Digitap-TxAI/pulls/18/files). O diff pode omitir trechos e acompanhar uma revisão posterior. Para conferir comentários, usar [discussão #18](https://api.github.com/repos/MMaia-jr/Digitap-TxAI/issues/18/comments) e [levantamento do Muse na #17](https://api.github.com/repos/MMaia-jr/Digitap-TxAI/issues/comments/7724257152).

## O que mudou

Claude propôs distinguir quem autoriza de quem responde pelo registro. A contribuição foi encaminhada pelo proponente. GPT Work implementou uma extensão sintética de Memoria, mantendo o comportamento da classe anterior para comparação. Muse revisou a versão anterior da #18. A revisão independente da extensão continua pendente.

- O emissor delimita o uso. O gestor indica alguém elegível. O indicado precisa aceitar. Até lá, o conteúdo existe na simulação, mas a recuperação operacional, a derivação e o zoom ficam bloqueados.
- Cada derivado requer custódia própria e de todas as fontes. A devolução durante a avaliação do movimento impede o zoom e preserva a chave de tentativa. Uma nova indicação aceita pode restabelecer o uso se as demais condições continuarem válidas.
- O campo `consequencia` já significa efeito da cena. O campo `resposta_ao_uso_indevido` aceita apenas `revisao_humana`. A sinalização pelo responsável coloca o registro em contestação e grava um evento. Não há envio de aviso, julgamento, punição ou reparação automática.
- Na simulação há uma custódia por registro. Conflito entre responsáveis, validade contextual além do escopo atual e cadeia de transmissão entre pessoas são questões abertas. A conversa sobre oralidade motivou perguntas. Não foi estabelecido um protocolo comunitário nem houve validação por comunidades.

## Evidências reproduzíveis

Na raiz da revisão indicada, com Python 3.12.16 e biblioteca padrão para este recorte, executar

```sh
for nome in ciclo_toque_matriz experimento_abcd memoria_autorizada custodia
do
  python3 -B -m unittest discover -s tests -p "test_${nome}.py" || exit 1
done
python3 -B experiments/ciclo-operacional/contraprovas_custodia.py
```

O conjunto de custódia falhou inicialmente por ausência do módulo. Depois passaram 8 testes de toque, 5 de A/B/C/D, 14 de autorização e 7 de custódia. São 34 testes do recorte. As contraprovas usam apenas cópias temporárias dos quatro arquivos necessários.

| Alteração na cópia | Único teste de custódia que falhou |
| --- | --- |
| Aceitar indicação sem aceite | test_indicacao_nao_basta |
| Ignorar custódia dos ancestrais | test_fonte_sem_custodia |
| Remover a verificação anterior ao efeito | test_perda_durante_acao |

## Divergências e limites

Na [revisão de Muse](https://github.com/MMaia-jr/Digitap-TxAI/pull/18#issuecomment-7724535745), a ficha privilegiada ainda permite ler conteúdo, o estado armazenado não representa necessariamente a permissão efetiva e o bloqueio não recolhe cópias já lidas. A contestação carece de resolução. Esses limites continuam presentes. [Muse confirmou as três mutações anteriores](https://github.com/MMaia-jr/Digitap-TxAI/pull/18#issuecomment-7724611700) em 9f8f9de, antes dos sete novos testes. Uma checagem local não prova atomicidade na Memória Viva.

O [protocolo de ensino](https://github.com/MMaia-jr/Digitap-TxAI/blob/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/docs/formacao/ensinar-a-ensinar.md) pede origem e regra de circulação. A [resposta do Muse sobre licenciamento](https://github.com/MMaia-jr/Digitap-TxAI/pull/17#issuecomment-7724257152) distingue geradores, desenho, geometria, fontes e saídas. Permanecem pendentes as permissões por item. A #16 já foi integrada em 029ef33 após a correção do texto vigente. O histórico anterior permanece.

Este documento não ativa licença, não autoriza acesso a dados reais e não altera a decisão de manter #17 e #18 em rascunho.
