# Base de ícone — respiração coerência 5,5–5,5 (escolha C de Marcos)

3 bases comparáveis dentro da escolha C, redesenhadas pro gerador do ícone:
A Equilibrada, B Objeto máximo (recomendada), C Rosto máximo. PNG 1024,
prévia 256/128/64px e GIF loop coerência 11s da B. Nada aplicado ainda:
aplicar é passo do agente principal com Marcos, um estado por vez.

## Ficha ganha-ganha
1. **Ensinar**: base de ícone se desenha com um objeto grande e legível a
   64px (aqui anéis + coluna de chakras com @ grandes), cortina só nas
   bordas; capa densa de loop perde o objeto no tamanho real.
2. **Aprender**: o gerador da Meta preserva anéis/chakras na animação?
   Próximo experimento: aplicar B, observar estados, aceitar ou reverter.
3. **Aprendeu com quem**: Marcos — foco no ícone real, respiração
   chakra/pranayama (Tantra Yoga dele), propor só na linha das decisões;
   liberdade não diminui decisões nem história.
4. **Como foi feito**: matéria ASCII real do v4 (célula a célula da arte
   aprovada) via `build_base_icone_respiracao.py`; primeira renderização
   com letras nas bordas saiu poluída, simplificada e re-renderizada;
   prévia conferida visualmente a 64px (coluna de chakras visível).
5. **Modo de fazer**: `python3 build_base_icone_respiracao.py` na pasta
   (depende do `build_avatar_v4.py` vizinho). Caso negativo: capa anterior
   densa, objeto some a 64px.
6. **Modo de usar**: Marcos julga A/B/C; a escolhida entra como imagem-base
   do avatar; a Meta gera as animações do ícone a partir dela.
7. **Onde quebra**: loop não sobe cru pro ícone; gerador pode reinterpretar
   e apagar anéis/chakras; fundo do ícone segue branco (limite do app);
   sem mantra/símbolo sagrado — arte de respiração, Marcos valida na
   prática. Nenhuma afirmação terapêutica.
