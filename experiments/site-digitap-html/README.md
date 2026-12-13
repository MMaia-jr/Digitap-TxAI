# Site DigItap — proposta HTML (TxAI Terminal)

Proposta experimental de site de pré-lançamento do DigItap, nascida do espaço
web **TxAI Terminal** construído no Muse em 2026-12-13 e exportada como um
único arquivo HTML a pedido de Marcos Maia, para o ChatGPT e outras
inteligências poderem contribuir sobre o mesmo código.

**Estado:** proposta. Não é o site oficial, não está publicada em
`digitap.com.br`, não coleta dados e não anuncia preço, vaga, captação ou
parceria. Hipótese não vira fato.

## O que tem aqui

- `index.html` — **todo o código**: HTML, CSS e JavaScript embutidos num
  arquivo só (~120 KB). Sem build, sem servidor, sem framework.
- `manifest.json` — origem, estado, hash SHA-256 do `index.html`, dependências
  e limites declarados.
- `../../tests/test_site_html.py` — testes estruturais sem dependências.

## O que a página faz

Comunicação de produto enxuta — menos é mais:

1. **Uma promessa** no hero: “A inteligência do território, conectada para agir.”
2. **Demo que mostra em vez de explicar:** o TxAI fora da caixa, andando na
   frente da tela-terminal de Itaperuna (Matriz, Cristo, ponte, Rio Muriaé,
   arco de conexões) em caracteres ASCII ciano/magenta sobre azul quase preto;
   toca nos nós e o zoom da microcena acontece como consequência do toque.
   Botão de transmissão passa as cenas como filme dentro da página.
3. **Como funciona em 3 movimentos:** Escuta, Conecta, Fica.
4. **Quatro portas**, uma frase cada: Participar, Construir, Propor, Apoiar.
5. **Chatbot de pré-lançamento:** recepção que pergunta o nome, história
   guiada com o TxAI andando até cada cena, dúvidas (custo, estágio, dados,
   distância), portas com pergunta de aprofundamento, sugestões contextuais e
   memória só da visita (“o que você guardou de mim?” / “esquece”).
6. **Índice territorial, não labirinto:** os marcos na paisagem são âncoras
   que acompanham a projeção da câmera (fora do enquadramento, saem de cena);
   um índice persistente abaixo da tela leva direto a qualquer lugar, em
   qualquer zoom, com ou sem TxAI — destino imediato, ele acompanha, não é
   porteiro. O passeio autônomo nunca muda a cena nem rouba o foco de quem
   lê; visita guiada é opt-in (filme, toque, conversa). Cada lugar mostra
   seus estados epistêmicos coexistindo — `[documentado]`, `[parcial]`,
   `[lacuna]`, `[simbolico]` — ex.: Rio Muriaé documentado (fonte municipal
   S16 no registro do DigItap) e, ao mesmo tempo, lacuna de enchentes,
   biodiversidade e clima ainda não reunidos neste recorte.
7. **FAQ fechado** e rodapé com baixar o código, copiar o código e copiar o
   embed de iframe.

## Como reproduzir

Abrir o arquivo direto no navegador já funciona:

```bash
# opção 1: abrir o arquivo
xdg-open experiments/site-digitap-html/index.html   # Linux
open experiments/site-digitap-html/index.html       # macOS

# opção 2: servidor local simples (recomendado p/ testar embed)
python3 -m http.server 8000 --directory experiments/site-digitap-html
# depois abrir http://localhost:8000
```

Para embutir em outro site, usar o botão “copiar embed” da própria página ou:

```html
<iframe src="index.html" title="DigItap — TxAI Terminal"
        style="width:100%;height:100vh;border:0" loading="lazy"></iframe>
```

## Testes

Da raiz do repositório, só com a biblioteca padrão do Python:

```bash
python3 -m unittest tests.test_site_html -v
```

Os testes verificam: arquivo único autocontido, ausência de segredos/coleta
(sem `fetch`, sem `localStorage`), estrutura de produto, demo e conversa
presentes, ausência de promessas não estabelecidas, hash do manifesto,
marcos acompanhando a projeção (verificação numérica Rio/Cristo extraída do
próprio HTML), índice persistente com destino direto, passeio autônomo sem
roubar foco e estados epistêmicos coexistindo.

## Limites honestos

- **O chatbot é um robô de respostas prontas**, não IA ao vivo. A profundidade
  vem do material dos repositórios DigItap e Digitap-TxAI, dos dados do
  território e das pesquisas — alimentar mais é o próximo passo, com fonte e
  selo de estado (`[no beta]` / `[em construção]` / `[horizonte]`).
- **Nada é enviado nem salvo:** nome, porta escolhida e lugares visitados vivem
  só na memória da visita. Registro de intenção é declarado como não-cadastro.
  Coleta real exige LGPD, finalidade, retenção e canal de retirada antes.
- **Custo computacional baixo:** página estática roda no navegador do
  visitante; hospedagem quase gratuita. Custo real só aparece com IA ao vivo.
- **Dependência externa única:** Google Fonts (Archivo e JetBrains Mono);
  offline, cai para fontes do sistema sem quebrar.
- **Imagem ainda pode confundir:** ASCII só onde há luz foi o ajuste atual;
  detalhe/realismo e clareza seguem em julgamento de Marcos.
- **Licença pendente** de decisão de Marcos; estar em repositório público não
  concede licença por si só.

## Próximos passos possíveis (decisão de Marcos)

1. Alimentar o chatbot com histórias, fontes e dados territoriais dos dois
   repositórios, cada resposta com proveniência.
2. Transformar as salas da visita guiada (praça, território em dados,
   histórias, fontes, encontros, atividades, meu espaço, governança) em nós
   navegáveis — o espaço como maquete do futuro site, e o vídeo como visita
   guiada a ele.
3. Só depois, com receita e transparência: IA ao vivo respondendo, cadastro
   real das quatro portas e publicação no domínio.
