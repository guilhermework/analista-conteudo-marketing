#!/usr/bin/env python3
"""Gera um relatório em Markdown a partir da planilha de conteúdos (modelo_dados.csv).

Uso:
  python analisar_dados.py dados.csv
  python analisar_dados.py dados.csv --meta retencao --agrupar formato,faixa_duracao --top 5
  python analisar_dados.py dados.csv --saida relatorio.md

Só usa a biblioteca padrão do Python 3. Aceita CSV separado por vírgula ou por
ponto e vírgula (padrão do Excel em português). Usa medianas, porque um vídeo que
explodiu distorce a média.
"""

import argparse
import csv
import io
import statistics
import sys

MIN_AMOSTRA = 5

# chave da meta -> (nome exibido, nome da métrica calculada)
METAS = {
    "views": ("Visualizações", "_views"),
    "engajamento": ("Taxa de engajamento (%)", "_engajamento"),
    "compartilhamento": ("Taxa de compartilhamento (%)", "_compartilhamento"),
    "retencao": ("Retenção relativa (%)", "_retencao"),
    "conclusao": ("Taxa de conclusão (%)", "_conclusao"),
    "seguidores": ("Seguidores por mil visualizações", "_seguidores"),
    # Métricas que funcionam sem visualizações (o que aparece sem login no TikTok e no Instagram)
    "interacoes": ("Interações (curtidas + comentários + compartilhamentos + salvamentos)", "_interacoes"),
    "salva_curtida": ("Salvamentos por 100 curtidas", "_salva_curtida"),
}

COLUNAS_OBRIGATORIAS = ["visualizacoes"]

ROTULOS_COLUNAS = {"formato": "formato", "faixa_duracao": "faixa de duração", "tema": "tema"}


def numero(valor, pt_br=False):
    """Converte texto em número. Vazio vira None.

    pt_br=True (CSV com ponto e vírgula, padrão do Excel em português): ponto é milhar
    e vírgula é decimal. '4.200' vira 4200 e '9,4' vira 9.4.
    pt_br=False (CSV com vírgula): ponto é decimal. '9.4' vira 9.4, '1,234.5' vira 1234.5.
    """
    if valor is None:
        return None
    s = str(valor).strip().replace("%", "").replace(" ", "")
    if not s:
        return None
    if pt_br:
        s = s.replace(".", "").replace(",", ".")
    elif "." in s:
        s = s.replace(",", "")
    else:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def faixa_duracao(duracao):
    if duracao is None:
        return "sem duração"
    if duracao <= 15:
        return "até 15s"
    if duracao <= 30:
        return "16 a 30s"
    if duracao <= 60:
        return "31 a 60s"
    return "mais de 60s"


def carregar(caminho):
    texto = None
    for codificacao in ("utf-8-sig", "cp1252"):
        try:
            with open(caminho, encoding=codificacao, newline="") as arquivo:
                texto = arquivo.read()
            break
        except FileNotFoundError:
            sys.exit(f"Arquivo não encontrado: {caminho}")
        except UnicodeDecodeError:
            continue
    if texto is None:
        sys.exit(f"Não consegui ler o arquivo {caminho} (codificação desconhecida).")
    if not texto.strip():
        sys.exit(f"O arquivo {caminho} está vazio.")

    cabecalho = texto.splitlines()[0]
    separador = ";" if cabecalho.count(";") > cabecalho.count(",") else ","
    linhas = []
    for linha in csv.DictReader(io.StringIO(texto), delimiter=separador):
        limpa = {
            k.strip().lower(): (v or "").strip()
            for k, v in linha.items()
            if k is not None and isinstance(v, str)
        }
        if any(limpa.values()):
            linhas.append(limpa)
    return linhas, separador


