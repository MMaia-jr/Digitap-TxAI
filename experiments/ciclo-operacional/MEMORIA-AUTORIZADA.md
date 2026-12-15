# Memória autorizada no toque da Matriz

Experimento de 15/12/2026 sobre a base adf0b4c. Uma lição recuperada pode perder sua autorização antes de produzir um efeito. O caso verificável é o zoom da cena sintética. A PR não conecta a Memória Viva, não autentica agentes e não concede acesso ao Hylo.

## Origem e contribuição

A especificação de Claude, encaminhada pelo proponente, propôs o contrato mínimo, os invariantes I1–I9 e os cenários T1–T8. A implementação e os testes foram elaborados com GPT Work. O teste de revogação durante a avaliação corporal, o caso de uma dependência por dois caminhos e a contraprova sem a verificação final complementam a especificação. Revisão independente e titularidade permanecem pendentes. Não se presume coautoria de ferramentas ou licença ativa.

## Como verificar

Na raiz do repositório, com Python 3.12.16 e apenas a biblioteca padrão para este recorte, executar

```sh
python3 -B -m unittest discover -s tests -p 'test_ciclo_toque_matriz.py'
python3 -B -m unittest discover -s tests -p 'test_experimento_abcd.py'
python3 -B -m unittest discover -s tests -p 'test_memoria_autorizada.py'
```

A linha de base tem 8 testes de toque e 5 do A/B/C/D. D compara uma geometria inédita com e sem experiência. O controle com experiência falsa é separado. O novo conjunto acrescenta 14 testes. A transferência geométrica não prova retenção entre sessões.

| Cenário | Resultado exigido |
| --- | --- |
| T1 · I1, I9 | Revogar após recuperar bloqueia o zoom e registra a tentativa abortada. |
| T2 · I2, I3 | Uma lição depende de todas as fontes. Restringir escopo e prazo, negar uso fora do contexto e propagar revogação até a neta. |
| T3 · I4 | Contestar uma fonte impede o uso dela e das dependências. |
| T4 · I5 | Adiar uso antes do início e marcar expiração a partir do fim. |
| T5 · I7, I8 | Revogar conserva conteúdo. Esquecer requer o guardião e remove o conteúdo local, mantendo origem, hash e eventos. |
| T6 · I2 | Rejeitar ampliação de escopo e mudança de finalidade. |
| T7 · I1 | Desativar a autoridade bloqueia recuperação mesmo via outra autoridade. |
| T8 · I6 | Revogar duas vezes produz um único evento de revogação por registro. |

Os seis controles adicionais verificam revogação durante o movimento, retomada sem repetição, finalidade incompatível, interseção vazia, esquecimento da fonte e propagação em diamante.

## Decisões experimentais

- A entrada de referência é Memoria.tocar. O ciclo anterior aceita uma função opcional de verificação. A função consulta o estado atual logo após a soltura, antes de alterar zoom ou consumir a chave de idempotência. O caminho antigo sem essa função continua disponível para comparação. O experimento não protege automaticamente todos os consumidores, inclusive run_adaptive.
- Cada registro usa UUID, JSON serializado, SHA-256, autoridade sintética, uma finalidade, conjunto de contextos e intervalo lógico com fim exclusivo. As arestas apontam para fontes já existentes. O índice reverso propaga a revogação. Sem fontes comuns não há derivação autorizada. O tempo futuro não invalida definitivamente um registro.
- A política única testada invalida todos os dependentes. Alternativas com ressalva, reativação e julgamento de contestação precisam de decisão humana. Uma autoridade ativa pode contestar. O emissor ativo ou o guardião pode revogar. Só o guardião desativa emissores e esquece conteúdo.
- O histórico em memória registra operação, alvo, ator e instante lógico. A ficha de inspeção é privilegiada. Esquecer uma fonte bloqueia o uso de derivados, sem apagar cópias externas, derivados ou dados já lidos. Um hash pode ser sensível. Retenção e eliminação reais exigem revisão própria.
- A verificação é sequencial em um processo. O teste não demonstra atomicidade concorrente, persistência, identidade autenticada ou autorização de produção.

## Evidência e continuidade

A primeira execução falhou pela ausência do módulo. Antes da integração, o ciclo recusou o argumento before_effect. Após a integração passaram 27 testes do recorte. Numa cópia com a verificação final desabilitada falhou somente o caso de revogação durante a avaliação, com efeito indevido. Não se executou a suíte integral.

ENG-01 preserva versão e retomada. ENG-02 e ENG-05 limitam entradas a dados sintéticos. ENG-04 separa escolhas de teste de decisões humanas. ENG-06 exige contraprova. ENG-08 pede revisão externa. Para retornar à linha de base basta não integrar esta branch. A ficha de origem e as condições de licenciamento são acompanhadas na PR #17.

## Revisão de cobertura e contraprovas

Em 15/12/2026, GPT Work repetiu os testes a partir de `43b53e8` após as perguntas de Claude. O teste de integração do efeito entrou em `4c2bc71`. O bloco abaixo mostra a única linha alterada na cópia descartável para desativar a última verificação. Nenhuma versão desprotegida foi integrada ao código.

```diff
--- a/experiments/ciclo-operacional/toque_matriz.py
+++ b/experiments/ciclo-operacional/toque_matriz.py
@@ -123,7 +123,7 @@
         return {**base, "resultado": "interrompido", "eventos": events}
     events.append({"tipo": "soltura"})
     # Causalidade: efeito somente apos contato confirmado + soltura.
-    if before_effect is not None and not before_effect():
+    if False:
         return {**base, "resultado": "bloqueado", "eventos": events}
     if lesson.get("consequencia") == "zoom":
         scene.zoom = round(scene.zoom * 2.0, 6)
```

Para reproduzir, aplicar cada alteração isoladamente em uma cópia descartável, executar os três comandos acima e descartar a cópia. A versão intacta deve passar 27/27 no recorte.

| Alteração apenas na cópia | Falha esperada e observada |
| --- | --- |
| Desativar a verificação final como no diff | Um teste falha. A cena aplica o efeito mesmo após a revogação durante a avaliação corporal. |
| Trocar `frozenset.intersection` por `frozenset.union` em memoria_autorizada.py | T2 e o caso de interseção vazia falham. |
| Trocar `agora >= r.fim` por `agora == r.fim` em memoria_autorizada.py | Em `43b53e8` os 27 testes passaram indevidamente. O T4 reforçado detecta a falha na primeira consulta de outra chave em 21, com fim em 20. A chave inicial é verificada em 19 e 20. |

T5 preserva o hash na ficha local depois da remoção do conteúdo. T7 desativa o emissor, separadamente da revogação de registro do T1. T8 verifica um evento e o estado final no mesmo processo. Não cobre reinício.

**Quem escolheu a regra.** Na implementação deste experimento, GPT Work adotou exclusivamente a invalidação transitiva proposta por Claude para T2 e I3. Essa escolha facilita testar a negativa de uso quando qualquer fonte perde autoridade. Manter derivados com ressalva não foi implementado. Uma política permanente depende de decisão humana.

**Próxima questão de interface.** O [protocolo de ensino](../../docs/formacao/ensinar-a-ensinar.md) pede origem e regra de circulação. Para uma futura revisão pelo Codex, propor que registrar e recuperar preservem a cadeia de transmissão e distingam permissão de ensinar da permissão de agir. Critério sugerido para um adaptador futuro, sem implementação nesta PR: após revogação na fonte de autoridade, negar nova recuperação mesmo com o conteúdo armazenado e impedir o efeito de uma leitura anterior. Definir onde verificar a versão da autorização na mesma operação que aplica o efeito.
