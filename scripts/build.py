"""Gera os SVGs e os READMEs (PT/EN) do perfil de GitHub.

Uso: npm ci --prefix scripts && python3 scripts/build.py   (ou --check para só conferir)
Documentação completa em scripts/README.md.
Saída: assets/ (SVGs claro/escuro e compactos para celular), README.md e README.en.md
Ícones: Simple Icons (CC0) e Lucide (ISC), embutidos nos SVGs. Sem imagens externas.
"""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "assets"
GH = "https://github.com/brielgaa"
LINKEDIN = "https://www.linkedin.com/in/gabrieldasilvabitencourt"
EMAIL = "gsbiten@gmail.com"
SANS = "ui-sans-serif,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"
BRAND = "#3D75FF"  # azul do portfólio brielga.dev

# Contraste conferido (WCAG): textos pequenos >= 4,5:1; nome (texto grande) >= 3:1.
TH = {
    "dark": dict(bg="#0d1117", panel="#151b23", border="#3d444d", text="#f0f6fc", muted="#9198a1",
                 accent="#86A9FF", op=".12"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d1d9e0", text="#1f2328", muted="#59636e",
                  accent="#2A5BD7", op=".08"),
}
PCOLOR = {  # cor secundária por projeto: (escuro, claro)
    "green": ("#3fb950", "#1a7f37"), "blue": ("#86A9FF", "#2A5BD7"),
    "purple": ("#BC8CFF", "#8250DF"), "amber": ("#E3B341", "#9A6700"),
}
TILE_BG = "#212830"
CARD_W = 418  # largura dos cards no README; dois por linha + 4 px de espaço do GitHub
FULL_W = str(2 * CARD_W + 4)  # imagens largas com a mesma largura da grade (não 100%: a página do arquivo é mais larga que o perfil)
SI: Path
LU: Path


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def si_path(n: str) -> str:
    return re.search(r' d="([^"]+)"', (SI / f"{n}.svg").read_text()).group(1)


def lu_inner(n: str) -> str:
    return re.search(r"<svg[^>]*>\s*(.*)</svg>", (LU / f"{n}.svg").read_text(), re.S).group(1).strip()


