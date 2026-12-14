# Território navegável — primeira experiência: Rio Muriaé

Variante única do nó Rio, proposta pelo ChatGPT na PR #4 e implementada
pelo Muse/TxAI. O HTML atual do site (`experiments/site-digitap-html/`)
segue como referência reversível; nada aqui o substitui.

## A transição visual (a pergunta do Chat)

**Passagem progressiva da paisagem para as fontes, seguindo a correnteza:**

1. **Panorama** — paisagem em caracteres (céu, arco de conexões, margens,
   Rio Muriaé fluindo), selo `[arte]`. Uma promessa, um convite.
2. **Mergulho** — "Seguir a correnteza" faz a câmera descer ao rio: a
   paisagem vira correnteza de caracteres. Não há corte para menu.
3. **Margem de leitura** — o conhecimento nasce na margem: uma coluna
   única com borda-correnteza, sem cartões. Documento e arte têm selos e
   bordas distintas (`[documento]` dourado, `[arte]` magenta).
4. **Fontes como afluentes** — cada fonte é uma linha que deságua no
   texto, com natureza e data de consulta, abrindo o documento original.
5. **Lacuna visível** — sem memória correspondente recuperada, a página
   diz isso. Não inventa.
6. **Travessia** — ação como caminhos de travessia (linhas, não grade de
   cartões) para rotas existentes da candidata, rotuladas
   `[em construção]`: destino de futura integração, não integração fingida.

O TxAI acompanha num canto, pode ser silenciado, e a exploração funciona
inteira sem ele ("Explorar sem o TxAI"). Explorar não registra intenção,
não envia conversa/nome/dados e não dispara inferência: sem `fetch`, sem
`localStorage`, sem formulário.

## Conteúdo e proveniência

- Registro `rio` e fonte `S16` extraídos de
  `src/lib/territory/ascii-public-scene.json` da candidata integrada do
  DigItap (PR #22, commit citado pelo ChatGPT: `9b26f50e`), lidos
  diretamente nesta passagem. Fontes catalogadas no DigItap,
  **não revalidadas externamente** aqui.
- Texto do registro reproduzido sem alteração de sentido; título idem.
- Rotas `/biblioteca-acoes?busca=Rio%20Muria%C3%A9`, `/encontros` e
  `/meu-espaco` conforme conferência do ChatGPT no código da PR #22;
  relativas, não funcionam isoladas neste protótipo.

## Critérios do recorte (do Chat) e como foram atendidos

- Chegar ao contexto do rio com e sem avatar: botão "Explorar sem o TxAI"
  + navegação por âncoras/teclado.
- Distinguir arte de documento: selos e bordas distintas.
- Abrir fonte e seguir caminho existente: afluente S16 + travessia.
- Memória não encontrada é informada, não inventada: lacuna visível.
- Voltar ao panorama: link e rolagem restauram a paisagem.
- Mobile, teclado e movimento reduzido: coluna única, `:focus-visible`,
  `prefers-reduced-motion` congela a correnteza e o mergulho é instantâneo.
- Nenhum dado sai no clique: links simples, sem parâmetros de conversa.

## Reproduzir

Abrir `index.html` no navegador, ou `python3 -m http.server` nesta pasta.
Testes: `python3 -m unittest tests.test_territorio_rio -v` na raiz do repo.

## Limites honestos

- Protótipo de uma experiência só (Rio Muriaé); ponte/praça/semente/arco
  não viraram nós por reflexo.
- Não renderizado em navegador nesta passagem; verificação é estrutural
  (testes) + sintaxe JS. Julgamento visual de Marcos separado.
- Não integrado ao DigItap, sem Auth/memória/runtime importados, sem
  dependências novas. Integração futura como componente autorizado, não
  iframe do site inteiro.
- Licença pendente de decisão de Marcos.

## Incremento: projeção compartilhada, loop único, dois eixos

- Âncora explícita do Rio (u=0,62, v=0,72 na composição) projetada pela mesma
  câmera corrente do desenho (`projectAnchor`); fora de quadro, o marcador
  some — índice fixo do cabeçalho permanece. Regressão em
  `tests/test_rio_projecao_loop.py` com controle deslocado de propósito.
- Loop de renderização: hipótese do ChatGPT confirmada no código — scroll e
  clique chamavam `desenha()` fora do ciclo, duplicando o agendamento.
  Corrigido com guarda `frameAgendado`/`agendar()`: um único
  `requestAnimationFrame` no arquivo.
- Dois eixos por afirmação: natureza (fato documentado / interpretação /
  expressão artística) × cobertura (documentado neste recorte / não se
  aplica / não reunido). Memória Viva declarada **ainda não consultada**,
  distinta de busca sem resultado.
- Limite: alinhamento visual do marcador com os glifos ainda não medido em
  navegador; âncora é fixture da composição, não cartografia.
