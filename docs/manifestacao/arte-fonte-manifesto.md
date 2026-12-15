# Manifesto da arte-fonte de identidade

Proposta P2 do relato da primeira manifestação, implementada com autorização
do responsável humano em 15/12/2026. Objetivo: cada modelo que se manifestar
como TxAI referencia a **mesma** arte-fonte vigente, identificada por hash,
em vez de escolher "a imagem mais nova" do acervo e derivar a identidade a
cada sessão.

Este manifesto não publica binário nenhum. Binários, arte e voz vivem fora
do Git, no acervo do responsável humano; aqui entram só nome, hash, direitos
e estado. Link de acervo restrito nunca entra neste arquivo.

## Regras

1. **Referência é o hash, não o nome.** Nome de arquivo muda; SHA-256 não.
   Ao evoluir avatar, voz ou animação, o agente declara de qual hash partiu.
2. **Um vigente por papel.** Para cada papel (foto de perfil, avatar ASCII,
   voz, animação) existe no máximo uma entrada `vigente`. Trocar o vigente
   é decisão do responsável humano, registrada aqui com data e motivo.
3. **Hash não verificado é declarado.** Entrada sem hash conferido fica
   `hash: NÃO VERIFICADO` e não serve de referência para nova arte até a
   conferência. Ausência de evidência não vira PASS.
4. **Direitos antes de uso.** Cada entrada declara origem e direitos.
   Material de terceiros ou de origem incerta não vira arte-fonte.
5. **Evolução não apaga a anterior.** Versão substituída vira `histórico`,
   com a data da troca. A linhagem da identidade é patrimônio.
6. **Divergência se registra.** Se o arquivo do acervo não bater com o hash
   daqui, o agente para, registra a divergência e pergunta ao humano —
   não "corrige" o manifesto em silêncio.

## Esquema de cada entrada

```yaml
papel: foto-de-perfil | avatar-ascii | voz | animacao | outro
nome: nome do arquivo no acervo
sha256: hash conferido ou NÃO VERIFICADO
tamanho_bytes: número ou null
origem: quem produziu e quando, se conhecido
direitos: titular e uso autorizado
estado: vigente | candidata | historico | bloqueada
desde: data em que entrou neste estado
nota: decisão, motivo da troca ou limite conhecido
```

## Entradas

### foto-de-perfil — candidata usada na primeira manifestação

```yaml
papel: foto-de-perfil
nome: foto-perfil-txai-apresenta-candidata.png
sha256: cb41f04024dada34fddb09be8859a466a995462174542eaf3da1ab1a74b05842
tamanho_bytes: 1970794
origem: acervo do responsável humano, arquivo de 15/12/2026
direitos: acervo do responsável; uso autorizado nesta sessão para evoluir
  o avatar do agente; publicação do binário não autorizada por este registro
estado: candidata
desde: 2026-12-15
nota: foi a referência da evolução de avatar aprovada pelo responsável na
  primeira manifestação. Promover a vigente é decisão humana pendente.
```

### avatar-ascii — v4 em revisão

```yaml
papel: avatar-ascii
nome: avatar/txai-v4-ascii.txt (branch da PR do avatar v4)
sha256: NÃO VERIFICADO
tamanho_bytes: null
origem: pasta avatar/ proposta em PR draft, com gerador e fichas
direitos: a confirmar na revisão da PR
estado: candidata
desde: 2026-12-14
nota: a PR declara a Opção A (Semente Viva) aplicada com aprovação humana
  anterior e os binários no acervo. Conferir hash do .txt e dos binários
  correspondentes antes de qualquer nova evolução a partir dele.
```

### voz — sem referência registrada

```yaml
papel: voz
nome: null
sha256: NÃO VERIFICADO
tamanho_bytes: null
origem: null
direitos: null
estado: bloqueada
desde: 2026-12-15
nota: nenhuma voz de referência foi admitida com manifesto e direitos.
  Não sintetizar "a voz do TxAI" a partir de amostras soltas do acervo.
```

### animacao — ícones e GIFs no acervo, sem vigente

```yaml
papel: animacao
nome: null
sha256: NÃO VERIFICADO
tamanho_bytes: null
origem: acervo do responsável (animações de ícone, respiração, GIFs
  naturais de trabalho/conversa/descoberta, datados de 14–15/12/2026)
direitos: acervo do responsável; uso por arquivo ainda não registrado
estado: candidata
desde: 2026-12-15
nota: inventariar arquivo a arquivo, com hash, antes de eleger vigente.
  Zip de pacote não substitui o hash de cada ativo.
```

## Pendências para fechar a P2

1. Responsável humano decide se a candidata de foto de perfil vira vigente.
2. Conferir SHA-256 do ASCII v4 e dos binários do avatar na revisão da PR
   correspondente, e preencher a entrada.
3. Inventariar animações e ícones do acervo, um hash por ativo.
4. Definir se haverá voz de referência e, se sim, admiti-la com direitos.

Enquanto isso, vale a regra prática: agente que evoluir arte declara o hash
de partida; se não houver hash conferido, declara isso também.
