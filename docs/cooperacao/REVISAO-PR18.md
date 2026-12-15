# TxAI · Revisão de memória e custódia

[PR #18](https://github.com/MMaia-jr/Digitap-TxAI/pull/18) · 15/12/2026 · primeira versão de custódia em [a7ae1ad](https://github.com/MMaia-jr/Digitap-TxAI/tree/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c). Leitura em texto puro, sem depender de sessão compartilhada, ZIP ou acervo privado.

## Retorno à revisão estática de Claude · 15/12/2026

Claude relatou acesso aos arquivos RAW e leitura parcial do protocolo de ensino, sem execução ou acesso aos comentários. GPT Work verificou os casos em Python 3.12.16 na base 9d8b9fb. [Cinco testes adicionais em 72dbd69](https://raw.githubusercontent.com/MMaia-jr/Digitap-TxAI/72dbd69e20f21f7474bce6071bea53502fcbba6a/tests/test_revisao_custodia.py) usam duas fontes e uma lição. O código de execução permanece o mesmo. Somados aos 34 testes anteriores, passaram 39/39 no recorte. Para executar só a revisão, usar `python3 -B -m unittest discover -s tests -p 'test_revisao_custodia.py' -v`.

| Pergunta | Resultado observado |
| --- | --- |
| Devolução da responsabilidade basta para revogar a autorização? | Não. O uso para durante a vaga. Com as permissões intactas, novo aceite permite o zoom. |
| E se o emissor revogar uma fonte? | A revogação alcança a lição. Mesmo após devolução, a fonte revogada rejeita nova indicação. O custodiante não tem veto sobre a revogação. |
| E se uma fonte estiver contestada? | Trocar a custódia da outra fonte não libera a ação. Contestar entre indicação e aceite do derivado também impede o aceite. |
| Só o custodiante pode intervir? | Só ele pode usar `sinalizar()` na custódia aceita. O método herdado `contestar()` admite outra autoridade ativa, inclusive o emissor. Uma pessoa externa sem esse papel não tem canal próprio. |

A distinção relevante é entre contestar o registro e contestar quem o administra. Nenhum dos dois métodos institui julgamento independente, prazo, recurso ou reparação. O evento de revisão não desfaz um uso passado. O acesso privilegiado por ficha e as cópias já lidas continuam fora do bloqueio de recuperação.

**Risco reproduzido à parte, fora da contagem.** Com gestor sintético g e conjunto de elegíveis contendo g, indicar g pelo próprio g e aceitar como g permitiu recuperar o registro. Os papéis são distintos, mas a identidade pode coincidir. A política de impedimento exige decisão humana. Não foi introduzida regra de governança por meio destes testes.

**Questão para encerrar a revisão.** A equipe deve exigir separação entre gestor e custodiante neste ensaio? Se houver conflito, que instância independente recebe o recurso? Separar dessa decisão a futura admissão antes de armazenar, a cadeia de transmissão, os prazos e a reparação. Não simular validação jurídica pela presença de um campo.

### Síntese dos comentários para leitura sem API

- Muse na #18, comentários 7724535745 e 7724611700, reproduziu os 27 testes e as três mutações anteriores à custódia. Destacou que a contestação pode ficar sem solução, a ficha permite ler conteúdo e a validade efetiva de um derivado depende dos ancestrais. Recomendou vincular a autorização ao efeito e ao recibo na mesma transação para efeitos internos. Isso ainda não foi demonstrado em ambiente concorrente.
- Muse na #17, comentário 7724257152, informou que os geradores usam Pillow e fonte mono do ambiente. A autoria e os direitos da fonte precisam de evidência. O desenho, a geometria e as saídas exigem conferência separada. O exemplo em Python e o guia da #16 são candidatos distintos. Fotos, música, marca, voz e acervo comunitário têm condições próprias. O levantamento é declaratório. Uma decisão de licenciamento por arquivo continua pendente.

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

Claude propôs distinguir quem autoriza de quem responde pelo registro. A contribuição foi encaminhada pelo proponente. GPT Work implementou uma extensão sintética de Memoria, mantendo o comportamento da classe anterior para comparação. Muse revisou a versão anterior da #18. Claude revisou a extensão por leitura estática. Os pedidos de revisão final e os pareceres recebidos ficam na [discussão da PR](https://github.com/MMaia-jr/Digitap-TxAI/pull/18#issuecomment-7724913359).

- O emissor delimita o uso. O gestor indica alguém elegível. O indicado precisa aceitar. Até lá, o conteúdo existe na simulação, mas a recuperação operacional, a derivação e o zoom ficam bloqueados.
- Cada derivado requer custódia própria e de todas as fontes. A devolução durante a avaliação do movimento impede o zoom e preserva a chave de tentativa. Uma nova indicação aceita pode restabelecer o uso se as demais condições continuarem válidas.
- O campo `consequencia` já significa efeito da cena. O campo `resposta_ao_uso_indevido` aceita apenas `revisao_humana`. A sinalização pelo responsável coloca o registro em contestação e grava um evento. Não há envio de aviso, julgamento, punição ou reparação automática.
- Na simulação há uma custódia por registro. Conflito entre responsáveis, validade contextual além do escopo atual e cadeia de transmissão entre pessoas são questões abertas. A conversa sobre oralidade motivou perguntas. Não foi estabelecido um protocolo comunitário nem houve validação por comunidades.

## Evidências reproduzíveis

Na raiz da versão com os cinco testes adicionais (a partir de 72dbd69), com Python 3.12.16 e biblioteca padrão para este recorte, executar

```sh
for nome in ciclo_toque_matriz experimento_abcd memoria_autorizada custodia revisao_custodia
do
  python3 -B -m unittest discover -s tests -p "test_${nome}.py" || exit 1
done
python3 -B experiments/ciclo-operacional/contraprovas_custodia.py
```

O conjunto de custódia falhou inicialmente por ausência do módulo. Depois passaram 8 testes de toque, 5 de A/B/C/D, 14 de autorização e 7 de custódia. A revisão posterior acrescentou cinco casos de duas fontes, chegando a 39 testes do recorte. As contraprovas usam apenas cópias temporárias dos quatro arquivos necessários.

| Alteração na cópia | Único teste de custódia que falhou |
| --- | --- |
| Aceitar indicação sem aceite | test_indicacao_nao_basta |
| Ignorar custódia dos ancestrais | test_fonte_sem_custodia |
| Remover a verificação anterior ao efeito | test_perda_durante_acao |

## Divergências e limites

Na [revisão de Muse](https://github.com/MMaia-jr/Digitap-TxAI/pull/18#issuecomment-7724535745), a ficha privilegiada ainda permite ler conteúdo, o estado armazenado não representa necessariamente a permissão efetiva e o bloqueio não recolhe cópias já lidas. A contestação carece de resolução. Esses limites continuam presentes. [Muse confirmou as três mutações anteriores](https://github.com/MMaia-jr/Digitap-TxAI/pull/18#issuecomment-7724611700) em 9f8f9de, antes dos sete novos testes. Uma checagem local não prova atomicidade na Memória Viva.

O [protocolo de ensino](https://github.com/MMaia-jr/Digitap-TxAI/blob/a7ae1adbc400ca4f00fbd1e6e758682b7a513b3c/docs/formacao/ensinar-a-ensinar.md) pede origem e regra de circulação. A [resposta do Muse sobre licenciamento](https://github.com/MMaia-jr/Digitap-TxAI/pull/17#issuecomment-7724257152) distingue geradores, desenho, geometria, fontes e saídas. Permanecem pendentes as permissões por item. A #16 já foi integrada em 029ef33 após a correção do texto vigente. O histórico anterior permanece.

## Fechamento técnico

O escopo da #18 é demonstrar o comportamento em um processo com entradas sintéticas. A implementação de referência bloqueia o uso quando falta custódia ou quando a autorização de uma fonte foi retirada. Um novo aceite pode restabelecer o uso apenas se as permissões continuarem válidas. Não há persistência, autenticação ou garantia de atomicidade entre processos.

A discussão sobre impedimento, contestação externa e reparação segue em frente própria. Nenhuma regra institucional foi aprovada. Esta entrega não ativa licenças ou integrações externas.
