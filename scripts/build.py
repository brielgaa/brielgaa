"""Gera os assets (SVG) e os READMEs PT/EN do perfil — três propostas (a, b, c).

Uso: python scripts/build.py --si <simple-icons/icons> --lucide <lucide-static/icons>
Saída: assets/  e  proposals/<a|b|c>/README.md, README.en.md
Ícones: Simple Icons (CC0) e Lucide (ISC), embutidos nos SVGs.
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
TH = {
    "dark": dict(bg="#0d1117", panel="#151b23", border="#3d444d", text="#f0f6fc", muted="#9198a1",
                 green="#3fb950", op=".12"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d1d9e0", text="#1f2328", muted="#59636e",
                  green="#1a7f37", op=".08"),
}
TILE_BG = "#212830"  # fundo dos ícones de tecnologia: legível nos dois temas
INLINE_GREEN = "#2da44e"
SI: Path
LU: Path


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def si_path(n: str) -> str:
    return re.search(r' d="([^"]+)"', (SI / f"{n}.svg").read_text()).group(1)


def lu_inner(n: str) -> str:
    return re.search(r"<svg[^>]*>\s*(.*)</svg>", (LU / f"{n}.svg").read_text(), re.S).group(1).strip()


def lu(n: str, x: float, y: float, size: float, color: str, sw: float = 2) -> str:
    return (f'<g transform="translate({x} {y}) scale({size / 24:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{lu_inner(n)}</g>')


def wrap(text: str, width: float, fs: float, k: float = 0.54) -> list[str]:
    n, out, cur = int(width / (fs * k)), [], ""
    for w in text.split():
        c = f"{cur} {w}".strip()
        if len(c) <= n:
            cur = c
        else:
            out.append(cur)
            cur = w
    return out + ([cur] if cur else [])


# ------------------------------------------------------------------ tecnologias
TECH = {  # nome: (fonte, ícone, cor do logo)
    "Python": ("si", "python", "#FFD43B"),
    "SQL": ("lu", "braces", "#7CB7FF"),
    "Databricks": ("si", "databricks", "#FF3621"),
    "Power BI": ("lu", "chart-column", "#F2C811"),
    "SQL Server": ("lu", "database", "#F25F5C"),
    "Pandas": ("si", "pandas", "#E70488"),
    "Git": ("si", "git", "#F05032"),
    "PySpark": ("si", "apachespark", "#E25A1C"),
    "SQLite": ("si", "sqlite", "#44A8E0"),
    "GeoPandas": ("si", "geopandas", "#2DBE6C"),
    "Selenium": ("si", "selenium", "#43B02A"),
    "OpenCV": ("si", "opencv", "#8C7CF0"),
    "GitHub Actions": ("si", "githubactions", "#2088FF"),
    "pytest": ("si", "pytest", "#0A9EDC"),
    "Docker": ("si", "docker", "#2496ED"),
}
CORE = ["Python", "SQL", "Databricks", "Power BI", "SQL Server", "Pandas", "Git"]
EXTRA = ["PySpark", "SQLite", "GeoPandas", "Selenium", "OpenCV", "GitHub Actions", "pytest", "Docker"]


def tech_glyph(name: str, x: float, y: float, size: float) -> str:
    kind, icon, color = TECH[name]
    if kind == "si":
        return f'<path transform="translate({x} {y}) scale({size / 24:.4f})" fill="{color}" d="{si_path(icon)}"/>'
    return lu(icon, x, y, size, color, 2.2)


def tech_tile(name: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48" role="img">'
            f'<title>{esc(name)}</title><rect width="48" height="48" rx="11" fill="{TILE_BG}"/>'
            f'{tech_glyph(name, 11, 11, 26)}</svg>')


def slug(name: str) -> str:
    return name.lower().replace(" ", "-")


# ------------------------------------------------------------------ textos
TXT = {
    "pt": dict(
        title="Analista de Dados · Engenharia de Dados",
        bio=("Construo pipelines em Python e SQL que extraem, validam e mantêm o histórico de dados operacionais até o Power BI. "
             "Automatizo o que era manual e trato qualidade de dados como etapa do pipeline, não como revisão no fim."),
        links=lambda: (f"**[Portfólio](https://brielga.dev)** · [LinkedIn]({LINKEDIN}) · [{EMAIL}](mailto:{EMAIL})"
                       f" · <sub>PT · [EN]({GH}/brielgaa/blob/main/README.en.md)</sub>"),
        h_stack="Stack", core="Principal", extra="Complementar",
        h_projects="Projetos em destaque", h_how="Como trabalho",
        edu="<sub>Bacharelado em Ciência da Computação · UNINOVE · 2025–2028</sub>",
    ),
    "en": dict(
        title="Data Analyst · Data Engineering",
        bio=("I build Python and SQL pipelines that extract, validate and keep the history of operational data all the way to Power BI. "
             "I automate what used to be manual and treat data quality as a pipeline step, not a final review."),
        links=lambda: (f"**[Portfolio](https://brielga.dev/en)** · [LinkedIn]({LINKEDIN}) · [{EMAIL}](mailto:{EMAIL})"
                       f" · <sub>[PT]({GH}) · EN</sub>"),
        h_stack="Stack", core="Core", extra="Also use",
        h_projects="Featured projects", h_how="How I work",
        edu="<sub>B.Sc. in Computer Science · UNINOVE · 2025–2028</sub>",
    ),
}
PRINCIPLES = [  # (ícone, pt título, pt texto, en título, en texto)
    ("scan-search", "Rastreabilidade", "cada resultado explicável até a origem",
     "Traceability", "every result explainable back to its source"),
    ("refresh-cw", "Idempotência", "reprocessar não duplica nem corrompe o histórico",
     "Idempotence", "reprocessing never duplicates or corrupts history"),
    ("shield-check", "Qualidade de dados", "validação antes da carga, não depois",
     "Data quality", "validation before loading, not after"),
    ("flask-conical", "Testes automatizados", "suítes e CI em cada mudança",
     "Automated tests", "suites and CI on every change"),
    ("feather", "Simplicidade", "a menor solução que resolve e continua fácil de manter",
     "Simplicity", "the smallest solution that works and stays maintainable"),
]

PROJECTS = [
    dict(slug="geofusion", icon="map-pinned", href=dict(pt=f"{GH}/geofusion", en=f"{GH}/geofusion"), public=True,
         title=dict(pt="GeoFusion", en="GeoFusion"),
         kicker=dict(pt="ENGENHARIA DE DADOS · GEO", en="DATA ENGINEERING · GEO"),
         status=dict(pt="Código público", en="Public code"),
         desc=dict(pt="Cruza registros de obra com a malha viária e registra o motivo de cada decisão. Quando as fontes discordam, o caso vai para revisão humana.",
                   en="Matches roadwork records against the road network and records why each decision was made. When sources disagree, the case goes to human review."),
         short=dict(pt="Cruza registros de obra com a malha viária e registra o motivo de cada decisão.",
                    en="Matches roadwork records to the road network and records why each decision was made."),
         metric=dict(pt="376 testes · consulta de 21,8 s para 1,3 s",
                     en="376 tests · lookup from 21.8 s to 1.3 s"),
         tech=["Python", "Pandas", "GeoPandas", "SQLite"], link=dict(pt="Código", en="Code")),
    dict(slug="geoinfra-datahub", icon="database-zap", public=False,
         href=dict(pt="https://brielga.dev/projetos/geoinfra-datahub", en="https://brielga.dev/en/projects/geoinfra-datahub"),
         title=dict(pt="GeoInfra DataHub", en="GeoInfra DataHub"),
         kicker=dict(pt="ENGENHARIA DE DADOS", en="DATA ENGINEERING"),
         status=dict(pt="Homologado", en="Validated"),
         desc=dict(pt="Planilhas exportadas à mão viraram um pipeline que captura, valida, versiona e publica o pacote analítico para o Power BI.",
                   en="Hand-exported spreadsheets became a pipeline that captures, validates, versions and publishes the analytics package to Power BI."),
         short=dict(pt="Pipeline que captura, valida, versiona e publica dados operacionais para o Power BI.",
                    en="Pipeline that captures, validates, versions and publishes operational data to Power BI."),
         metric=dict(pt="Carga idempotente por hash da captura",
                     en="Idempotent load keyed by capture hash"),
         tech=["Python", "SQLite", "Selenium", "Power BI"], link=dict(pt="Estudo de caso", en="Case study")),
    dict(slug="prumexa", icon="app-window", public=False,
         href=dict(pt="https://brielga.dev/projetos/prumexa", en="https://brielga.dev/en/projects/prumexa"),
         title=dict(pt="Prumexa", en="Prumexa"),
         kicker=dict(pt="AUTOMAÇÃO · DESKTOP", en="AUTOMATION · DESKTOP"),
         status=dict(pt="Uso interno", en="Internal use"),
         desc=dict(pt="Automação web, consultas, tratamento de planilhas e relatórios reunidos em um aplicativo Windows modular.",
                   en="Web automation, lookups, spreadsheet processing and reports in one modular Windows app."),
         short=dict(pt="Rotinas de automação, consultas e relatórios em um aplicativo Windows modular.",
                    en="Automation routines, lookups and reports in one modular Windows app."),
         metric=dict(pt="82 testes · credenciais fora do código",
                     en="82 tests · credentials kept out of code"),
         tech=["Python", "PySide6", "Selenium", "SQLite"], link=dict(pt="Estudo de caso", en="Case study")),
    dict(slug="vistoria", icon="scan-eye", public=False,
         href=dict(pt="https://brielga.dev/projetos/relatorio-fotografico", en="https://brielga.dev/en/projects/photo-inspection-report"),
         title=dict(pt="Relatórios de Vistoria", en="Inspection Reports"),
         kicker=dict(pt="VISÃO COMPUTACIONAL", en="COMPUTER VISION"),
         status=dict(pt="Uso interno", en="Internal use"),
         desc=dict(pt="Classifica as fotos de cada vistoria, organiza as evidências e gera o relatório técnico em PDF automaticamente.",
                   en="Classifies each inspection's photos, organizes the evidence and generates the technical PDF report automatically."),
         short=dict(pt="Classifica as fotos da vistoria e gera o relatório técnico em PDF automaticamente.",
                    en="Classifies inspection photos and generates the technical PDF report automatically."),
         metric=dict(pt="Modelo classifica as fotos em 4 tipos",
                     en="Model sorts photos into 4 types"),
         tech=["Python", "TensorFlow", "OpenCV", "ReportLab"], link=dict(pt="Estudo de caso", en="Case study")),
]


# ------------------------------------------------------------------ SVGs
def header(lang: str, theme: str) -> str:
    t = TH[theme]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="560" height="70" viewBox="0 0 560 70" role="img">'
            f'<title>Gabriel Bitencourt — {esc(TXT[lang]["title"])}</title><g font-family="{SANS}">'
            f'<text x="0" y="32" font-size="32" font-weight="700" fill="{t["green"]}" letter-spacing="-0.6">Gabriel Bitencourt</text>'
            f'<rect x="0" y="45" width="3" height="20" rx="1.5" fill="{t["green"]}"/>'
            f'<text x="12" y="61" font-size="17" fill="{t["muted"]}">{esc(TXT[lang]["title"])}</text></g></svg>')


def banner(lang: str, theme: str, compact: bool = False) -> str:
    """Proposta B: nome, título e stack principal no mesmo painel."""
    t = TH[theme]
    W, H = (434, 214) if compact else (880, 150)
    tiles = ""
    x0, y0 = (26, 150) if compact else (520, 52)
    step = 54 if compact else 48
    for i, n in enumerate(CORE):
        x = x0 + (i % (7 if compact else 7)) * step
        tiles += (f'<g><title>{esc(n)}</title><rect x="{x}" y="{y0}" width="{step - 8}" height="{step - 8}" rx="10" fill="{TILE_BG}"/>'
                  f'{tech_glyph(n, x + (step - 8 - 24) / 2, y0 + (step - 8 - 24) / 2, 24)}</g>')
    label_y = y0 - 12
    label = TXT[lang]["core"].upper()
    name_fs = 32 if compact else 36
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">'
            f'<title>Gabriel Bitencourt — {esc(TXT[lang]["title"])}. {", ".join(CORE)}</title>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{t["panel"]}" stroke="{t["border"]}"/>'
            f'<g font-family="{SANS}"><text x="26" y="{58 if not compact else 54}" font-size="{name_fs}" font-weight="700" fill="{t["green"]}" letter-spacing="-0.6">Gabriel Bitencourt</text>'
            f'<rect x="26" y="{74 if not compact else 70}" width="3" height="20" rx="1.5" fill="{t["green"]}"/>'
            f'<text x="38" y="{90 if not compact else 86}" font-size="17" fill="{t["muted"]}">{esc(TXT[lang]["title"])}</text>'
            f'<text x="{x0}" y="{label_y}" font-size="11" font-weight="600" letter-spacing="1.6" fill="{t["muted"]}">{esc(label)}</text></g>'
            f'{tiles}</svg>')


def chips(tech, x, y, t, max_x, fs=12):
    out = ""
    for n in tech:
        w = 0.62 * fs * len(n) + 16
        if x + w > max_x:
            break
        out += (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="22" rx="6" fill="{t["green"]}" fill-opacity="{t["op"]}" stroke="{t["green"]}" stroke-opacity=".3"/>'
                f'<text x="{x + w / 2:.1f}" y="{y + 15.2}" text-anchor="middle" font-family="{MONO}" font-size="{fs}" fill="{t["green"]}">{esc(n)}</text>')
        x += w + 6
    return out


def card(p: dict, lang: str, theme: str, H: int, slim: bool = False) -> str:
    t = TH[theme]
    W, pad = 434, 22
    title = p["title"][lang]
    st = p["status"][lang]
    st_w = 6.9 * len(st) + 26
    dot = t["green"] if p["public"] else t["muted"]
    y = 92
    body = ""
    desc = wrap(p["short" if slim else "desc"][lang], W - 2 * pad, 14.5)
    for ln in desc:
        body += f'<text x="{pad}" y="{y}" font-size="14.5" fill="{t["text"]}">{esc(ln)}</text>'
        y += 20
    y += 8
    for i, ln in enumerate(wrap(p["metric"][lang], W - 2 * pad - 20, 13.5)):
        if i == 0:
            body += lu("sparkle" if False else "trending-up", pad, y - 12, 14, t["green"])
        body += f'<text x="{pad + 20}" y="{y}" font-size="13.5" font-weight="600" fill="{t["green"]}">{esc(ln)}</text>'
        y += 18
    bottom = y
    assert pad + 48 + len(p["kicker"][lang]) * 8.3 < W - pad - st_w - 6, ("kicker", p["slug"], lang)
    assert bottom < H - 40, (p["slug"], lang, bottom, H)
    link = p["link"][lang]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" font-family="{SANS}">'
            f'<title>{esc(title)}: {esc(p["short"][lang])} {esc(p["metric"][lang])}</title>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>'
            f'<rect x=".5" y="12" width="3" height="40" rx="1.5" fill="{t["green"]}"/>'
            f'<rect x="{pad}" y="18" width="36" height="36" rx="9" fill="{t["green"]}" fill-opacity="{t["op"]}" stroke="{t["green"]}" stroke-opacity=".35"/>'
            f'{lu(p["icon"], pad + 8, 26, 20, t["green"])}'
            f'<text x="{pad + 48}" y="31" font-size="11" font-weight="600" letter-spacing="1.4" fill="{t["muted"]}">{esc(p["kicker"][lang])}</text>'
            f'<text x="{pad + 48}" y="52" font-size="19" font-weight="700" fill="{t["text"]}">{esc(title)}</text>'
            f'<rect x="{W - pad - st_w:.1f}" y="18" width="{st_w:.1f}" height="20" rx="10" fill="none" stroke="{t["border"]}"/>'
            f'<circle cx="{W - pad - st_w + 11:.1f}" cy="28" r="3.2" fill="{dot}"/>'
            f'<text x="{W - pad - st_w + 19:.1f}" y="32" font-size="11.5" fill="{t["muted"]}">{esc(st)}</text>'
            f'<line x1="{pad}" y1="66" x2="{W - pad}" y2="66" stroke="{t["border"]}"/>'
            f'{body}{chips(p["tech"], pad, H - 36, t, W - 130)}'
            f'<text x="{W - pad - 18}" y="{H - 20}" text-anchor="end" font-size="13.5" font-weight="600" fill="{t["green"]}">{esc(link)}</text>'
            f'{lu("arrow-up-right", W - pad - 16, H - 32, 15, t["green"])}</svg>')


def card_height(p: dict, lang: str, slim: bool) -> int:
    d = wrap(p["short" if slim else "desc"][lang], 434 - 44, 14.5)
    m = wrap(p["metric"][lang], 434 - 64, 13.5)
    return 92 + len(d) * 20 + 8 + len(m) * 18 + 44


def principles(lang: str, theme: str, compact: bool = False) -> str:
    """Proposta B: cinco princípios em faixa (ou grade compacta no celular)."""
    t = TH[theme]
    cols = 2 if compact else 5
    W = 434 if compact else 880
    cw = (W - (cols - 1) * 10) / cols
    ch = 116 if compact else 126
    rows = -(-len(PRINCIPLES) // cols)
    H = rows * ch + (rows - 1) * 10
    out = ""
    for i, (ic, pt_t, pt_d, en_t, en_d) in enumerate(PRINCIPLES):
        title, desc = (pt_t, pt_d) if lang == "pt" else (en_t, en_d)
        x = (i % cols) * (cw + 10)
        y = (i // cols) * (ch + 10)
        lines = wrap(desc, cw - 28, 12.5, 0.5)
        assert len(lines) <= 3, (title, lines)
        out += (f'<rect x="{x + .5:.1f}" y="{y + .5}" width="{cw - 1:.1f}" height="{ch - 1}" rx="10" fill="{t["panel"]}" stroke="{t["border"]}"/>'
                f'{lu(ic, x + 14, y + 14, 18, t["green"])}'
                f'<text x="{x + 14:.1f}" y="{y + 54}" font-size="14" font-weight="700" fill="{t["text"]}">{esc(title)}</text>'
                + "".join(f'<text x="{x + 14:.1f}" y="{y + 74 + k * 16}" font-size="12.5" fill="{t["muted"]}">{esc(l)}</text>' for k, l in enumerate(lines)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" font-family="{SANS}">'
            f'<title>{esc(TXT[lang]["h_how"])}</title>{out}</svg>')


def inline_icon(n: str) -> str:
    raw = re.sub(r"<!--.*?-->\s*", "", (LU / f"{n}.svg").read_text(), flags=re.S)
    return raw.replace("currentColor", INLINE_GREEN)


# ------------------------------------------------------------------ README
def pic(base: str, alt: str, width: str, href: str | None = None, compact: str | None = None, p: str = "./assets") -> str:
    srcs = ""
    if compact:
        srcs += (f'<source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="{p}/{compact}-dark.svg">'
                 f'<source media="(max-width: 767px)" srcset="{p}/{compact}-light.svg">')
    srcs += f'<source media="(prefers-color-scheme: dark)" srcset="{p}/{base}-dark.svg">'
    tag = f'<picture>{srcs}<img src="{p}/{base}-light.svg" width="{width}" alt="{esc(alt)}"></picture>'
    return f'<a href="{href}">{tag}</a>' if href else tag


def tech_inline(names, size, p="./assets"):
    return " ".join(f'<img src="{p}/tech/{slug(n)}.svg" width="{size}" height="{size}" align="middle" alt="{esc(n)}" title="{esc(n)}">' for n in names)


def tech_named(names, size, p="./assets"):
    return " &nbsp; ".join(f'<img src="{p}/tech/{slug(n)}.svg" width="{size}" height="{size}" align="middle" alt=""> {esc(n)}' for n in names)


def cards_grid(lang, style, p="./assets"):
    # largura fixa: 2 por linha no desktop; no celular o max-width:100% do GitHub empilha
    out = [pic(f"card-{pr['slug']}-{lang}", f"{pr['title'][lang]} — {pr['short'][lang]}", "388", pr["href"][lang], p=p)
           for pr in PROJECTS]
    return "<p>\n" + "\n".join(out) + "\n</p>"


def ico(n, s=16, p="./assets"):
    return f'<img src="{p}/icons/{n}.svg" width="{s}" height="{s}" align="top" alt="">'


def readme(variant: str, lang: str, p: str = "./assets") -> str:
    t = TXT[lang]
    how_inline = " &nbsp;·&nbsp; ".join(f"{ico(ic, 16, p)} **{a if lang == 'pt' else c}**" for ic, a, b, c, d in PRINCIPLES)
    L: list[str] = []
    if variant == "a":  # Editorial: nativo, cards completos
        L += [pic(f"header-{lang}", f"Gabriel Bitencourt — {t['title']}", "560", p=p), "", t["bio"], "", t["links"](), ""]
        L += [f"### {t['h_stack']}", "", f"{tech_named(CORE, 20, p)}", "",
              f"**{t['extra']}:** {' · '.join(EXTRA)}", ""]
        L += [f"### {t['h_projects']}", "", cards_grid(lang, "", p), ""]
        L += [f"### {t['h_how']}", ""]
        for ic, a, b, c, d in PRINCIPLES:
            L += [f"{ico(ic, 16, p)} **{a if lang == 'pt' else c}** · {b if lang == 'pt' else d}<br>"]
        L[-1] = L[-1].removesuffix("<br>")
        L += ["", t["edu"], ""]
    elif variant == "b":  # Painel: banner com stack, princípios em faixa
        L += [pic(f"banner-{lang}", f"Gabriel Bitencourt — {t['title']}", "100%", compact=f"banner-compact-{lang}", p=p), "",
              t["bio"], "", t["links"](), "",
              f"**{t['extra']}:** {' · '.join(EXTRA)}", ""]
        L += [f"### {t['h_projects']}", "", cards_grid(lang, "", p), ""]
        L += [f"### {t['h_how']}", "", pic(f"principles-{lang}", t["h_how"], "100%", compact=f"principles-compact-{lang}", p=p), ""]
        L += [t["edu"], ""]
    else:  # c — Denso: cabeçalho, stack em duas linhas, cards enxutos, princípios em uma linha
        L += [pic(f"header-{lang}", f"Gabriel Bitencourt — {t['title']}", "480", p=p), "", t["bio"], "", t["links"](), ""]
        L += [tech_inline(CORE, 32, p), "", f"**{t['extra']}:** {' · '.join(EXTRA)}", ""]
        L += [cards_grid(lang, "-slim", p), ""]
        L += [how_inline, "", t["edu"], ""]
    return "\n".join(L)


def main() -> None:
    global SI, LU
    ap = argparse.ArgumentParser()
    ap.add_argument("--si", type=Path, required=True)
    ap.add_argument("--lucide", type=Path, required=True)
    a = ap.parse_args()
    SI, LU = a.si, a.lucide
    for d in ("tech", "icons"):
        (A / d).mkdir(parents=True, exist_ok=True)
    for n in TECH:
        (A / "tech" / f"{slug(n)}.svg").write_text(tech_tile(n), encoding="utf-8")
    for n in {p[0] for p in PRINCIPLES}:
        (A / "icons" / f"{n}.svg").write_text(inline_icon(n), encoding="utf-8")
    H = max(card_height(p, l, False) for p in PROJECTS for l in TXT)
    Hs = max(card_height(p, l, True) for p in PROJECTS for l in TXT)
    for lang in TXT:
        for th in TH:
            w = lambda name, s: (A / f"{name}-{lang}-{th}.svg").write_text(s, encoding="utf-8")
            w("header", header(lang, th))
            w("banner", banner(lang, th))
            w("banner-compact", banner(lang, th, True))
            w("principles", principles(lang, th))
            w("principles-compact", principles(lang, th, True))
            for p in PROJECTS:
                w(f"card-{p['slug']}", card(p, lang, th, Hs, slim=True))
    for v in "abc":
        d = ROOT / "proposals" / v
        d.mkdir(parents=True, exist_ok=True)
        (d / "README.md").write_text(readme(v, "pt", "../../assets"), encoding="utf-8")
        (d / "README.en.md").write_text(readme(v, "en", "../../assets"), encoding="utf-8")
    print("ok", H, Hs)


if __name__ == "__main__":
    main()
