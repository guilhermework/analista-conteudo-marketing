# analista-conteudo-marketing

Skill para o Claude Code que transforma pesquisa, dados e decisões de conteúdo em marketing digital: análise de vídeos de TikTok, Reels e Shorts, ideias pela internet, roteiros, tráfego pago e vídeo com IA.

Responde em português e deixa claro de onde vem cada número.

## O que a skill faz

| Modo | Quando usar | Exemplo de pedido |
|---|---|---|
| A. Pesquisa de conteúdo | Encontrar o que performa num nicho | "o que está dando certo no meu nicho" |
| B. Performance própria | Analisar os posts de uma conta | "por que meu vídeo não viralizou" |
| C. Plano e metas | Calendário e cruzamento com metas | "monte meu calendário" |
| D. Marca com vídeo viral | Apresentar uma marca ou produto | "como apresento minha marca num vídeo viral" |
| E. Ideias pela internet | Ideias de vídeo e campanha com base em resultados públicos | "me dá ideias de vídeo para minha marca" |
| F. Tráfego pago | Criar, revisar e escalar anúncios | "meu anúncio não converte" |
| G. Vídeo e roteiro | Roteiros curtos, inclusive com IA | "faz um roteiro de vídeo" |

## Estrutura

```
SKILL.md                      instruções principais e modos
scripts/analisar_dados.py     relatório em Markdown a partir de uma planilha
templates/modelo_dados.csv    cabeçalho da planilha de conteúdos
references/                   métricas, fontes de dados, padrões de atenção,
                              marca com vídeo viral, pesquisa na web,
                              operação de tráfego pago, produção de vídeo com IA,
                              catálogo de skills e repositórios
exemplos/exemplo_sintetico.csv  12 linhas fictícias para testar o script
```

## Instalação

Copie a pasta para a pasta de skills do Claude Code:

- **Windows:** `%USERPROFILE%\.claude\skills\analista-conteudo-marketing\`
- **macOS e Linux:** `~/.claude/skills/analista-conteudo-marketing/`

Abra uma nova sessão do Claude Code. A skill é carregada pela descrição no `SKILL.md`.

## Uso do script

O script só usa a biblioteca padrão do Python 3.

```bash
python scripts/analisar_dados.py exemplos/exemplo_sintetico.csv --meta engajamento --saida relatorio.md
```

Opções principais:

- `--meta`: `engajamento`, `views`, `compartilhamento`, `retencao`, `conclusao`, `seguidores`, `interacoes` ou `salva_curtida`. Define a ordenação e o ranking. `interacoes` e `salva_curtida` funcionam sem visualizações.
- `--agrupar`: colunas separadas por vírgula. Padrão: `formato,faixa_duracao,tema`.
- `--top`: quantos posts entram no ranking.

O script aceita CSV separado por vírgula ou por ponto e vírgula. Usa medianas e marca grupos com menos de 5 posts como amostra pequena.

## Dados e privacidade

- O script roda localmente e não faz chamadas de rede.
- A skill não publica nem compartilha conteúdo sem pedido explícito.
- Buscas na web usam termos genéricos. Não coloque dados pessoais, de clientes ou não publicados.
- Conectores de gestão social são usados só para leitura, salvo pedido e aprovação explícitos.
- O `exemplo_sintetico.csv` tem dados fictícios.

## Limites

- Retenção (tempo médio assistido e taxa de conclusão) só aparece no TikTok Studio, para o dono da conta.
- Sem login, o TikTok não mostra visualizações nem listas de hashtags, e o Instagram exige login. A skill para ao encontrar login ou desafio de verificação, e não tenta contorná-los.
- As APIs oficiais de pesquisa do TikTok não servem para uso comum. A skill não faz scraping.
- Os ganchos e formatos vêm de fontes públicas e de estudos com metodologias diferentes. Trate as recomendações como hipóteses a testar.

## Bases de terceiros

A pasta `references/bases-externas/` reúne instruções (arquivos Markdown) de skills e comandos publicados sob licença MIT:

- `adloop-commands/`: comandos e regras para anúncios no Google Ads, de Daniel Klose.
- `jwallaceparker-marketing-skills/`: skills de páginas de venda, e-mail, ganchos, roteiro e voz de marca, de Joe Parker.
- `supermetrics-marketing-skills/`: skills de análise de contas de anúncio e relatórios, da Supermetrics Oy.
- `windsor-marketing-skills/`: skills de relatórios e dados de conectores, da Windsor.ai.

Cada pasta traz a licença original. Os autores e os commits copiados estão em [ATRIBUICOES.md](references/bases-externas/ATRIBUICOES.md).

Essas bases descrevem procedimentos. Quando dependem de um conector, a execução só acontece se a pessoa tiver o conector instalado e autorizado.

Não foram copiados código de servidor, scripts nem repositórios sem licença. O arquivo `references/repositorios-github.md` lista outros repositórios para consulta.

## Licença

Nenhuma licença foi definida ainda. Sem uma licença, o código e os textos seguem com todos os direitos reservados do autor. Se você quiser permitir o uso ou a modificação por outras pessoas, escolha uma licença antes de divulgar o repositório.

## Histórico

Veja [CHANGELOG.md](CHANGELOG.md).
