# Métricas: definições, fórmulas e como interpretar

## Índice
1. Colunas da planilha
2. Fórmulas
3. Meta → métrica
4. Como interpretar sem se enganar
5. Exemplo de linha preenchida

## 1. Colunas da planilha

| Coluna | O que é | Onde achar |
|---|---|---|
| `coletado_em` | Data em que o dado foi coletado (AAAA-MM-DD) | Você registra |
| `fonte` | `proprio` (conta da pessoa) ou `publico` (conteúdo de terceiros) | Você registra |
| `plataforma` | TikTok, Reels, Shorts etc. | Você registra |
| `url` | Link do post | Post |
| `conta` | Perfil que publicou (público) | Post |
| `data_publicacao` | Data de publicação (AAAA-MM-DD) | Post |
| `formato` | Talking head, tutorial, POV, antes/depois, lista, narração com b-roll etc. | Você classifica |
| `duracao_seg` | Duração do vídeo em segundos | Post ou Studio |
| `tema` | Assunto central, em 2 a 4 palavras | Você classifica |
| `gancho_3s` | O que é dito ou mostrado nos 3 primeiros segundos | Você transcreve |
| `som` | Nome do som ou áudio usado | Post |
| `hashtags` | Hashtags usadas, separadas por espaço | Post |
| `visualizacoes` | Views | Post ou Studio |
| `curtidas`, `comentarios`, `compartilhamentos`, `salvamentos` | Interações | Post ou Studio |
| `tempo_medio_seg` | Tempo médio assistido, em segundos | **Só Studio (conta própria)** |
| `taxa_conclusao_pct` | % de views que assistiram ao vídeo inteiro | **Só Studio (conta própria)** |
| `seguidores_ganhos` | Seguidores ganhos a partir do post | **Só Studio (conta própria)** |
| `observacoes` | Qualquer coisa que explique o número | Você registra |

Em CSV com vírgula, use ponto como decimal e nada de separador de milhar (`12500` e `9.4`). Em CSV com ponto e vírgula (Excel em português), `12.500` e `9,4` também funcionam.

## 2. Fórmulas

Todas são calculadas pelo script. Use estas definições ao discutir com a pessoa.

- **Taxa de engajamento (%)** = (curtidas + comentários + compartilhamentos + salvamentos) ÷ visualizações × 100. Salvamento vazio conta como zero.
- **Taxa de compartilhamento (%)** = compartilhamentos ÷ visualizações × 100. Costuma indicar conteúdo que as pessoas mandam para outras.
- **Retenção relativa (%)** = tempo médio assistido ÷ duração do vídeo × 100. Torna comparáveis um vídeo de 10 segundos e um de 60.
- **Taxa de conclusão (%)** = valor direto do Studio (`taxa_conclusao_pct`). Não recalcule.
- **Seguidores por mil visualizações** = seguidores ganhos ÷ visualizações × 1000. Mede quanto o conteúdo converte em seguidor, que é o que importa para a meta de crescimento.

Referência de mercado: criadores costumam dizer que um tempo médio acima da metade da duração é bom. É uma heurística de criadores, não um número oficial do TikTok. Use para comparar dentro da própria conta, não como regra.

## 3. Meta → métrica

| Meta | Métrica principal | Métricas de apoio |
|---|---|---|
| Crescer seguidores | Seguidores por mil visualizações | Taxa de conclusão, taxa de compartilhamento |
| Alcance e visualizações | Visualizações medianas | Taxa de compartilhamento (distribuição) |
| Engajamento e comunidade | Taxa de engajamento | Comentários por post (valor absoluto) |
| Utilidade e referência | Taxa de salvamento | Taxa de conclusão |
| Retenção e qualidade do conteúdo | Retenção relativa | Taxa de conclusão |
| Vendas ou cliques | Cliques no link ou conversões da loja (dados fora do TikTok) | Taxa de engajamento, para ver se o conteúdo atrai o público certo |

A meta de vendas depende de dados que a planilha não tem (cliques, pedidos). Se a pessoa não tiver esses dados, diga isso e use o engajamento e a retenção como proxies, deixando claro que são proxies.

## 4. Como interpretar sem se enganar

- **Mediana, não média.** Um vídeo que explodiu puxa a média para cima e esconde o padrão do resto. O script usa mediana por isso.
- **Tamanho da amostra.** Grupo com menos de 5 posts é sinal fraco. Conta com menos de 10 posts dá para descrever, não para concluir.
- **Baseline próprio.** Compare cada post com a média da própria conta nos últimos 30 a 90 dias. Um post com 3 mil views é um fracasso numa conta que costuma fazer 500 e um sucesso numa que costuma fazer 50.
- **Viés de sobrevivência.** Analisar só os virais mostra o que deu certo, não o que é comum. Quando possível, inclua posts comuns na amostra.
- **Tempo e sazonalidade.** Trends e datas especiais inflam números por poucas semanas. Marque no campo `observacoes` quando o post pegou uma trend.
- **Dado ausente não é zero.** Se `tempo_medio_seg` está vazio, a retenção não foi medida. Não trate como ruim.
- **Causa.** Um padrão de desempenho mostra associação. Para testar causa, mude uma coisa por vez (gancho, duração ou formato) e compare.

## 5. Exemplo de linha preenchida

```
coletado_em,fonte,plataforma,url,conta,data_publicacao,formato,duracao_seg,tema,gancho_3s,som,hashtags,visualizacoes,curtidas,comentarios,compartilhamentos,salvamentos,tempo_medio_seg,taxa_conclusao_pct,seguidores_ganhos,observacoes
2026-12-01,proprio,TikTok,https://www.tiktok.com/@exemplo/video/123,@exemplo,2026-11-20,talking head,18,erros de planilha,"Você ainda digita isso à mão?",som original,#excel #produtividade,4200,310,42,85,120,9.4,38,11,
```

Nesse exemplo, a retenção relativa é 9,4 ÷ 18 × 100 = 52,2%, e a taxa de engajamento é (310 + 42 + 85 + 120) ÷ 4200 × 100 = 13,3%. Os números são ilustrativos, não dados reais.
