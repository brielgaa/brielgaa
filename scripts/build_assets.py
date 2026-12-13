"""Gera os SVGs do README de perfil (header e cards de projeto).

Uso:  python scripts/build_assets.py --lucide <pasta de ícones do lucide-static>

Gera variantes clara/escura e PT/EN em assets/. Sem dependências além da
biblioteca padrão. Ícones: Lucide (ISC), embutidos nos SVGs.
"""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"

THEMES = {
    "dark": dict(bg="#0d1117", panel="#151b23", border="#3d444d", text="#f0f6fc",
                 muted="#9198a1", accent="#3fb950", chip="#3fb950", chip_bg="#3fb950",
                 chip_bg_op=".10", node="#3d444d"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d1d9e0", text="#1f2328",
                  muted="#59636e", accent="#1a7f37", chip="#1a7f37", chip_bg="#1a7f37",
                  chip_bg_op=".08", node="#d1d9e0"),
}
SANS = "ui-sans-serif,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"

LUCIDE: Path


def icon(name: str, x: float, y: float, size: float, color: str) -> str:
    raw = (LUCIDE / f"{name}.svg").read_text()
    inner = re.search(r"<svg[^>]*>\s*(.*)</svg>", raw, re.S).group(1).strip()
    s = size / 24
    return (f'<g transform="translate({x} {y}) scale({s:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{inner}</g>')


def wrap(text: str, width_px: float, fs: float, factor: float = 0.54) -> list[str]:
    max_chars = int(width_px / (fs * factor))
    lines, cur = [], ""
    for w in text.split():
        cand = f"{cur} {w}".strip()
        if len(cand) <= max_chars:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def esc(s: str) -> str:
    return html.escape(s, quote=True)


# ----------------------------------------------------------------- header
HEADER = {
    "pt": dict(sub="Analista de Dados · Engenharia de Dados",
               stack="SQL · Python · Databricks · Power BI · ETL",
               steps=["fontes", "validação", "histórico", "entrega"],
               desc="Analista de Dados com foco em Engenharia de Dados. SQL, Python, Databricks, Power BI e ETL."),
    "en": dict(sub="Data Analyst · Data Engineering",
               stack="SQL · Python · Databricks · Power BI · ETL",
               steps=["sources", "validation", "history", "delivery"],
               desc="Data Analyst focused on Data Engineering. SQL, Python, Databricks, Power BI and ETL."),
}