def calcular(post, pt_br=False):
    """Acrescenta as métricas derivadas. Quando falta dado, a métrica fica None."""
    visualizacoes = numero(post.get("visualizacoes"), pt_br)
    duracao = numero(post.get("duracao_seg"), pt_br)
    tempo = numero(post.get("tempo_medio_seg"), pt_br)
    curtidas = numero(post.get("curtidas"), pt_br)
    comentarios = numero(post.get("comentarios"), pt_br)
    compartilhamentos = numero(post.get("compartilhamentos"), pt_br)
    salvamentos = numero(post.get("salvamentos"), pt_br) or 0  # vazio conta como zero
    seguidores = numero(post.get("seguidores_ganhos"), pt_br)
    conclusao = numero(post.get("taxa_conclusao_pct"), pt_br)

    tem_views = visualizacoes is not None and visualizacoes > 0
    post["_views"] = visualizacoes

    post["_interacoes"] = None
    post["_salva_curtida"] = None
    if None not in (curtidas, comentarios, compartilhamentos):
        post["_interacoes"] = curtidas + comentarios + compartilhamentos + salvamentos
        if curtidas:
            post["_salva_curtida"] = salvamentos / curtidas * 100

    post["_engajamento"] = None
    post["_compartilhamento"] = None
    if tem_views and post["_interacoes"] is not None:
        post["_engajamento"] = post["_interacoes"] / visualizacoes * 100
        post["_compartilhamento"] = compartilhamentos / visualizacoes * 100

    post["_retencao"] = None
    if tempo is not None and duracao:
        post["_retencao"] = tempo / duracao * 100

    post["_conclusao"] = conclusao

    post["_seguidores"] = None
    if tem_views and seguidores is not None:
        post["_seguidores"] = seguidores / visualizacoes * 1000

    post["_faixa"] = faixa_duracao(duracao)
    return post


def mediana(posts, chave):
    valores = [p[chave] for p in posts if p.get(chave) is not None]
    return statistics.median(valores) if valores else None


def fmt(valor, casas=1):
    """Formata no padrão brasileiro: 1234.5 -> '1.234,5'. Vazio vira '—'."""
    if valor is None:
        return "—"
    texto = f"{valor:,.{casas}f}"  # formato 1,234.5
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def agrupar(posts, coluna):
    grupos = {}
    for post in posts:
        rotulo = post["_faixa"] if coluna == "faixa_duracao" else post.get(coluna, "")
        grupos.setdefault(rotulo or "(sem dado)", []).append(post)
    return grupos


def tabela_por(posts, coluna, chave_meta):
    linhas = []
    for rotulo, membros in agrupar(posts, coluna).items():
        linhas.append({
            "rotulo": rotulo,
            "n": len(membros),
            "views": mediana(membros, "_views"),
            "eng": mediana(membros, "_engajamento"),
            "comp": mediana(membros, "_compartilhamento"),
            "ret": mediana(membros, "_retencao"),
            "conc": mediana(membros, "_conclusao"),
            "seg": mediana(membros, "_seguidores"),
            "meta": mediana(membros, chave_meta),
        })
    linhas.sort(key=lambda l: (l["meta"] is None, -(l["meta"] or 0)))
    return linhas


def ranking(posts, chave_meta, top):
    """Devolve (posição, post) do topo e, se houver posts suficientes, os 3 piores."""
    com_dado = sorted(
        (p for p in posts if p.get(chave_meta) is not None),
        key=lambda p: p[chave_meta],
        reverse=True,
    )
    melhores = list(enumerate(com_dado[:top], start=1))
    piores = []
    if len(com_dado) >= top + 3:
        piores = [(len(com_dado) - i, p) for i, p in enumerate(reversed(com_dado[-3:]))]
    return melhores, piores


def linha_post(posicao, post, chave_meta):
    ref = post.get("url") or post.get("tema") or "(sem link)"
    gancho = post.get("gancho_3s", "").replace("|", "/")
    return (
        f"| {posicao} | {ref} | {fmt(post['_views'], 0)} "
        f"| {fmt(post[chave_meta], 0 if chave_meta == '_interacoes' else 1)} "
        f"| {post.get('formato') or '—'} | {post['_faixa']} | {gancho or '—'} |"
    )


def dados_faltando(posts):
    campos = [
        ("visualizações", "_views"),
        ("taxa de engajamento", "_engajamento"),
        ("interações (curtidas, comentários, compartilhamentos)", "_interacoes"),
        ("retenção relativa (tempo médio assistido)", "_retencao"),
        ("taxa de conclusão", "_conclusao"),
        ("seguidores ganhos", "_seguidores"),
    ]
    linhas = []
    for nome, chave in campos:
        vazios = sum(1 for p in posts if p.get(chave) is None)
        if vazios:
            linhas.append(f"- {nome}: faltando em {vazios} de {len(posts)} posts")
    return linhas or ["- Nenhum dado faltando."]


