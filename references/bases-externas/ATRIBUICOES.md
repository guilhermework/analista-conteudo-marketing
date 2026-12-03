# Atribuições das bases externas

Esta pasta reúne arquivos Markdown de skills e comandos publicados por outros autores sob licença MIT. Cada subpasta traz o arquivo `LICENSE` original.

| Pasta | Origem | Autor (titular do copyright) | Licença | Commit copiado |
|---|---|---|---|---|
| `jwallaceparker-marketing-skills/` | github.com/jwallaceparker/claude-code-marketing-skills, pasta `skills/` | Joe Parker | MIT | 913accc |
| `supermetrics-marketing-skills/` | github.com/supermetrics-public/claude-marketing-plugin, pasta `plugins/supermetrics-marketing/skills/` | Supermetrics Oy | MIT | 9a2cf96 |
| `windsor-marketing-skills/` | github.com/windsor-ai/claude-windsor-ai-plugin, pasta `skills/` | Windsor.ai | MIT | 94adf0a |
| `adloop-commands/` | github.com/kLOsk/adloop, pastas `.claude/commands/` e `.claude/rules/` | Daniel Klose | MIT | 5cfe37b |

## O que foi copiado

- Apenas os arquivos `.md` (instruções de skills, comandos e regras).
- Não foram copiados scripts Python, código do servidor MCP, arquivos de imagem nem arquivos de sistema.

## O que não foi copiado

- **Código-fonte do adloop** (servidor MCP em Python). A base aqui é só a parte de instruções.
- **Repositórios sem licença**, como `cognyai/claude-code-marketing-skills`. Sem licença, não há permissão para copiar.
- **Skills do plugin da Anthropic para anúncios, analytics, copywriting e SEO.** Não há licença pública confirmada para redistribuição. Elas ficam instaladas localmente, fora deste repositório.

## Dependências

Muitas dessas skills chamam conectores e ferramentas (por exemplo, MCP do Windsor ou do Supermetrics, ou a API do Google Ads). Sem o conector instalado, elas descrevem o procedimento, mas não executam a ação.

## Como atualizar

Refaça a cópia a partir do commit indicado acima, ou de um commit mais novo, e atualize esta tabela.