def lu(n, x, y, size, color, sw=2.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({size / 24:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{lu_inner(n)}</g>')


def wrap(text, width, fs, k=0.53):
    n, out, cur = int(width / (fs * k)), [], ""
    for w in text.split():
        c = f"{cur} {w}".strip()
        if len(c) <= n:
            cur = c
        else:
            out.append(cur)
            cur = w
    return out + ([cur] if cur else [])


def bwrap(text, width, fs, k=0.53):
    """Quebra balanceada: mesmo número de linhas da quebra gulosa, mas sem palavra órfã no fim."""
    base = wrap(text, width, fs, k)
    n = len(base)
    if n < 2:
        return base
    for target in range(len(text) // n, int(width / (fs * k)) + 1):
        lines, cur = [], ""
        for w in text.split():
            c = f"{cur} {w}".strip()
            if len(c) <= target:
                cur = c
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
        if len(lines) == n:
            return lines
    return base


def tw(text, fs, k=0.56):
    return len(text) * fs * k


def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'role="img" font-family="{SANS}"><title>{esc(title)}</title>{body}</svg>')


# ------------------------------------------------------------------ tecnologias
TECH = {
    "Python": ("si", "python", "#FFD43B"), "SQL": ("lu", "braces", "#86A9FF"),
    "Databricks": ("si", "databricks", "#FF3621"), "Power BI": ("lu", "chart-column", "#F2C811"),
    "SQL Server": ("lu", "database", "#F25F5C"), "Pandas": ("si", "pandas", "#E70488"),
    "Git": ("si", "git", "#F05032"),
}
CORE = list(TECH)
EXTRA = ["PySpark", "SQLite", "GeoPandas", "Selenium", "OpenCV", "TensorFlow", "GitHub Actions", "pytest", "Docker"]


def glyph(name, x, y, size):
    kind, icon, color = TECH[name]
    if kind == "si":
        return f'<path transform="translate({x:.1f} {y:.1f}) scale({size / 24:.4f})" fill="{color}" d="{si_path(icon)}"/>'
    return lu(icon, x, y, size, color, 2.2)


# ------------------------------------------------------------------ textos
TXT = {
    "pt": dict(
        file="README.md", title="Analista de Dados · Engenharia de Dados", core="Stack principal",
        bio=("Construo pipelines em Python e SQL que extraem, validam e mantêm o histórico de dados operacionais "
             "até o Power BI. Automatizo o que era manual e trato qualidade de dados como etapa do pipeline, "
             "não como revisão no fim."),
        extra="Também uso", extra_groups=[("Dados", ["PySpark", "SQLite", "GeoPandas"]),
                                           ("Automação e visão", ["Selenium", "OpenCV", "TensorFlow"]),
                                           ("Qualidade e entrega", ["pytest", "GitHub Actions", "Docker"])], h_projects="Projetos em destaque", h_how="Como trabalho",
        projects_note="Projetos de uso interno levam ao estudo de caso no portfólio, sem código nem dados da operação.",
        btn=[("Portfólio", "https://brielga.dev", "globe", True), ("LinkedIn", LINKEDIN, "user-round", False),
             ("E-mail", f"mailto:{EMAIL}", "mail", False),
             ("English", f"{GH}/brielgaa/blob/main/README.en.md", "languages", False)],
        edu=("FORMAÇÃO", "Bacharelado em Ciência da Computação", "UNINOVE · 2025–2028 · em andamento"),
    ),
    "en": dict(
        file="README.en.md", title="Data Analyst · Data Engineering", core="Core stack",
        bio=("I build Python and SQL pipelines that extract, validate and keep the history of operational data "
             "all the way to Power BI. I automate what used to be manual and treat data quality as a pipeline step, "
             "not a final review."),
        extra="Also use", extra_groups=[("Data", ["PySpark", "SQLite", "GeoPandas"]),
                                         ("Automation and vision", ["Selenium", "OpenCV", "TensorFlow"]),
                                         ("Quality and delivery", ["pytest", "GitHub Actions", "Docker"])], h_projects="Featured projects", h_how="How I work",
        projects_note="Internal projects link to the case study in my portfolio, with no code or operational data.",
        btn=[("Portfolio", "https://brielga.dev/en", "globe", True), ("LinkedIn", LINKEDIN, "user-round", False),
             ("Email", f"mailto:{EMAIL}", "mail", False), ("Português", GH, "languages", False)],
        edu=("EDUCATION", "B.Sc. in Computer Science", "UNINOVE · 2025–2028 · in progress"),
    ),
}
PRINCIPLES = [
    ("scan-search", "Rastreabilidade", "cada resultado explicável até a origem",
     "Traceability", "every result explainable back to its source"),
    ("refresh-cw", "Idempotência", "reprocessar não duplica nem corrompe o histórico",
     "Idempotence", "reprocessing never duplicates or corrupts history"),
    ("shield-check", "Qualidade de dados", "validação antes da carga, não depois",
     "Data quality", "validation before loading, not after"),
    ("flask-conical", "Testes automatizados", "suítes e CI acompanhando cada mudança",
     "Automated tests", "suites and CI alongside every change"),
    ("feather", "Simplicidade", "a menor solução que resolve e segue fácil de manter",
     "Simplicity", "the simplest solution that stays easy to maintain"),
]
PROJECTS = [
    dict(slug="geofusion", icon="map-pinned", color="green", public=True,
         href=dict(pt=f"{GH}/geofusion", en=f"{GH}/geofusion"), title=dict(pt="GeoFusion", en="GeoFusion"),
         kicker=dict(pt="ENGENHARIA DE DADOS", en="DATA ENGINEERING"),
         status=dict(pt="Código público", en="Public code"),
         desc=dict(pt="Concilia registros de obra com a malha viária e registra o motivo de cada decisão.",
                   en="Reconciles roadwork records with the road network and records why each decision was made."),
         hl=[dict(pt="Geometria validada por evidência independente; divergências vão para revisão humana",
                  en="Geometry validated by independent evidence; disagreements go to human review"),
             dict(pt="376 testes · consulta por rua e número de 21,8 s para 1,3 s no benchmark do repositório",
                  en="376 tests · street-and-number lookup from 21.8 s to 1.3 s in the repository benchmark")],
         tech=["Python", "GeoPandas", "NetworkX", "SQLite"], link=dict(pt="Código", en="Code")),
    dict(slug="geoinfra-datahub", icon="database-zap", color="blue", public=False,
         href=dict(pt="https://brielga.dev/projetos/geoinfra-datahub", en="https://brielga.dev/en/projects/geoinfra-datahub"),
         title=dict(pt="GeoInfra DataHub", en="GeoInfra DataHub"),
         kicker=dict(pt="ENGENHARIA DE DADOS", en="DATA ENGINEERING"),
         status=dict(pt="Homologação local", en="Local validation"),
         desc=dict(pt="Planilhas exportadas à mão viraram um pipeline que captura, valida e versiona dados para o Power BI.",
                   en="Hand-exported spreadsheets became a pipeline that captures, validates and versions data for Power BI."),
         hl=[dict(pt="Carga idempotente por hash da captura; reenviar o mesmo arquivo não duplica o histórico",
                  en="Idempotent load keyed by capture hash; re-sending a file never duplicates history"),
             dict(pt="O pacote analítico só é trocado quando a nova versão está completa",
                  en="The analytics package is only swapped once the new version is complete")],
         tech=["Python", "SQLite", "Power BI", "Selenium"], link=dict(pt="Estudo de caso", en="Case study")),
    dict(slug="prumexa", icon="app-window", color="purple", public=False,
         href=dict(pt="https://brielga.dev/projetos/prumexa", en="https://brielga.dev/en/projects/prumexa"),
         title=dict(pt="Prumexa", en="Prumexa"), kicker=dict(pt="AUTOMAÇÃO · DESKTOP", en="AUTOMATION · DESKTOP"),
         status=dict(pt="Uso interno", en="Internal use"),
         desc=dict(pt="Automação web, consultas, tratamento de planilhas e relatórios reunidos em um só aplicativo Windows.",
                   en="Web automation, lookups, spreadsheet processing and reports brought into one Windows app."),
         hl=[dict(pt="Rotinas em módulos independentes sobre a mesma interface; falhas mostram o motivo",
                  en="Routines as independent modules on one interface; failures show their reason"),
             dict(pt="82 testes automatizados", en="82 automated tests")],
         tech=["Python", "PySide6", "Selenium", "SQLite"], link=dict(pt="Estudo de caso", en="Case study")),
    dict(slug="vistoria", icon="scan-eye", color="amber", public=False,
         href=dict(pt="https://brielga.dev/projetos/relatorio-fotografico", en="https://brielga.dev/en/projects/photo-inspection-report"),
         title=dict(pt="Relatórios de Vistoria", en="Inspection Reports"),
         kicker=dict(pt="VISÃO COMPUTACIONAL", en="COMPUTER VISION"), status=dict(pt="Uso interno", en="Internal use"),
         desc=dict(pt="Organiza as fotos de cada vistoria e gera o relatório técnico em PDF automaticamente.",
                   en="Organizes each inspection's photos and generates the technical PDF report automatically."),
         hl=[dict(pt="Modelo de visão computacional classifica as fotos em 4 tipos antes de montar o documento",
                  en="A computer vision model sorts photos into 4 types before the document is built")],
         tech=["Python", "TensorFlow", "OpenCV", "ReportLab"], link=dict(pt="Estudo de caso", en="Case study")),
]


# ------------------------------------------------------------------ cabeçalho
# Linhas da stack: todas preenchidas (sem célula vazia). Desktop 4 + 3; celular 2 + 3 + 2.
ROWS_D = [["Python", "SQL", "Databricks", "Power BI"], ["SQL Server", "Pandas", "Git"]]
ROWS_M = [["Python", "Databricks"], ["SQL", "Pandas", "Git"], ["SQL Server", "Power BI"]]


def banner(lang, theme, compact=False):
    t, c = TH[theme], TXT[lang]
    if compact:
        W, x0, nfs, sfs, fs, chh = 434, 22, 34, 18, 15.5, 42
        name_y, title_y, label_y, y0, rows = 58, 90, 124, 136, ROWS_M
    else:
        W, x0, nfs, sfs, fs, chh = 880, 36, 46, 21, 14.5, 38
        name_y, title_y, label_y, y0, rows = 62, 96, 128, 140, ROWS_D
    H = y0 + len(rows) * (chh + 8) - 8 + 22
    b = (f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="{t["panel"]}" stroke="{t["border"]}"/>'
         f'<rect x="1" y="{name_y - 40}" width="4" height="{title_y - name_y + 48}" rx="2" fill="{BRAND}"/>'
         f'<text x="{x0}" y="{name_y}" font-size="{nfs}" font-weight="800" fill="{BRAND}" letter-spacing="-1">Gabriel Bitencourt</text>'
         f'<text x="{x0}" y="{title_y}" font-size="{sfs}" font-weight="500" fill="{t["text"]}">{esc(c["title"])}</text>'
         f'<text x="{x0}" y="{label_y}" font-size="{12 if compact else 11.5}" font-weight="700" letter-spacing="1.6" fill="{t["muted"]}">{esc(c["core"].upper())}</text>'
         f'<line x1="{x0 + tw(c["core"].upper(), 12, 0.8) + 12:.0f}" y1="{label_y - 4}" x2="{W - x0}" y2="{label_y - 4}" stroke="{t["border"]}"/>')
    for r, names in enumerate(rows):
        cw = (W - 2 * x0 + 8) / len(names)
        for i, n in enumerate(names):
            x, y, w = x0 + i * cw, y0 + r * (chh + 8), cw - 8
            ic = chh - 12
            assert tw(n, fs, 0.6) + chh + 6 < w, (n, w)
            b += (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{chh}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>'
                  f'<rect x="{x + 6:.1f}" y="{y + 6}" width="{ic}" height="{ic}" rx="7" fill="{TILE_BG}"/>'
                  f'{glyph(n, x + 6 + (ic - 18) / 2, y + 6 + (ic - 18) / 2, 18)}'
                  f'<text x="{x + chh + 4:.1f}" y="{y + chh / 2 + fs * 0.36:.1f}" font-size="{fs}" font-weight="600" fill="{t["text"]}">{esc(n)}</text>')
    return svg(W, H, f"Gabriel Bitencourt — {c['title']}. {c['core']}: {', '.join(CORE)}", b)


# ------------------------------------------------------------------ botões de link
def button(label, icon, theme, primary):
    t = TH[theme]
    fs, H = 14, 36
    W = int(tw(label, fs, 0.6) + 58)
    fill, stroke = ("#2F62E0", "#2F62E0") if primary else (t["panel"], t["border"])  # branco sobre #2F62E0 = 5,3:1
    fg = "#ffffff" if primary else t["text"]
    body = (f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{fill}" stroke="{stroke}"/>'
            f'{lu(icon, 15, 9, 18, "#ffffff" if primary else t["accent"])}'
            f'<text x="41" y="23" font-size="{fs}" font-weight="600" fill="{fg}">{esc(label)}</text>')
    return svg(W, H, label, body), W


# ------------------------------------------------------------------ cards
FD = dict(chips=3, kick=11.5, title=20, st=12, desc=15.5, dlh=21, hl=13.5, hlh=18, chip=12, link=14)   # desktop
FM = dict(chips=2, kick=13, title=22, st=13.5, desc=17.5, dlh=24, hl=15.5, hlh=21, chip=13.5, link=16)   # celular


def card_layout(p, lang, F=FD):
    W, pad = 434, 22
    d = bwrap(p["desc"][lang], W - 2 * pad, F["desc"], 0.51)
    hls = [bwrap(h[lang], W - 2 * pad - 24, F["hl"], 0.52) for h in p["hl"]]
    st_w = tw(p["status"][lang], F["st"], 0.56) + 30
    kick_end = pad + 50 + tw(p["kicker"][lang], F["kick"], 0.8)
    status_below = kick_end >= W - pad - st_w - 10          # no celular o status desce para baixo do título
    top = 70 + (30 if status_below else 0)                 # linha divisória
    y = top + 6 + F["desc"] * 1.1
    y += (len(d) - 1) * F["dlh"] + 10 + F["hl"] * 1.2
    y += sum(len(x) * F["hlh"] + 6 for x in hls) - F["hlh"] - 6
    return d, hls, st_w, status_below, top, int(y + (66 if F is FM else 56))     # 62 = respiro + chips + margem


def card(p, lang, theme, H, F=FD):
    t = TH[theme]
    col = PCOLOR[p["color"]][0 if theme == "dark" else 1]
    W, pad = 434, 22
    d, hls, st_w, below, top, _ = card_layout(p, lang, F)
    title, st = p["title"][lang], p["status"][lang]
    sx, sy = (pad + 50, 66) if below else (W - pad - st_w, 20)
    b = (f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{t["bg"]}" stroke="{t["border"]}"/>'
         f'<rect x="22" y="0" width="{W - 44}" height="3" rx="1.5" fill="{col}"/>'
         f'<rect x="{pad}" y="20" width="38" height="38" rx="10" fill="{col}" fill-opacity="{t["op"]}" stroke="{col}" stroke-opacity=".45"/>'
         f'{lu(p["icon"], pad + 9, 29, 20, col)}'
         f'<text x="{pad + 50}" y="34" font-size="{F["kick"]}" font-weight="700" letter-spacing="1.3" fill="{t["muted"]}">{esc(p["kicker"][lang])}</text>'
         f'<text x="{pad + 50}" y="{34 + F["title"] + 2}" font-size="{F["title"]}" font-weight="700" fill="{t["text"]}">{esc(title)}</text>'
         f'<rect x="{sx:.1f}" y="{sy}" width="{st_w:.1f}" height="{F["st"] + 10}" rx="{(F["st"] + 10) / 2}" fill="none" stroke="{t["border"]}"/>'
         f'<circle cx="{sx + 12:.1f}" cy="{sy + (F["st"] + 10) / 2}" r="3.5" fill="{col if p["public"] else t["muted"]}"/>'
         f'<text x="{sx + 21:.1f}" y="{sy + (F["st"] + 10) / 2 + F["st"] * 0.36:.1f}" font-size="{F["st"]}" fill="{t["muted"]}">{esc(st)}</text>'
         f'<line x1="{pad}" y1="{top}" x2="{W - pad}" y2="{top}" stroke="{t["border"]}"/>')
    y = top + 6 + F["desc"] * 1.1
    for ln in d:
        b += f'<text x="{pad}" y="{y:.1f}" font-size="{F["desc"]}" fill="{t["text"]}">{esc(ln)}</text>'
        y += F["dlh"]
    y += 10 - F["dlh"] + F["hl"] * 1.2
    for lines in hls:
        b += lu("check", pad, y - F["hl"] + 1, F["hl"] + 1, col, 2.6)
        for ln in lines:
            b += f'<text x="{pad + 24}" y="{y:.1f}" font-size="{F["hl"]}" font-weight="600" fill="{col}">{esc(ln)}</text>'
            y += F["hlh"]
        y += 6
    assert y - F["hlh"] - 6 < H - 48, (p["slug"], lang, y, H)
    x, ch = pad, F["chip"] + 12
    for n in p["tech"][:F["chips"]]:  # mesmo número de chips em PT e EN
        w = tw(n, F["chip"], 0.62) + 18
        if x + w > W - (tw(p["link"][lang], F["link"], 0.6) + 60):
            break
        b += (f'<rect x="{x:.1f}" y="{H - 18 - ch}" width="{w:.1f}" height="{ch}" rx="7" fill="{col}" fill-opacity="{t["op"]}" stroke="{col}" stroke-opacity=".35"/>'
              f'<text x="{x + w / 2:.1f}" y="{H - 18 - ch / 2 + F["chip"] * 0.36:.1f}" text-anchor="middle" font-family="{MONO}" font-size="{F["chip"]}" fill="{col}">{esc(n)}</text>')
        x += w + 6
    b += (f'<text x="{W - pad - 21}" y="{H - 18 - ch / 2 + F["link"] * 0.36:.1f}" text-anchor="end" font-size="{F["link"]}" font-weight="700" fill="{col}">{esc(p["link"][lang])}</text>'
          f'{lu("arrow-up-right", W - pad - 17, H - 18 - ch / 2 - 8, 16, col, 2.4)}')
    alt = f'{title}: {p["desc"][lang]} ' + " ".join(h[lang] + "." for h in p["hl"])
    return svg(W, H, alt, b)


# ------------------------------------------------------------------ como trabalho
def principles(lang, theme, compact=False):
    t = TH[theme]
    cols = 2 if compact else 5
    W, gap, ch = (434 if compact else 880), 10, (166 if compact else 138)
    cw = (W - (cols - 1) * gap) / cols
    rows = -(-len(PRINCIPLES) // cols)
    H = rows * ch + (rows - 1) * gap
    b = ""
    for i, (ic, pt_t, pt_d, en_t, en_d) in enumerate(PRINCIPLES):
        title, desc = (pt_t, pt_d) if lang == "pt" else (en_t, en_d)
        x, y = (i % cols) * (cw + gap), (i // cols) * (ch + gap)
        tfs, dfs = (17, 16) if compact else (13.5, 13)
        lines = wrap(desc, cw - 30, dfs, 0.52)
        assert len(lines) <= 3 and tw(title, 14, 0.5) < cw - 26, (title, lines)
        b += (f'<rect x="{x + .5:.1f}" y="{y + .5}" width="{cw - 1:.1f}" height="{ch - 1}" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>'
              f'<rect x="{x + 16:.1f}" y="{y + 16}" width="34" height="34" rx="9" fill="{BRAND}" fill-opacity="{t["op"]}"/>'
              f'{lu(ic, x + 24, y + 24, 18, t["accent"])}'
              f'<text x="{x + 15:.1f}" y="{y + (74 if compact else 68)}" font-size="{tfs}" font-weight="700" fill="{t["text"]}">{esc(title)}</text>'
              + "".join(f'<text x="{x + 16:.1f}" y="{y + (96 if compact else 88) + k * (dfs + 4)}" font-size="{dfs}" fill="{t["muted"]}">{esc(l)}</text>'
                        for k, l in enumerate(lines)))
    return svg(W, H, TXT[lang]["h_how"] + ": " + "; ".join((p[1] if lang == "pt" else p[3]) for p in PRINCIPLES), b)


# ------------------------------------------------------------------ formação
def education(lang, theme, compact=False):
    t = TH[theme]
    label, degree, detail = TXT[lang]["edu"]
    W, H = (434, 104) if compact else (880, 68)
    iy = 18 if compact else 16
    b = (f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>'
         f'<rect x="16" y="{iy}" width="36" height="36" rx="9" fill="{BRAND}" fill-opacity="{t["op"]}"/>'
         f'{lu("graduation-cap", 24, iy + 8, 20, t["accent"])}')
    if compact:
        b += (f'<text x="66" y="33" font-size="12.5" font-weight="700" letter-spacing="1.4" fill="{t["muted"]}">{label}</text>'
              f'<text x="66" y="58" font-size="17" font-weight="700" fill="{t["text"]}">{esc(degree)}</text>'
              f'<text x="66" y="84" font-size="15.5" fill="{t["muted"]}">{esc(detail)}</text>')
        assert 66 + tw(degree, 17, 0.55) < W - 10, degree
    else:
        b += (f'<text x="66" y="30" font-size="11" font-weight="700" letter-spacing="1.4" fill="{t["muted"]}">{label}</text>'
              f'<text x="66" y="51" font-size="16.5" font-weight="700" fill="{t["text"]}">{esc(degree)}</text>'
              f'<text x="{W - 22}" y="42" text-anchor="end" font-size="14" fill="{t["muted"]}">{esc(detail)}</text>')
    return svg(W, H, f"{degree} — {detail}", b)


# ------------------------------------------------------------------ README
def pic(base, alt, width, href=None, compact=None):
    s = ""
    if compact:
        s += (f'<source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/{compact}-dark.svg">'
              f'<source media="(max-width: 767px)" srcset="./assets/{compact}-light.svg">')
    s += f'<source media="(prefers-color-scheme: dark)" srcset="./assets/{base}-dark.svg">'
    tag = f'<picture>{s}<img src="./assets/{base}-light.svg" width="{width}" alt="{esc(alt)}"></picture>'
    return f'<a href="{href}">{tag}</a>' if href else tag


def icon_h(n):
    # <picture> evita que o GitHub transforme o ícone decorativo em link sem nome acessível
    return f'<picture><img src="./assets/icons/{n}.svg" width="20" height="20" align="top" alt=""></picture>'


def card_alt(p, lang):
    dest = {"pt": ("abre o código no GitHub", "abre o estudo de caso no portfólio"),
            "en": ("opens the code on GitHub", "opens the case study in the portfolio")}[lang][0 if p["public"] else 1]
    hls = " ".join(h[lang] + "." for h in p["hl"])
    return f"{p['title'][lang]} ({p['status'][lang]}) — {p['desc'][lang]} {hls} ({dest})"


def principles_alt(lang):
    i = (1, 2) if lang == "pt" else (3, 4)
    return TXT[lang]["h_how"] + ": " + "; ".join(f"{q[i[0]]}: {q[i[1]]}" for q in PRINCIPLES) + "."


def readme(lang, widths):
    t = TXT[lang]
    L = [pic(f"banner-{lang}", f"Gabriel Bitencourt — {t['title']}. {t['core']}: {', '.join(CORE)}",
             FULL_W, compact=f"banner-compact-{lang}"), ""]
    L += ["<p>"] + [pic(f"btn-{lang}-{i}", lbl, str(widths[(lang, i)]), href)
                    for i, (lbl, href, _, _) in enumerate(t["btn"])] + ["</p>", ""]
    groups = " &nbsp;·&nbsp; ".join(f"{g} " + " ".join(f"`{x}`" for x in xs) for g, xs in t["extra_groups"])
    L += [t["bio"], "", f"**{t['extra']}** &nbsp; {groups}", ""]
    L += [f"### {icon_h('folder-kanban')} {t['h_projects']}", "", "<p>"]
    L += [pic(f"card-{p['slug']}-{lang}", card_alt(p, lang), str(CARD_W), p["href"][lang],
              compact=f"card-compact-{p['slug']}-{lang}") for p in PROJECTS]
    L += ["</p>", "", f"<sub>{t['projects_note']}</sub>", ""]
    L += [f"### {icon_h('workflow')} {t['h_how']}", "",
          pic(f"principles-{lang}", principles_alt(lang), FULL_W, compact=f"principles-compact-{lang}"), "",
          pic(f"education-{lang}", " — ".join(t["edu"][1:]), FULL_W, compact=f"education-compact-{lang}"), ""]
    return "\n".join(L)


def check():
    """Gera tudo em uma cópia temporária e compara com o que está versionado."""
    import filecmp, shutil, subprocess, sys, tempfile
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "repo"
        shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", "node_modules"))
        subprocess.run([sys.executable, str(dst / "scripts" / "build.py"), "--si", str(SI), "--lucide", str(LU)],
                       check=True, stdout=subprocess.DEVNULL)
        names = sorted({str(f.relative_to(r)) for r in (ROOT, dst) for f in (r / "assets").rglob("*.svg")}
                       | {"README.md", "README.en.md"})
        bad = [n for n in names if not ((ROOT / n).exists() and (dst / n).exists()
                                        and filecmp.cmp(ROOT / n, dst / n, shallow=False))]
    if bad:
        raise SystemExit("Desatualizados ou sobrando (rode o gerador e faça commit):\n  " + "\n  ".join(bad))
    print(f"ok: {len(names)} arquivos idênticos ao que o gerador produz")


def main():
    global SI, LU
    nm = ROOT / "scripts" / "node_modules"
    ap = argparse.ArgumentParser(description="Gera assets/ e os READMEs do perfil. Ver scripts/README.md.")
    ap.add_argument("--si", type=Path, default=nm / "simple-icons" / "icons", help="pasta de ícones do Simple Icons")
    ap.add_argument("--lucide", type=Path, default=nm / "lucide-static" / "icons", help="pasta de ícones do Lucide")
    ap.add_argument("--check", action="store_true",
                    help="não grava nada; falha se os arquivos versionados diferirem do que o gerador produziria")
    a = ap.parse_args()
    SI, LU = a.si, a.lucide
    for d in (SI, LU):
        if not d.is_dir():
            raise SystemExit(f"Ícones não encontrados em {d}. Rode: npm ci --prefix scripts")
    if a.check:
        return check()
    if A.exists():
        for f in A.rglob("*.svg"):
            f.unlink()
    (A / "icons").mkdir(parents=True, exist_ok=True)
    for n in ("folder-kanban", "workflow"):
        raw = re.sub(r"<!--.*?-->\s*", "", (LU / f"{n}.svg").read_text(), flags=re.S)
        (A / "icons" / f"{n}.svg").write_text(raw.replace("currentColor", BRAND), encoding="utf-8")
    rows = [PROJECTS[0:2], PROJECTS[2:4]]
    row_h = {(p["slug"], l): max(card_layout(q, l)[-1] for q in r) for r in rows for p in r for l in TXT}
    H = row_h
    widths = {}
    for lang in TXT:
        for th in TH:
            def w(name, s):
                (A / f"{name}-{th}.svg").write_text(s, encoding="utf-8")
            w(f"banner-{lang}", banner(lang, th))
            w(f"banner-compact-{lang}", banner(lang, th, True))
            w(f"principles-{lang}", principles(lang, th))
            w(f"principles-compact-{lang}", principles(lang, th, True))
            w(f"education-{lang}", education(lang, th))
            w(f"education-compact-{lang}", education(lang, th, True))
            for p in PROJECTS:
                w(f"card-{p['slug']}-{lang}", card(p, lang, th, row_h[(p["slug"], lang)]))
                hm = card_layout(p, lang, FM)[-1]
                w(f"card-compact-{p['slug']}-{lang}", card(p, lang, th, hm, FM))
            for i, (lbl, _, icon, primary) in enumerate(TXT[lang]["btn"]):
                s, bw = button(lbl, icon, th, primary)
                w(f"btn-{lang}-{i}", s)
                widths[(lang, i)] = bw
    for lang in TXT:
        (ROOT / TXT[lang]["file"]).write_text(readme(lang, widths), encoding="utf-8")
    print(f"ok: {sum(1 for _ in A.rglob('*.svg'))} SVGs e 2 READMEs gerados")


if __name__ == "__main__":
    main()