def montar_relatorio(posts, meta, agrupar_cols, colunas, top):
    nome, chave = METAS[meta]
    saida = [f"# Relatório de conteúdo: ordenado por {nome.lower()}", ""]
    saida.append(f"Posts analisados: **{len(posts)}**. Os valores são **medianas**, não médias.")
    if len(posts) < MIN_AMOSTRA:
        saida.append(
            f"> Amostra pequena (menos de {MIN_AMOSTRA} posts). Trate como sinal fraco, não como padrão."
        )
    saida += ["", "## Dados faltando", *dados_faltando(posts), ""]

    if all(p.get(chave) is None for p in posts):
        saida += [
            f"Nenhum post tem dados para **{nome}**. Escolha outra meta com `--meta` "
            "ou complete a planilha.",
            "",
        ]
        return "\n".join(saida)

    for coluna in agrupar_cols:
        if coluna != "faixa_duracao" and coluna not in colunas:
            saida += [f"## Por {coluna}", f"A coluna `{coluna}` não existe na planilha.", ""]
            continue
        saida.append(f"## Por {ROTULOS_COLUNAS.get(coluna, coluna)}")
        saida.append(
            f"| Grupo | Posts | Mediana: {nome} | Mediana de visualizações | Engajamento % "
            "| Compartilh. % | Retenção % | Conclusão % | Seguidores por mil views |"
        )
        saida.append("|---|---|---|---|---|---|---|---|---|")
        for linha in tabela_por(posts, coluna, chave):
            aviso = " (amostra pequena)" if linha["n"] < MIN_AMOSTRA else ""
            casas_meta = 0 if chave == "_interacoes" else 1
            saida.append(
                f"| {linha['rotulo']}{aviso} | {linha['n']} | {fmt(linha['meta'], casas_meta)} "
                f"| {fmt(linha['views'], 0)} | {fmt(linha['eng'])} | {fmt(linha['comp'])} "
                f"| {fmt(linha['ret'])} | {fmt(linha['conc'])} | {fmt(linha['seg'])} |"
            )
        saida.append("")

    melhores, piores = ranking(posts, chave, top)
    cabecalho = f"| # | Post | Visualizações | {nome} | Formato | Duração | Gancho (3s) |"
    separador = "|---|---|---|---|---|---|---|"
    saida += [f"## Top {len(melhores)} por {nome.lower()}", cabecalho, separador]
    saida += [linha_post(pos, post, chave) for pos, post in melhores]
    saida.append("")
    if piores:
        saida += ["## Piores 3 (para comparar com o topo)", cabecalho, separador]
        saida += [linha_post(pos, post, chave) for pos, post in piores]
        saida.append("")

    saida += [
        "## Como ler",
        "- Medianas evitam que um post que explodiu distorça o resultado.",
        "- Antes de concluir que um formato é melhor, compare com a média da própria conta "
        "e confirme com mais posts.",
        "",
    ]
    return "\n".join(saida)


def main():
    parser = argparse.ArgumentParser(
        description="Gera relatório de desempenho a partir da planilha de conteúdos."
    )
    parser.add_argument("arquivo", help="CSV no formato de modelo_dados.csv")
    parser.add_argument(
        "--meta", choices=sorted(METAS), default="engajamento",
        help="métrica que ordena os grupos e o ranking (padrão: engajamento)",
    )
    parser.add_argument(
        "--agrupar", default="formato,faixa_duracao,tema",
        help="colunas para agrupar, separadas por vírgula",
    )
    parser.add_argument("--top", type=int, default=5, help="quantos posts no topo (padrão: 5)")
    parser.add_argument("--saida", help="salva o relatório neste arquivo .md em vez de imprimir")
    args = parser.parse_args()

    linhas, separador = carregar(args.arquivo)
    if not linhas:
        sys.exit("Nenhuma linha de dados encontrada.")
    colunas = set(linhas[0].keys())
    faltantes = [c for c in COLUNAS_OBRIGATORIAS if c not in colunas]
    if faltantes:
        sys.exit(
            f"Colunas obrigatórias ausentes: {', '.join(faltantes)}. "
            f"Colunas lidas: {', '.join(sorted(colunas))}. "
            "Confira o cabeçalho e o separador (vírgula ou ponto e vírgula)."
        )

    pt_br = separador == ";"
    posts = [calcular(linha, pt_br) for linha in linhas]
    agrupar_cols = [c.strip() for c in args.agrupar.split(",") if c.strip()]
    relatorio = montar_relatorio(posts, args.meta, agrupar_cols, colunas, args.top)

    if args.saida:
        with open(args.saida, "w", encoding="utf-8") as arquivo:
            arquivo.write(relatorio)
        print(f"Relatório salvo em {args.saida}")
    else:
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
        print(relatorio)


if __name__ == "__main__":
    main()
