# Fontes de dados: de onde tirar cada número

## Índice
1. Conteúdo próprio
2. Mercado e concorrentes (público)
3. O que não fazer
4. Registro obrigatório

## 1. Conteúdo próprio (conta da pessoa)

**TikTok Studio (Analytics).** Contas pessoais e comerciais têm análises no TikTok Studio. Lá ficam as métricas que nenhuma fonte externa tem: tempo médio assistido, taxa de conclusão ("watched full video") e seguidores ganhos por vídeo. Esses dados existem só para o dono da conta.

- Se o Studio oferecer exportação, use-a. Se não oferecer, peça à pessoa que copie a tabela ou os números de cada post para o modelo.
- Confira no próprio app o que aparece na versão dela. Os campos variam um pouco entre contas.

**Conectores de gestão social (se estiverem conectados nesta sessão).**

- **Metricool:** tem ferramentas de métricas por rede e de melhor horário para postar. Verifique se o TikTok aparece para a conta antes de contar com ele.
- **Buffer:** tem métricas agregadas de posts por período (`get_aggregated_post_metrics`) e lista de posts. Cobre as redes conectadas à organização da pessoa.

Esses conectores ajudam a puxar dados das contas da pessoa sem copiar manualmente. Eles não dão acesso a conteúdo de terceiros.

## 2. Mercado e concorrentes (público)

**Busca na web.** Use a ferramenta de busca com o nicho + "TikTok" + ano ou mês. Ótima para achar listas de tendências, estudos, cases e as contas que a imprensa de marketing cita. Trate cada resultado como fonte secundária: confira o número na origem antes de usar.

**TikTok Creative Center.** Página oficial da TikTok com tendências públicas: hashtags, sons, criadores e vídeos em alta, com filtros por país, setor e período. Serve para encontrar o que está subindo agora.

- Acesso pode variar: algumas áreas pedem login, outras não. Confirme na página oficial antes de prometer o que a pessoa vai ver.
- Os dados são de tendência, não de performance completa. Use para descobrir sons, hashtags e formatos, não para medir retenção.

**Páginas públicas de conteúdo.** Abrir manualmente um vídeo, uma hashtag ou um som no TikTok mostra o que está público: visualizações, interações, descrição, duração e data. Se a pessoa colar o link, você pode analisar isso.

**Links que a pessoa indicar.** Se ela mandar um link de um concorrente ou referência, leia o que estiver visível e registre no modelo com `fonte = publico`.

## 3. O que não fazer

- **Scraping em massa, bots ou automação de navegação contra o TikTok.** Vai contra os termos de uso, pode levar a bloqueio e os dados ficam incompletos.
- **Contornar login, CAPTCHA ou limites de acesso.**
- **APIs de terceiros que prometem dados privados** de vídeos ou contas (retenção de concorrentes, por exemplo). Não existe fonte legítima para isso, e é fácil cair em dado inventado.
- **Research API e Commercial Content API para uso comum.** A Research API é para pesquisadores acadêmicos aprovados em projetos específicos, e a Commercial Content API cobre anúncios pagos. Pela documentação oficial, a conta comum não se qualifica para o uso que a skill faria. Verifique os termos atuais em developers.tiktok.com antes de sugerir qualquer uma delas.

## 4. Registro obrigatório

Todo dado coletado precisa de:

- `fonte` (`proprio` ou `publico`)
- `coletado_em` (data da coleta, não da publicação)
- `url` quando houver

Número sem fonte não entra no relatório. Se a pessoa pedir um número que você não tem, diga que não tem e diga onde ela pode achar.

## Links úteis

- [TikTok Creator Academy: introdução às análises](https://www.tiktok.com/creator-academy/en/article/tool-analytics-intro)
- [TikTok Ads: Trend Discovery (Creative Center)](https://ads.tiktok.com/help/article/trend-discovery?lang=en)
- [TikTok for Developers: Research API FAQ](https://developers.tiktok.com/docs/en/research-api-faq)
- [TikTok for Developers: Commercial Content API](https://developers.tiktok.com/products/commercial-content-api)
- [Sprout Social: métricas do TikTok (taxa de conclusão)](https://sproutsocial.com/insights/tiktok-metrics/)
- [Post-Bridge: análises do TikTok (heurística de tempo médio)](https://www.post-bridge.com/blog/tiktok-analytics)
