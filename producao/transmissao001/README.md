# Kit de produção — Transmissão 001 (gate v11)

Reutilizável nas próximas transmissões. Qualidade da obra primeiro; aprovação final é da Maia.

- `codigo/render.py` — motor ASCII procedural: campos de luminância por cena (rio, cestaria, pedra/cerâmica, sementes/cinzas, poaia, rotas, ferrovia, café, cidade com marcos reais, rede, corpo-território, logo PR #20), grade 72×128 caracteres em 1080×1920, paleta ciano/magenta/branco sobre azul quase preto, caracteres se formando (reveal radial+ruído), legenda-pergunta terminal digitada no meio, avatar-nó que muda de forma/cor por cena, e as 4 metamorfoses (ver `MORPHS`).
- `codigo/audio.py` — cortes da narração sem aceleração (só frases redundantes/transformação/coda; ancestralidade intacta). Alvo 170,7s.
- `codigo/mix.py` — ambiente de rio discreto, drone grave e teclas nas legendas, sob a narração.
- `codigo/final_render.py` — render final 1080×1920/20fps (SÓ após validação da voz pela Maia).
- `imagens-originais/` — artes cena1–5, ancestralidade, avatar-nó, logo ASCII v3 e provas do gate.
- `roteiro-referencias/` — roteiro da narração, pesquisa com referências bibliográficas e glossário de pronúncia.
- `voz/` — ensaios ensaio-voz-*.mp3 + `config-voz.md`.

Parâmetros de animação: troca visual a cada ~2–8s (36 cenas), reveal em ~42% da cena, metamorfoses de 0,9–1,8s com easing suave, cintilação e varredura discretas, legenda digitada a 22 caracteres/s com cursor.

## GENESE final (2026-12-12)
- Video: transmissao001-genese-final.mp4, 1080x1920, 177,97s, 41 momentos visuais, 15fps terminal.
- Voz v3 sem aceleracao; pausas aparadas para 0,24s e duas frases redundantes removidas ("Estranho, nao acha?" e "Depois vieram outras formas de transformar o territorio.") para ficar abaixo de 3min.
- Transformacoes: fibra->rede, semente->memoria/oralidade, rio->conexao, poaia->rotas+pergunta. Ancestralidade atravessa toda a obra; ferrovia/cafe breves.
- Som: agua sintetizada, pulso grave, teclas; sem imitacao de cantos sagrados.
- Codigo: codigo/build_genese.py + edit_audio_genese.py sobre render.py.

## Gênese v2 voz A (2026-12-12)
Voz A aprovada por Maia (masculina brasileira relaxada, registro falado "carioca do brejo", sem acelerar). Narração refeita por segmentos com humor sarcástico/debochado sobre a tecnologia-futuro: "O futuro chegou, gente. Só esqueceu de combinar com o rio."; autocrítica "gasto água e energia pra me dizer o futuro. Sustentável, né? Confia."; piada da Maia sobre big techs (2026, criar IA pra ajudar Itaperuna). Ancestralidade como realidade viva exercida hoje (língua retomada, águas, fibras, sementes por gente viva), não passado decorativo. Vídeo transmissao001-genese-v2-voz-a.mp4, 1080x1920, 178,7s, Drive 03-conteudos (identificador omitido na copia publica). Narração: narracao-genese-voz-a.mp3. Aguardando aprovação, nada publicado.

## Transmissão 001 cine final (revisão, 2026-12-12)
Vídeo transmissao001-cine-final-revisao.mp4, 1080x1920, 175,4s, 10fps terminal, locução locucao-transmissao001-digitap.mp3 sincronizada frase a frase (26 cenas em codigo/build_cine_final.py, timecodes no próprio código), capa transmissao001-capa.png, legenda/fontes em transmissao001-legenda-fontes.md. Aguardando aprovação humana, nada publicado.

## Realismo ASCII (2026-12-12, revisão)
- Vídeo transmissao001-realismo-ascii-revisao.mp4 1080x1920 178,3s 12fps; grade 90x160; código codigo/build_realismo_ascii.py + render_realismo.py; locução locucao-transmissao001-realismo-ascii.mp3 voz A Chai 90–98; referências em transmissao001-referencias-realismo-ascii.md. Aguardando aprovação, nada publicado.

## Ajuste final crescimento (2026-12-12 22:42)
transmissao001-final-crescimento-revisao.mp4, 1080x1920, 179,67s, 12fps. Sem número máximo de vagas; Experimento Gênese primeira geração, admissão progressiva, sem teto artificial. DigItap empreendimento brasileiro ambição global, empresa capaz de financiar/multiplicar; financiamento como trajetória, sem oferta/retorno. Locução locucao-transmissao001-final-crescimento.mp3, voz A, velocidades 92-100 (nunca acima do padrão), redundâncias enxugadas para caber <180s. Código build_final_crescimento.py. Revisão para aprovação, nada publicado.