def header(lang: str, theme: str) -> str:
    t, c = THEMES[theme], HEADER[lang]
    xs = [0, 78, 156, 234]
    nodes = []
    for i, x in enumerate(xs):
        last = i == len(xs) - 1
        fill = t["accent"] if last else t["panel"]
        stroke = t["accent"] if i >= 1 else t["muted"]
        r = 6 + i
        nodes.append(f'<circle cx="{x}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
    labels = "".join(f'<text x="{x}" y="34">{esc(s)}</text>' for x, s in zip(xs, c["steps"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="180" viewBox="0 0 880 180" role="img" aria-labelledby="t d">
<title id="t">Gabriel Bitencourt</title><desc id="d">{esc(c["desc"])}</desc>
<rect x=".5" y=".5" width="879" height="179" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>
<g font-family="{SANS}">
<text x="40" y="76" font-size="36" font-weight="700" fill="{t["accent"]}" letter-spacing="-0.6">Gabriel Bitencourt</text>
<text x="40" y="108" font-size="17" fill="{t["text"]}">{esc(c["sub"])}</text>
<text x="40" y="142" font-size="13.5" fill="{t["muted"]}" font-family="{MONO}">{esc(c["stack"])}</text>
</g>
<g transform="translate(588 88)">
<path d="M0 0 H234" stroke="{t["node"]}" stroke-width="1.6"/>
<path d="M78 0 H234" stroke="{t["accent"]}" stroke-width="1.6" stroke-opacity=".55"/>
{"".join(nodes)}
<g font-family="{MONO}" font-size="11" fill="{t["muted"]}" text-anchor="middle">{labels}</g>
</g>
</svg>'''


def header_compact(lang: str, theme: str) -> str:
    """Cabeçalho para telas estreitas: sem diagrama, tipografia maior."""
    t, c = THEMES[theme], HEADER[lang]
    parts = c["stack"].split(" · ")
    l1, l2 = " · ".join(parts[:3]), " · ".join(parts[3:])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="434" height="200" viewBox="0 0 434 200" role="img" aria-labelledby="t d">
<title id="t">Gabriel Bitencourt</title><desc id="d">{esc(c["desc"])}</desc>
<rect x=".5" y=".5" width="433" height="199" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>
<g font-family="{SANS}">
<text x="26" y="64" font-size="34" font-weight="700" fill="{t["accent"]}" letter-spacing="-0.6">Gabriel Bitencourt</text>
<text x="26" y="100" font-size="18" fill="{t["text"]}">{esc(c["sub"])}</text>
<g font-size="15" fill="{t["muted"]}" font-family="{MONO}"><text x="26" y="140">{esc(l1)}</text><text x="26" y="166">{esc(l2)}</text></g>
</g>
</svg>'''


# ----------------------------------------------------------------- cards
PROJECTS = [
    dict(slug="geofusion", icon="map-pinned", wide=True,
         status=dict(pt="Código público", en="Public code"), public=True,
         kicker=dict(pt="ENGENHARIA DE DADOS · GEOESPACIAL", en="DATA ENGINEERING · GEOSPATIAL"),
         title="GeoFusion",
         problem=dict(pt="Registros de obra chegam com nome abreviado, número faltando e coordenada fora do lugar. "
                         "O GeoFusion cruza cada registro com a malha viária, reúne as evidências e registra o motivo de cada decisão.",
                      en="Roadwork records arrive with abbreviated names, missing numbers and misplaced coordinates. "
                         "GeoFusion matches each record against the road network, gathers the evidence and records why each decision was made."),
         edge=dict(pt="Geometria oficial separada da reconstruída. Quando as fontes discordam, o caso vai para revisão humana.",
                   en="Official geometry kept apart from reconstructed geometry. When sources disagree, the case goes to human review."),
         flow=dict(pt=["registro", "normalização", "resolução da via", "validação", "auditoria"],
                   en=["record", "normalization", "street resolution", "validation", "audit"]),
         tech=["Python", "Pandas", "GeoPandas", "NetworkX", "SQLite", "Streamlit"],
         link=dict(pt="Código", en="Code")),
    dict(slug="geoinfra-datahub", icon="database-zap", public=False,
         status=dict(pt="Homologado localmente", en="Validated locally"),
         kicker=dict(pt="ENGENHARIA DE DADOS", en="DATA ENGINEERING"),
         title="GeoInfra DataHub",
         problem=dict(pt="Relatórios operacionais chegavam como planilhas exportadas à mão, sem histórico confiável. "
                         "O pipeline captura, valida e carrega cada arquivo e publica o pacote para o Power BI.",
                      en="Operational reports arrived as hand-exported spreadsheets with no reliable history. "
                         "The pipeline captures, validates and loads each file, then publishes the package to Power BI."),
         edge=dict(pt="Reenviar a mesma captura não duplica o histórico; o pacote só é trocado quando está completo.",
                   en="Re-sending the same capture never duplicates history; the package is only swapped once complete."),
         tech=["Python", "SQLite", "Power BI", "Selenium", "Docker"],
         link=dict(pt="Estudo de caso", en="Case study")),
    dict(slug="relatorio-fotografico", icon="scan-eye", public=False,
         status=dict(pt="Uso interno", en="Internal use"),
         kicker=dict(pt="VISÃO COMPUTACIONAL · AUTOMAÇÃO", en="COMPUTER VISION · AUTOMATION"),
         title=dict(pt="Relatório fotográfico", en="Photo inspection report"),
         problem=dict(pt="Cada vistoria reúne fotos de fachada, área e medições. Um modelo classifica as fotos "
                         "em quatro tipos, organiza as evidências e gera o relatório técnico em PDF.",
                      en="Each inspection gathers facade, area and measurement photos. A model sorts the photos "
                         "into four types, organizes the evidence and generates the technical PDF report."),
         edge=dict(pt="A montagem do documento deixa de depender de ordenar fotos à mão.",
                   en="Building the document no longer depends on sorting photos by hand."),
         tech=["Python", "TensorFlow", "OpenCV", "ReportLab"],
         link=dict(pt="Estudo de caso", en="Case study")),
    dict(slug="prumexa", icon="app-window", public=False,
         status=dict(pt="Uso interno", en="Internal use"),
         kicker=dict(pt="AUTOMAÇÃO · DESKTOP", en="AUTOMATION · DESKTOP"),
         title="Prumexa",
         problem=dict(pt="Automação web, consultas, tratamento de planilhas e relatórios da operação "
                         "reunidos em um aplicativo Windows, em módulos e com a mesma interface.",
                      en="Web automation, lookups, spreadsheet processing and operational reports "
                         "brought into one modular Windows app with a single interface."),
         edge=dict(pt="Credenciais fora do código, erros com motivo explícito e instalação sem exigir Python.",
                   en="Credentials kept out of the code, errors with an explicit reason, installs without Python."),
         tech=["Python", "PySide6", "Selenium", "SQLite", "PyInstaller"],
         link=dict(pt="Estudo de caso", en="Case study")),
    dict(slug="geojardins", icon="map", public=False,
         status=dict(pt="Em desenvolvimento", en="In development"),
         kicker=dict(pt="DADOS GEOGRÁFICOS", en="GEOSPATIAL DATA"),
         title="GeoJardins",
         problem=dict(pt="A divisão de áreas da operação vivia em documentos cartográficos. Virou um mapa que "
                         "informa a área responsável por cada endereço, um a um ou em lote.",
                      en="The operation's area boundaries lived in cartographic documents. They became a map that "
                         "returns the responsible area for each address, one by one or in batch."),
         edge=dict(pt="Perto da divisa, o sistema sinaliza para conferência em vez de arriscar.",
                   en="Near a boundary, the system flags the point for review instead of guessing."),
         tech=["Python", "GeoPandas", "Shapely", "SQLite", "PySide6"],
         link=dict(pt="Estudo de caso", en="Case study")),
]
LABEL = dict(pt=dict(edge="DIFERENCIAL"), en=dict(edge="WHAT SETS IT APART"))


def chips(tech, x, y, t, max_x):
    out = ""
    for name in tech:
        w = 7.6 * len(name) + 18
        if x + w > max_x:
            break
        out += (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="24" rx="6" fill="{t["chip_bg"]}" '
                f'fill-opacity="{t["chip_bg_op"]}" stroke="{t["chip"]}" stroke-opacity=".35"/>'
                f'<text x="{x + w / 2:.1f}" y="{y + 16.6}" text-anchor="middle" font-family="{MONO}" '
                f'font-size="12.5" fill="{t["chip"]}">{esc(name)}</text>')
        x += w + 6
    return out


def needed_height(p: dict, lang: str) -> int:
    wide = p.get("wide", False)
    text_w = 470 if wide else 434 - 48
    n = len(wrap(p["problem"][lang], text_w, 15)) * 21 + 10 + 19 + len(wrap(p["edge"][lang], text_w, 14.5)) * 20
    flow = 100 + len(p.get("flow", {}).get(lang, [])) * 25 if wide else 0
    return max(122 + n, flow) + 60


def card(p: dict, lang: str, theme: str, H: int) -> str:
    t = THEMES[theme]
    wide = p.get("wide", False)
    W = 880 if wide else 434
    title = p["title"][lang] if isinstance(p["title"], dict) else p["title"]
    text_w = 470 if wide else W - 48
    fs = 15
    plines = wrap(p["problem"][lang], text_w, fs)
    elines = wrap(p["edge"][lang], text_w, 14.5)
    y = 122
    body = ""
    for ln in plines:
        body += f'<text x="24" y="{y}" font-size="{fs}" fill="{t["text"]}">{esc(ln)}</text>'
        y += 21
    y += 10
    body += (f'<text x="24" y="{y}" font-size="11.5" font-weight="600" letter-spacing="1.4" '
             f'fill="{t["accent"]}">{LABEL[lang]["edge"]}</text>')
    y += 19
    for ln in elines:
        body += f'<text x="24" y="{y}" font-size="14.5" fill="{t["muted"]}">{esc(ln)}</text>'
        y += 20
    content_bottom = y
    dot = t["accent"] if p["public"] else t["muted"]
    st = p["status"][lang]
    st_w = 7.1 * len(st) + 28
    status = (f'<rect x="{W - 24 - st_w:.1f}" y="73" width="{st_w:.1f}" height="22" rx="11" fill="{t["bg"]}" stroke="{t["border"]}"/>'
              f'<circle cx="{W - 24 - st_w + 12:.1f}" cy="84" r="3.5" fill="{dot}"/>'
              f'<text x="{W - 24 - st_w + 21:.1f}" y="88.6" font-size="12.5" fill="{t["muted"]}">{esc(st)}</text>')
    link = p["link"][lang]
    link_svg = (f'<text x="{W - 42}" y="{H - 22}" text-anchor="end" font-size="14.5" font-weight="600" '
                f'fill="{t["accent"]}">{esc(link)}</text>' + icon("arrow-up-right", W - 40, H - 35, 16, t["accent"]))
    side = ""
    if wide:
        sx, sy = 540, 106
        side += f'<line x1="{sx - 22}" y1="104" x2="{sx - 22}" y2="{H - 60}" stroke="{t["border"]}"/>'
        for i, step in enumerate(p["flow"][lang]):
            cy = sy + 8 + i * 25
            last = i == len(p["flow"][lang]) - 1
            side += (f'<circle cx="{sx + 6}" cy="{cy}" r="4.5" fill="{t["accent"] if last else t["panel"]}" '
                     f'stroke="{t["accent"]}" stroke-width="1.5"/>'
                     f'<text x="{sx + 22}" y="{cy + 4.5}" font-family="{MONO}" font-size="13.5" fill="{t["muted"]}">{esc(step)}</text>')
            if not last:
                side += f'<line x1="{sx + 6}" y1="{cy + 5}" x2="{sx + 6}" y2="{cy + 20}" stroke="{t["accent"]}" stroke-opacity=".45"/>'
    assert content_bottom < H - 52, (p["slug"], lang, content_bottom)
    alt = f'{title}: {p["problem"][lang]} {p["edge"][lang]}'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" font-family="{SANS}">
<title>{esc(alt)}</title>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>
<rect x="24" y="22" width="40" height="40" rx="9" fill="{t["accent"]}" fill-opacity="{t["chip_bg_op"]}" stroke="{t["accent"]}" stroke-opacity=".4"/>
{icon(p["icon"], 34, 32, 20, t["accent"])}
<text x="76" y="37" font-size="11.5" font-weight="600" letter-spacing="1.4" fill="{t["muted"]}">{esc(p["kicker"][lang])}</text>
<text x="76" y="60" font-size="21" font-weight="700" fill="{t["text"]}">{esc(title)}</text>
<line x1="24" y1="84" x2="{W - 24}" y2="84" stroke="{t["border"]}"/>
{status}
{body}{side}
{chips(p["tech"], 24, H - 40, t, W - 150)}
{link_svg}
</svg>'''


INLINE_ICONS = ["folder-kanban", "chart-no-axes-combined", "workflow", "wrench", "graduation-cap",
                "scan-search", "refresh-cw", "shield-check", "flask-conical", "gauge", "feather",
                "book-open"]
INLINE_COLOR = "#2da44e"  # legível nos temas claro e escuro


def inline_icons() -> None:
    d = OUT / "icons"
    d.mkdir(exist_ok=True)
    for old in d.glob("*.svg"):
        old.unlink()
    for name in INLINE_ICONS:
        raw = (LUCIDE / f"{name}.svg").read_text()
        raw = re.sub(r"<!--.*?-->\s*", "", raw, flags=re.S).replace("currentColor", INLINE_COLOR)
        (d / f"{name}.svg").write_text(raw, encoding="utf-8")


def main() -> None:
    global LUCIDE
    ap = argparse.ArgumentParser()
    ap.add_argument("--lucide", required=True, type=Path)
    LUCIDE = ap.parse_args().lucide
    OUT.mkdir(exist_ok=True)
    inline_icons()
    for lang in ("pt", "en"):
        for theme in THEMES:
            (OUT / f"header-{lang}-{theme}.svg").write_text(header(lang, theme), encoding="utf-8")
            (OUT / f"header-compact-{lang}-{theme}.svg").write_text(header_compact(lang, theme), encoding="utf-8")
            small_h = max(needed_height(p, l) for p in PROJECTS if not p.get("wide") for l in ("pt", "en"))
            for p in PROJECTS:
                h = max(needed_height(p, l) for l in ("pt", "en")) if p.get("wide") else small_h
                (OUT / f"card-{p['slug']}-{lang}-{theme}.svg").write_text(card(p, lang, theme, h), encoding="utf-8")
                if p.get("wide"):  # versão compacta para telas estreitas
                    compact = {**p, "wide": False}
                    (OUT / f"card-{p['slug']}-compact-{lang}-{theme}.svg").write_text(
                        card(compact, lang, theme, max(needed_height(compact, l) for l in ("pt", "en"))), encoding="utf-8")
    print("ok")


if __name__ == "__main__":
    main()
