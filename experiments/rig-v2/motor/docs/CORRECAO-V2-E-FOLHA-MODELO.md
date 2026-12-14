# Correcao v2 + folha modelo (2026-12-13)
Retorno Marcos: avatar perdeu identidade no corpo, raizes e detalhes; desenhar
avatar esticado (bracos/pernas), tronco/cabeca completos, posicoes alem da
frente, base de movimento sem comer o corpo.
Causas v1: fonte 12px em grade de 5.9px (borrao); cor por media bilinear
apagava fibras (7.424 glifos); cortes duros de regiao esticavam raizes/pernas
em listras diagonais; semente grande demais virava massa.
Correcoes v2: fonte casada com a grade; cor max-pool por celula + saturacao
(11.571 glifos recuperados); skinning suave (tronco/raizes rigidos, membro
influencia parcial, ponta acompanha); tronco mais largo, saia de raizes rigida
com balanco atrasado; semente pequena e luminosa; sem linhas sobre o corpo.
Folha modelo: 8 posicoes (frente, bracos abertos/cima, desenhando, passo,
pulo, tres-quartos, perfil-estudo). Tronco/cabeca sempre completos; membros
esticam da articulacao. Tres-quartos/perfil sao estudo de silhueta por
compressao, nao arte nova — perfil definitivo pede desenho proprio.
Arquivos: teste-primeiro-desenho-v2.mp4, prancha/capa v2,
build_ascii_articulado_v2.py, folha-modelo-txai.png, folha_modelo_txai.py.
