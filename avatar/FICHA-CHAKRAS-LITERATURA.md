# Cores dos chakras conforme a literatura — base B corrigida

Pedido de Marcos (2026-12-14 23:33): "tem que ajustar as cores de acordo
com a literatura dos chakras". 3 opções sobre a mesma base B (objeto
máximo, respiração coerência 5,5–5,5), só a paleta muda. Nada aplicado
no ícone ainda.

## O que a pesquisa achou: duas literaturas

**Moderna (séc. XX, arco-íris)** — a dos livros e aulas atuais:
Mūlādhāra vermelho · Svādhiṣṭhāna laranja · Maṇipūra amarelo ·
Anāhata verde · Viśuddha azul/azul-claro · Ājñā índigo (anil) ·
Sahasrāra violeta **ou branco**.

**Clássica tântrica** — Ṣaṭ-cakra-nirūpaṇa (Pūrṇānanda, 1577; trad.
Arthur Avalon, *The Serpent Power*, 1919): pétalas carmesim, vermelhão,
cor de nuvem de chuva carregada, vermelho da flor bandhūka, roxo
esfumaçado, branco como a lua e, no topo, mais branco que a lua cheia.
O arco-íris não está nos textos sânscritos; é síntese ocidental do
séc. XX (historiador Kurt Leland data a versão comum em 1977).

**Erro da base anterior**: Anāhata verde-menta, Ājñā violeta em vez de
índigo e Sahasrāra rosa-violeta. Corrigido nas três opções.

## As 3 opções (base → topo)

- **A Moderna violeta** — arco-íris corrigido, coronário violeta.
  Recomendada se a referência é a literatura de yoga atual.
- **B Moderna branco** — idem, coronário branco (variante presente na
  literatura moderna e ponte com a clássica).
- **C Clássica 1577** — pétalas do Ṣaṭ-cakra-nirūpaṇa. Repete vermelhos
  e brancos: é fiel ao texto, mas distingue menos a 64px.

Tons clareados só o bastante para legibilidade sobre fundo escuro a
64px (índigo puro e nuvem de chuva somem no preto); matiz preservado.

Fontes consultadas (2026-12-14):
- https://yogide.com/meditation/chakras/colors/
- https://awakenlibrary.com/en/chakras/
- https://www.goldensight.org/journal/why-the-chakras-were-never-a-rainbow/
- https://www.houseofananda.yoga/chakras
- https://www.postliteral.com.br/2026/12/os-chakras-centros-de-energia-e.html

## Ficha ganha-ganha
1. **Ensinar**: "a literatura" dos chakras são duas — arco-íris moderno
   e pétalas clássicas de 1577. Nomear qual se segue evita corrigir uma
   pela outra sem perceber. Custo: a clássica distingue menos no ícone.
2. **Aprender**: qual literatura a prática de Tantra Yoga de Marcos
   segue? Próximo experimento: ele escolhe A/B/C, aplica-se uma base e
   observa-se o que o gerador da Meta preserva.
3. **Aprendeu com quem**: Marcos — cobrança de ajustar pelas fontes;
   fontes acima, pela divergência moderno × clássico.
4. **Como foi feito**: `build_chakras_literatura.py` importa a base B
   de `build_base_icone_respiracao.py` e troca só a paleta `CHAKRAS`;
   PNG 1024 + prévia 256/128/64 + GIF coerência 11s por opção.
5. **Modo de fazer**: `python3 build_chakras_literatura.py` na pasta.
   Caso negativo: paleta anterior (menta/violeta/rosa) fora das duas
   literaturas.
6. **Modo de usar**: Marcos julga A/B/C; a escolhida vira imagem-base
   do avatar; a Meta gera as animações do ícone a partir dela.
7. **Onde quebra**: loop não sobe cru pro ícone; gerador pode apagar
   anéis/chakras; fundo do ícone segue branco; sem mantra/símbolo
   sagrado nem afirmação terapêutica — arte de respiração, Marcos
   valida na prática dele.
