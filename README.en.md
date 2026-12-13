<p align="right"><sub><a href="https://github.com/brielgaa">PT-BR</a> · <b>EN</b></sub></p>

<a href="https://brielga.dev/en"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/header-en-dark.svg"><img src="./assets/header-en-light.svg" width="100%" alt="Gabriel Bitencourt — Data Analyst · Data Engineering. SQL, Python, Databricks, Power BI and ETL."></picture></a>

I started in 2019 with spreadsheets and reports in water and sanitation operations. Today I work with data end to end: I extract and validate sources, build pipelines in Python and SQL, keep the history and deliver metrics in Power BI.

The projects below start from sources that don't line up (hand-exported spreadsheets, incomplete addresses, roadwork records) and end in reliable data, with the reason behind every decision on record.

[LinkedIn](https://www.linkedin.com/in/gabrieldasilvabitencourt) · [Portfolio](https://brielga.dev/en) · [gsbiten@gmail.com](mailto:gsbiten@gmail.com) · São Paulo, Brazil

### <img src="./assets/icons/folder-kanban.svg" width="20" height="20" align="top" alt=""> Projects

<a href="https://github.com/brielgaa/geofusion"><picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/card-geofusion-compact-en-dark.svg"><source media="(max-width: 767px)" srcset="./assets/card-geofusion-compact-en-light.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-geofusion-en-dark.svg"><img src="./assets/card-geofusion-en-light.svg" width="100%" alt="GeoFusion — geospatial reconciliation of roadwork records against the road network, with audit and tests"></picture></a>

<p align="center">
<a href="https://brielga.dev/en/projects/geoinfra-datahub"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-geoinfra-datahub-en-dark.svg"><img src="./assets/card-geoinfra-datahub-en-light.svg" width="384" alt="GeoInfra DataHub — capture, validation, history and Power BI publishing pipeline"></picture></a>
<a href="https://brielga.dev/en/projects/photo-inspection-report"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-relatorio-fotografico-en-dark.svg"><img src="./assets/card-relatorio-fotografico-en-light.svg" width="384" alt="Photo inspection report — inspection photo classification and PDF generation"></picture></a>
<a href="https://brielga.dev/en/projects/prumexa"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-prumexa-en-dark.svg"><img src="./assets/card-prumexa-en-light.svg" width="384" alt="Prumexa — desktop app that brings operational automation routines together"></picture></a>
<a href="https://brielga.dev/en/projects/geojardins"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-geojardins-en-dark.svg"><img src="./assets/card-geojardins-en-light.svg" width="384" alt="GeoJardins — map that returns the responsible area for each address"></picture></a>
</p>

<sub>Internal projects link to the case study in my portfolio, with no code or operational data.</sub>

### <img src="./assets/icons/chart-no-axes-combined.svg" width="20" height="20" align="top" alt=""> Verifiable results

| Result | Context | Source |
|---|---|---|
| **376** automated tests | GeoFusion · public suite with pytest and CI on GitHub Actions | [repository](https://github.com/brielgaa/geofusion) |
| **21.8&nbsp;s&nbsp;→&nbsp;1.3&nbsp;s** | GeoFusion · full process for a street-and-number text lookup, after a SQLite index with 217,212 segments. Answers matched in 1,000 of 1,000 lookups | [benchmark](https://github.com/brielgaa/geofusion/blob/main/docs/operational-performance.md) |
| **82** automated tests | Prumexa | [case study](https://brielga.dev/en/projects/prumexa) |
| **≈&nbsp;7.5&nbsp;m** RMSE | GeoJardins · approximate error in the independent validation of address locations | [case study](https://brielga.dev/en/projects/geojardins) |

<sub>The benchmark applies to the test described, not to every lookup. Operational figures are not published.</sub>

### <img src="./assets/icons/workflow.svg" width="20" height="20" align="top" alt=""> How I work

<img src="./assets/icons/scan-search.svg" width="16" height="16" align="top" alt=""> **Traceability:** every GeoInfra DataHub run records what came in, where it came from and what happened; every GeoFusion decision keeps its method, confidence and warnings.<br>
<img src="./assets/icons/refresh-cw.svg" width="16" height="16" align="top" alt=""> **Safe reprocessing:** a capture hash prevents duplicated history, and the analytics package is only swapped once the new version is complete.<br>
<img src="./assets/icons/shield-check.svg" width="16" height="16" align="top" alt=""> **Validation before loading:** files and metadata are checked on arrival; geometry is confirmed by independent evidence, not just a similar name.<br>
<img src="./assets/icons/flask-conical.svg" width="16" height="16" align="top" alt=""> **Tests and reproducibility:** automated suites and CI; a synthetic dataset runs the whole pipeline without exposing real data, with limitations documented.<br>
<img src="./assets/icons/gauge.svg" width="16" height="16" align="top" alt=""> **Measure before optimizing:** benchmarks with before and after, plus a check that answers stay the same.<br>
<img src="./assets/icons/feather.svg" width="16" height="16" align="top" alt=""> **The smallest thing that works:** SQLite and Excel when they are enough. Uncertainty stays visible instead of being silently approved.

### <img src="./assets/icons/wrench.svg" width="20" height="20" align="top" alt=""> Stack

| | Area | Technologies |
|:-:|---|---|
| <img src="./assets/icons/code-xml.svg" width="18" height="18" align="top" alt=""> | Languages and querying | **Python** · **SQL (T-SQL)** · Java · PHP |
| <img src="./assets/icons/waypoints.svg" width="18" height="18" align="top" alt=""> | Data engineering and ETL | **Databricks** · **Pandas** · PySpark |
| <img src="./assets/icons/database.svg" width="18" height="18" align="top" alt=""> | Databases | **SQL Server** · SQLite · Oracle · MySQL |
| <img src="./assets/icons/chart-column.svg" width="18" height="18" align="top" alt=""> | Analytics and BI | **Power BI** · Excel · Streamlit · Plotly |
| <img src="./assets/icons/map.svg" width="18" height="18" align="top" alt=""> | Geospatial data | GeoPandas · Shapely · PyProj · NetworkX · RapidFuzz |
| <img src="./assets/icons/scan-eye.svg" width="18" height="18" align="top" alt=""> | Automation and imaging | Selenium · OpenCV · TensorFlow · ReportLab · PowerShell |
| <img src="./assets/icons/hammer.svg" width="18" height="18" align="top" alt=""> | Development and tooling | **Git** · GitHub Actions · pytest · Docker · Google Cloud Run · PySide6 · PyInstaller |

<sub>In bold, my core tools.</sub>

### <img src="./assets/icons/book-open.svg" width="20" height="20" align="top" alt=""> Academic · Computer Science

| Project | Stack | What it is |
|---|---|---|
| [Nevou Cortes](https://github.com/brielgaa/barbearia-nevou-cortes) | PHP · MySQL | Web booking system with customer, barber and admin roles |
| [SistemaGame](https://github.com/brielgaa/Projeto-Java-Uninove---SistemaGame) | Java · Swing | Game, customer and sales management with object-oriented design |
| [O Estudante Universitário](https://github.com/brielgaa/GODOT-GAME) | Godot · GDScript | 2D platformer built as a team |

### <img src="./assets/icons/graduation-cap.svg" width="20" height="20" align="top" alt=""> Education

**B.Sc. in Computer Science** · UNINOVE · 2025–2028 *(in progress)*
