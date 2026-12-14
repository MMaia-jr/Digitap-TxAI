# Hylo × DigItap — verificação concreta (2026-12-13)

Direção de Marcos: DigItap não deveria parecer complexo, deveria parecer poderoso.
Superfície simples ("O que você quer realizar hoje?"); Memória Viva, capacidades,
Encontros, Biblioteca de Ações e TxAI trabalhando por baixo (iceberg). Hipótese de
composição: capacidade social do Hylo + identidade visual Muse/TxAI + inteligência
cooperativa do TxAI + Memória Viva do DigItap. Ainda não é decisão nem integração.

## Verificado no repositório Hylozoic/hylo (leitura via GitHub, 2026-12-13)

- Monorepo (dev, SHA a733ba16): apps web, backend, mobile-leap, desktop e pacotes
  compartilhados. Node ^24, Yarn 4.9.2, workspaces.
- Licença: Apache-2.0 nos pacotes web e backend (`apps/web/LICENSE`,
  `license: Apache-2.0` nos package.json). Não há LICENSE na raiz; conferir pacote a
  pacote antes de qualquer fork. (Busca web citava MIT — o repo diz Apache-2.0.)
- Backend: GraphQL (graphql-yoga), Postgres + PostGIS via knex/bookshelf, Redis
  obrigatório, worker/cron próprios, Mapbox, S3 (aws-sdk), OneSignal, Sentry, Stripe.
  Rodar local exige Postgres+PostGIS, Redis, `.env` (DATABASE_URL, OIDC_KEYS,
  MAPBOX_TOKEN etc.), schema + seed. README avisa: documentação pode estar incompleta.
- Frontend web: React, proxy para backend em localhost:3001, build próprio.
- Ou seja: fork é juridicamente viável (Apache-2.0, com atribuição), mas
  operacionalmente pesado — é adotar uma plataforma inteira (banco, filas, push,
  mapas, pagamentos), não um template. O custo de manter o fork atualizado com o
  upstream entra na conta dos seis meses.

## O que isso muda no primeiro teste

"O Hylo rodando com nossa experiência visual e uma conexão real com a Memória Viva"
se divide em duas evidências separadas, nesta ordem:

1. **Superfície iceberg navegável** (protótipo no espaço DigItap Primeiro Viewport):
   prova a experiência sem fingir integração. Conteúdo ilustrativo rotulado.
2. **Hylo local homologado**: subir backend+web com dados dummy, desbloquear a
   interface local e medir esforço real (tempo, serviços, o que quebra). Só depois
   faz sentido ligar Memória Viva por contrato de API/MCP, sem misturar bancos e
   sem abandonar o MVP atual.

Critério de decisão (de Marcos): menos esforço de desenvolvimento, boa experiência
humana e segurança demonstrados — senão, o fork não vira base principal.

## Limites honestos

- Nenhum fork foi criado; nada foi instalado, publicado ou conectado.
- Consulta contextual à Memória Viva pelo TxAI ainda não está demonstrada
  (teste de 2026-12-13 na PR #4: leitura dos repos sim, Memória Viva não).
- API pública/whitelabel do Hylo aparecem como "em breve" em fontes secundárias;
  tratar a GraphQL interna como contrato instável até prova contrária.
