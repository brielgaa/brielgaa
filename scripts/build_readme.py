"""Gera README.md (PT-BR) e README.en.md (EN) a partir do mesmo conteúdo.

Uso:  python scripts/build_readme.py
Mantém as duas versões equivalentes; edite os textos aqui, não nos .md.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GH = "https://github.com/brielgaa"
GEOFUSION = f"{GH}/geofusion"
PERF_DOC = f"{GEOFUSION}/blob/main/docs/operational-performance.md"

CASE = {
    "pt": "https://brielga.dev/projetos/{}",
    "en": "https://brielga.dev/en/projects/{}",
}
SLUG_EN = {"relatorio-fotografico": "photo-inspection-report"}

T = {
    "pt": dict(
        file="README.md",
        switch=f'<p align="right"><sub><b>PT-BR</b> · <a href="{GH}/brielgaa/blob/main/README.en.md">EN</a></sub></p>',
        header_alt="Gabriel Bitencourt — Analista de Dados · Engenharia de Dados. SQL, Python, Databricks, Power BI e ETL.",
        bio=[
            "Comecei em 2019 com planilhas e relatórios em operações de saneamento. Hoje trabalho com dados de ponta a ponta: "
            "extraio e valido as fontes, construo pipelines em Python e SQL, mantenho o histórico e entrego indicadores em Power BI.",
            "Os projetos abaixo partem de fontes que não combinam entre si (planilhas exportadas à mão, endereços incompletos, "
            "registros de obra) e terminam em dados confiáveis, com o motivo de cada decisão registrado.",
        ],
        links=f'**[Portfólio e estudos de caso: brielga.dev](https://brielga.dev)** · [LinkedIn](https://www.linkedin.com/in/gabrieldasilvabitencourt) · '
              f'[gsbiten@gmail.com](mailto:gsbiten@gmail.com) · São Paulo, Brasil',
        h_projects="Projetos",
        projects_note="Projetos de uso interno levam ao estudo de caso no portfólio, sem código nem dados da operação.",
        academic_title="Acadêmicos · Ciência da Computação",
        academic_head="| Projeto | O que é |",
        academic=[
            ("Nevou Cortes", f"{GH}/barbearia-nevou-cortes", "PHP · MySQL", "Agendamento web com perfis de cliente, barbeiro e administrador"),
            ("SistemaGame", f"{GH}/Projeto-Java-Uninove---SistemaGame", "Java · Swing", "Gestão de jogos, clientes e vendas com orientação a objetos"),
            ("O Estudante Universitário", f"{GH}/GODOT-GAME", "Godot · GDScript", "Jogo de plataforma 2D feito em equipe"),
        ],
        h_results="Resultados verificáveis",
        results_head="| Resultado | Contexto e fonte |",
        results=[
            ("**376** testes automatizados", "GeoFusion · suíte pública com pytest e CI no GitHub Actions", f"[repositório]({GEOFUSION})"),
            ("**21,8&nbsp;s&nbsp;→&nbsp;1,3&nbsp;s**", "GeoFusion · processo completo de uma consulta textual de rua e número, após índice SQLite com 217.212 trechos; "
             "respostas conferidas em 1.000 de 1.000 consultas", f"[benchmark]({PERF_DOC})"),
            ("**82** testes automatizados", "Prumexa", "[estudo de caso](https://brielga.dev/projetos/prumexa)"),
            ("**≈&nbsp;7,5&nbsp;m** de RMSE", "GeoJardins · erro aproximado na validação independente da localização de endereços",
             "[estudo de caso](https://brielga.dev/projetos/geojardins)"),
        ],
        results_note="O benchmark vale para o teste descrito, não para todas as consultas. Números operacionais não são publicados.",
        h_principles="Como trabalho",
        principles=[
            ("scan-search", "Rastreabilidade", "cada execução do GeoInfra DataHub registra o que entrou, de onde veio e qual foi o resultado; cada decisão do GeoFusion guarda método, confiança e alertas."),
            ("refresh-cw", "Reprocessamento seguro", "o hash da captura impede histórico duplicado, e o pacote analítico só é trocado quando a nova versão está completa."),
            ("shield-check", "Validação antes da carga", "arquivos e metadados são conferidos na entrada; geometria é confirmada por evidência independente, não só por nome parecido."),
            ("flask-conical", "Testes e reprodutibilidade", "suítes automatizadas e CI; uma base sintética roda o pipeline inteiro sem expor dados reais, com as limitações documentadas."),
            ("gauge", "Medir antes de otimizar", "benchmark com antes e depois e conferência de que as respostas continuam iguais."),
            ("feather", "O mínimo que resolve", "SQLite e Excel quando bastam. Quando há dúvida, ela fica visível em vez de ser aprovada em silêncio."),
        ],
        h_stack="Stack",
        stack_note="Em negrito, as tecnologias principais.",
        stack_head="| Área | Tecnologias |",
        stack=[
            ("code-xml", "Linguagens e consultas", "**Python** · **SQL (T-SQL)** · Java · PHP"),
            ("waypoints", "Engenharia de dados e ETL", "**Databricks** · **Pandas** · PySpark"),
            ("database", "Bancos de dados", "**SQL Server** · SQLite · Oracle · MySQL"),
            ("chart-column", "Analytics e BI", "**Power BI** · Excel · Streamlit · Plotly"),
            ("map", "Dados geoespaciais", "GeoPandas · Shapely · PyProj · NetworkX · RapidFuzz"),
            ("scan-eye", "Automação e imagens", "Selenium · OpenCV · TensorFlow · ReportLab · PowerShell"),
            ("hammer", "Desenvolvimento e ferramentas", "**Git** · GitHub Actions · pytest · Docker · Google Cloud Run · PySide6 · PyInstaller"),
        ],
        h_education="Formação",
        education="**Bacharelado em Ciência da Computação** · UNINOVE · 2025–2028 *(em andamento)*",
    ),
    "en": dict(
        file="README.en.md",
        switch=f'<p align="right"><sub><a href="{GH}">PT-BR</a> · <b>EN</b></sub></p>',
        header_alt="Gabriel Bitencourt — Data Analyst · Data Engineering. SQL, Python, Databricks, Power BI and ETL.",
        bio=[
            "I started in 2019 with spreadsheets and reports in water and sanitation operations. Today I work with data end to end: "
            "I extract and validate sources, build pipelines in Python and SQL, keep the history and deliver metrics in Power BI.",
            "The projects below start from sources that don't line up (hand-exported spreadsheets, incomplete addresses, "
            "roadwork records) and end in reliable data, with the reason behind every decision on record.",
        ],
        links=f'**[Portfolio and case studies: brielga.dev](https://brielga.dev/en)** · [LinkedIn](https://www.linkedin.com/in/gabrieldasilvabitencourt) · '
              f'[gsbiten@gmail.com](mailto:gsbiten@gmail.com) · São Paulo, Brazil',
        h_projects="Projects",
        projects_note="Internal projects link to the case study in my portfolio, with no code or operational data.",
        academic_title="Academic · Computer Science",
        academic_head="| Project | What it is |",
        academic=[
            ("Nevou Cortes", f"{GH}/barbearia-nevou-cortes", "PHP · MySQL", "Web booking system with customer, barber and admin roles"),
            ("SistemaGame", f"{GH}/Projeto-Java-Uninove---SistemaGame", "Java · Swing", "Game, customer and sales management with object-oriented design"),
            ("O Estudante Universitário", f"{GH}/GODOT-GAME", "Godot · GDScript", "2D platformer built as a team"),
        ],
        h_results="Verifiable results",
        results_head="| Result | Context and source |",
        results=[
            ("**376** automated tests", "GeoFusion · public suite with pytest and CI on GitHub Actions", f"[repository]({GEOFUSION})"),
            ("**21.8&nbsp;s&nbsp;→&nbsp;1.3&nbsp;s**", "GeoFusion · full process for a street-and-number text lookup, after a SQLite index with 217,212 segments; "
             "answers matched in 1,000 of 1,000 lookups", f"[benchmark]({PERF_DOC})"),
            ("**82** automated tests", "Prumexa", "[case study](https://brielga.dev/en/projects/prumexa)"),
            ("**≈&nbsp;7.5&nbsp;m** RMSE", "GeoJardins · approximate error in the independent validation of address locations",
             "[case study](https://brielga.dev/en/projects/geojardins)"),
        ],
        results_note="The benchmark applies to the test described, not to every lookup. Operational figures are not published.",
        h_principles="How I work",
        principles=[
            ("scan-search", "Traceability", "every GeoInfra DataHub run records what came in, where it came from and what happened; every GeoFusion decision keeps its method, confidence and warnings."),
            ("refresh-cw", "Safe reprocessing", "a capture hash prevents duplicated history, and the analytics package is only swapped once the new version is complete."),
            ("shield-check", "Validation before loading", "files and metadata are checked on arrival; geometry is confirmed by independent evidence, not just a similar name."),
            ("flask-conical", "Tests and reproducibility", "automated suites and CI; a synthetic dataset runs the whole pipeline without exposing real data, with limitations documented."),
            ("gauge", "Measure before optimizing", "benchmarks with before and after, plus a check that answers stay the same."),
            ("feather", "The smallest thing that works", "SQLite and Excel when they are enough. Uncertainty stays visible instead of being silently approved."),
        ],
        h_stack="Stack",
        stack_note="In bold, my core tools.",
        stack_head="| Area | Technologies |",
        stack=[
            ("code-xml", "Languages and querying", "**Python** · **SQL (T-SQL)** · Java · PHP"),
            ("waypoints", "Data engineering and ETL", "**Databricks** · **Pandas** · PySpark"),
            ("database", "Databases", "**SQL Server** · SQLite · Oracle · MySQL"),
            ("chart-column", "Analytics and BI", "**Power BI** · Excel · Streamlit · Plotly"),
            ("map", "Geospatial data", "GeoPandas · Shapely · PyProj · NetworkX · RapidFuzz"),
            ("scan-eye", "Automation and imaging", "Selenium · OpenCV · TensorFlow · ReportLab · PowerShell"),
            ("hammer", "Development and tooling", "**Git** · GitHub Actions · pytest · Docker · Google Cloud Run · PySide6 · PyInstaller"),
        ],
        h_education="Education",
        education="**B.Sc. in Computer Science** · UNINOVE · 2025–2028 *(in progress)*",
    ),
}

CARDS = [  # (slug, alt pt, alt en)
    ("geofusion", "GeoFusion — conciliação geoespacial de registros de obra com a malha viária, com auditoria e testes",
     "GeoFusion — geospatial reconciliation of roadwork records against the road network, with audit and tests"),
    ("geoinfra-datahub", "GeoInfra DataHub — pipeline de captura, validação, histórico e publicação para Power BI",
     "GeoInfra DataHub — capture, validation, history and Power BI publishing pipeline"),
    ("relatorio-fotografico", "Relatório fotográfico — classificação de fotos de vistoria e geração de PDF",
     "Photo inspection report — inspection photo classification and PDF generation"),
    ("prumexa", "Prumexa — aplicativo desktop que reúne rotinas de automação da operação",
     "Prumexa — desktop app that brings operational automation routines together"),
    ("geojardins", "GeoJardins — mapa que informa a área responsável por cada endereço",
     "GeoJardins — map that returns the responsible area for each address"),
]


def icon(name: str, size: int = 20) -> str:
    return f'<img src="./assets/icons/{name}.svg" width="{size}" height="{size}" align="top" alt="">'


def picture(base: str, alt: str, width: str, href: str) -> str:
    return (f'<a href="{href}"><picture>'
            f'<source media="(prefers-color-scheme: dark)" srcset="./assets/{base}-dark.svg">'
            f'<img src="./assets/{base}-light.svg" width="{width}" alt="{alt}">'
            f'</picture></a>')


def responsive(name: str, lang: str, alt: str, href: str) -> str:
    """Imagem larga no desktop; versão compacta em telas com até 767 px."""
    b = f"./assets/{name}"
    return (f'<a href="{href}"><picture>'
            f'<source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="{b}-compact-{lang}-dark.svg">'
            f'<source media="(max-width: 767px)" srcset="{b}-compact-{lang}-light.svg">'
            f'<source media="(prefers-color-scheme: dark)" srcset="{b}-{lang}-dark.svg">'
            f'<img src="{b}-{lang}-light.svg" width="100%" alt="{alt}">'
            f'</picture></a>')


def build(lang: str) -> str:
    t = T[lang]
    out = [t["switch"], "", responsive("header", lang, t["header_alt"], "https://brielga.dev" + ("/en" if lang == "en" else "")), ""]
    out += [*[p + "\n" for p in t["bio"]], t["links"], ""]

    out += [f"### {icon('folder-kanban')} {t['h_projects']}", ""]
    hrefs = {}
    for slug, *_ in CARDS:
        hrefs[slug] = GEOFUSION if slug == "geofusion" else CASE[lang].format(SLUG_EN.get(slug, slug) if lang == "en" else slug)
    alt = {s: (a_pt if lang == "pt" else a_en) for s, a_pt, a_en in CARDS}
    out.append(responsive("card-geofusion", lang, alt["geofusion"], hrefs["geofusion"]))
    out.append("")
    rest = [s for s, *_ in CARDS if s != "geofusion"]
    # largura fixa: dois por linha no desktop; no celular o max-width:100% do GitHub empilha um por linha
    cards = "\n".join(picture(f"card-{s}-{lang}", alt[s], "384", hrefs[s]) for s in rest)
    out += ['<p align="center">', cards, "</p>", ""]
    out += [f"<sub>{t['projects_note']}</sub>", ""]

    # duas colunas: no celular sobra largura para o contexto, sem rolagem horizontal
    out += [f"### {icon('chart-no-axes-combined')} {t['h_results']}", "", t["results_head"], "|---|---|"]
    out += [f"| {a} | {b} · {c} |" for a, b, c in t["results"]]
    out += ["", f"<sub>{t['results_note']}</sub>", ""]

    out += [f"### {icon('workflow')} {t['h_principles']}", ""]
    for i, h, d in t["principles"]:
        out += [f"{icon(i, 16)} **{h}:** {d}", ""]

    out += [f"### {icon('wrench')} {t['h_stack']}", "", t["stack_head"], "|---|---|"]
    out += [f"| {a} | {b} |" for _, a, b in t["stack"]]
    out += ["", f"<sub>{t['stack_note']}</sub>", ""]

    out += [f"### {icon('book-open')} {t['academic_title']}", "", t["academic_head"], "|---|---|"]
    out += [f"| [{n}]({u})<br><sub>{s}</sub> | {d} |" for n, u, s, d in t["academic"]]
    out.append("")

    out += [f"### {icon('graduation-cap')} {t['h_education']}", "", t["education"], ""]
    return "\n".join(out)


if __name__ == "__main__":
    for lang in ("pt", "en"):
        (ROOT / T[lang]["file"]).write_text(build(lang), encoding="utf-8")
    print("ok")
