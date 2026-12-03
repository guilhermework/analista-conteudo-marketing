# Repositórios do GitHub para marketing, tráfego pago e vídeo

Levantamento feito em 02/12/2026 com `gh search repos`. Estrelas e data de atualização vêm do GitHub naquele dia. Nada foi instalado nem executado. Antes de usar qualquer repositório, leia o código, a licença e as permissões que ele pede.

## Regras para escolher

- **Licença:** MIT e Apache-2.0 permitem uso. Sem licença, não copie código.
- **Escrita em conta de anúncio:** exija aprovação antes de qualquer alteração, com prévia de mudança e desfazer. Os repositórios de MCP de anúncios que citam "preview" ou "approval" seguem esse padrão.
- **Atualização:** repositórios parados há mais de um ano podem não funcionar com as APIs atuais.
- **Scraping:** repositórios que raspam TikTok, Instagram ou outras plataformas violam os termos de uso e podem levar a bloqueio. Não use.

## Servidores MCP para contas de anúncio

| Repositório | O que faz | Licença | Estrelas | Atualizado | Observação |
|---|---|---|---|---|---|
| irinabuht12-oss/google-ads-meta-ads-mcp | Google Ads, Meta Ads, GA4 e Search Console num servidor remoto | MIT | 8.408 | 02/12/2026 | Login OAuth, sem chave de API. Escrita com aprovação. Vem da mesma empresa do plugin Ryze. |
| kLOsk/adloop | Google Ads, Microsoft Advertising, Reddit Ads, GA4 e Tag Manager | MIT | 306 | 02/12/2026 | Toda mudança é mostrada antes de aplicar. |
| gomarble-ai/google-ads-mcp-server | Análise de dados do Google Ads | MIT | 147 | 06/11/2026 | Foco em leitura. |
| getmcpads-com/google-ads-mcp-server | Google Ads API, 38 ferramentas, incluindo Keyword Planner | Apache-2.0 | 3 | 02/12/2026 | Self-hosted, com credenciais próprias. |
| brandu-mos/konquest-meta-ads-mcp | Meta Ads, 57 ferramentas, com portões de segurança | MIT | 45 | 25/11/2026 | Parte da versão premium é paga. Confira o que é gratuito. |
| getmcpads-com/meta-ads-mcp-server | Meta Ads Marketing API, 44 ferramentas | Apache-2.0 | 4 | 01/12/2026 | Self-hosted, com token próprio. |
| hashcott/meta-ads-mcp-server | Meta Ads API | MIT | 18 | 25/11/2026 | Versão mais simples. |
| revealbot/panda | Cliente da API de anúncios do TikTok | MIT | 4 | 16/10/2026 | Biblioteca para integrar, não um servidor pronto. |

Para o TikTok, não encontrei servidor MCP maduro. O mais próximo é a biblioteca `revealbot/panda`, com pouca tração.

## Skills e pacotes de marketing para Claude Code

| Repositório | O que traz | Licença | Estrelas | Atualizado | Observação |
|---|---|---|---|---|---|
| cognyai/claude-code-marketing-skills | Auditoria de SEO, análise e otimização de anúncios | Não informada | 119 | 30/11/2026 | Parte dos dados é paga (US$ 9 por mês). Confira antes. |
| jwallaceparker/claude-code-marketing-skills | 8 skills: páginas de venda, fluxos de e-mail, ganchos de anúncio | MIT | 1 | 02/05/2026 | Pequeno, mas com licença clara. |
| ran-sketch/claude-code-marketing-skills | Skills baseadas em livro de Alex Hormozi | Não informada | 2 | 30/03/2026 | Baixa tração. |
| voropaev130-max/claude-marketing-skills | Client DNA e criativos de anúncio | Não informada | 2 | 16/03/2026 | Baixa tração. |
| caseymeraz/claude-skills-training | Site de treinamento com 50+ skills de marketing | Não informada | 1 | 08/05/2026 | Útil para conhecer exemplos. |

## Vídeo e roteiro

Os repositórios de geração de roteiro para TikTok que apareceram têm zero estrela e pouca documentação. Não recomendo nenhum sem revisão. Para roteiro e vídeo, o conteúdo desta skill (Modos D, E e G) cobre o necessário, e o plugin Social Media Skills, do catálogo, tem skills de roteiro mais completas.

## O que não apareceu

- Nenhum repositório com gerador de criativo de anúncio por IA e licença clara.
- Nenhum painel de análise social de código aberto que funcionasse bem com dados de TikTok sem scraping.

## Recomendação

1. Para Google e Meta com dados reais: **adloop** (MIT, escrita com prévia) ou o repositório da Ryze (MIT, 8 mil estrelas, mas da mesma empresa do plugin do catálogo).
2. Para entender o padrão de skills de marketing: **jwallaceparker** (MIT) como exemplo pequeno.
3. Antes de adotar qualquer um, rode em uma conta de teste, sem orçamento real, e confirme que as escritas pedem aprovação.
