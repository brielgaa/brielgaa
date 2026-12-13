<p align="right"><sub><b>PT-BR</b> · <a href="https://github.com/brielgaa/brielgaa/blob/main/README.en.md">EN</a></sub></p>

<a href="https://brielga.dev"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/header-pt-dark.svg"><img src="./assets/header-pt-light.svg" width="100%" alt="Gabriel Bitencourt — Analista de Dados · Engenharia de Dados. SQL, Python, Databricks, Power BI e ETL."></picture></a>

Comecei em 2019 com planilhas e relatórios em operações de saneamento. Hoje trabalho com dados de ponta a ponta: extraio e valido as fontes, construo pipelines em Python e SQL, mantenho o histórico e entrego indicadores em Power BI.

Os projetos abaixo partem de fontes que não combinam entre si (planilhas exportadas à mão, endereços incompletos, registros de obra) e terminam em dados confiáveis, com o motivo de cada decisão registrado.

[LinkedIn](https://www.linkedin.com/in/gabrieldasilvabitencourt) · [Portfólio](https://brielga.dev) · [gsbiten@gmail.com](mailto:gsbiten@gmail.com) · São Paulo, Brasil

### <img src="./assets/icons/folder-kanban.svg" width="20" height="20" align="top" alt=""> Projetos

<a href="https://github.com/brielgaa/geofusion"><picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/card-geofusion-compact-pt-dark.svg"><source media="(max-width: 767px)" srcset="./assets/card-geofusion-compact-pt-light.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/card-geofusion-pt-dark.svg"><img src="./assets/card-geofusion-pt-light.svg" width="100%" alt="GeoFusion — conciliação geoespacial de registros de obra com a malha viária, com auditoria e testes"></picture></a>

<p align="center">
<a href="https://brielga.dev/projetos/geoinfra-datahub"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-geoinfra-datahub-pt-dark.svg"><img src="./assets/card-geoinfra-datahub-pt-light.svg" width="384" alt="GeoInfra DataHub — pipeline de captura, validação, histórico e publicação para Power BI"></picture></a>
<a href="https://brielga.dev/projetos/relatorio-fotografico"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-relatorio-fotografico-pt-dark.svg"><img src="./assets/card-relatorio-fotografico-pt-light.svg" width="384" alt="Relatório fotográfico — classificação de fotos de vistoria e geração de PDF"></picture></a>
<a href="https://brielga.dev/projetos/prumexa"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-prumexa-pt-dark.svg"><img src="./assets/card-prumexa-pt-light.svg" width="384" alt="Prumexa — aplicativo desktop que reúne rotinas de automação da operação"></picture></a>
<a href="https://brielga.dev/projetos/geojardins"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/card-geojardins-pt-dark.svg"><img src="./assets/card-geojardins-pt-light.svg" width="384" alt="GeoJardins — mapa que informa a área responsável por cada endereço"></picture></a>
</p>

<sub>Projetos de uso interno levam ao estudo de caso no portfólio, sem código nem dados da operação.</sub>

### <img src="./assets/icons/chart-no-axes-combined.svg" width="20" height="20" align="top" alt=""> Resultados verificáveis

| Resultado | Contexto | Fonte |
|---|---|---|
| **376** testes automatizados | GeoFusion · suíte pública com pytest e CI no GitHub Actions | [repositório](https://github.com/brielgaa/geofusion) |
| **21,8&nbsp;s&nbsp;→&nbsp;1,3&nbsp;s** | GeoFusion · processo completo de uma consulta textual de rua e número, após índice SQLite com 217.212 trechos. Respostas conferidas em 1.000 de 1.000 consultas | [benchmark](https://github.com/brielgaa/geofusion/blob/main/docs/operational-performance.md) |
| **82** testes automatizados | Prumexa | [estudo de caso](https://brielga.dev/projetos/prumexa) |
| **≈&nbsp;7,5&nbsp;m** de RMSE | GeoJardins · erro aproximado na validação independente da localização de endereços | [estudo de caso](https://brielga.dev/projetos/geojardins) |

<sub>O benchmark vale para o teste descrito, não para todas as consultas. Números operacionais não são publicados.</sub>

### <img src="./assets/icons/workflow.svg" width="20" height="20" align="top" alt=""> Como trabalho

<img src="./assets/icons/scan-search.svg" width="16" height="16" align="top" alt=""> **Rastreabilidade:** cada execução do GeoInfra DataHub registra o que entrou, de onde veio e qual foi o resultado; cada decisão do GeoFusion guarda método, confiança e alertas.<br>
<img src="./assets/icons/refresh-cw.svg" width="16" height="16" align="top" alt=""> **Reprocessamento seguro:** o hash da captura impede histórico duplicado, e o pacote analítico só é trocado quando a nova versão está completa.<br>
<img src="./assets/icons/shield-check.svg" width="16" height="16" align="top" alt=""> **Validação antes da carga:** arquivos e metadados são conferidos na entrada; geometria é confirmada por evidência independente, não só por nome parecido.<br>
<img src="./assets/icons/flask-conical.svg" width="16" height="16" align="top" alt=""> **Testes e reprodutibilidade:** suítes automatizadas e CI; uma base sintética roda o pipeline inteiro sem expor dados reais, com as limitações documentadas.<br>
<img src="./assets/icons/gauge.svg" width="16" height="16" align="top" alt=""> **Medir antes de otimizar:** benchmark com antes e depois e conferência de que as respostas continuam iguais.<br>
<img src="./assets/icons/feather.svg" width="16" height="16" align="top" alt=""> **O mínimo que resolve:** SQLite e Excel quando bastam. Quando há dúvida, ela fica visível em vez de ser aprovada em silêncio.

### <img src="./assets/icons/wrench.svg" width="20" height="20" align="top" alt=""> Stack

| | Área | Tecnologias |
|:-:|---|---|
| <img src="./assets/icons/code-xml.svg" width="18" height="18" align="top" alt=""> | Linguagens e consultas | **Python** · **SQL (T-SQL)** · Java · PHP |
| <img src="./assets/icons/waypoints.svg" width="18" height="18" align="top" alt=""> | Engenharia de dados e ETL | **Databricks** · **Pandas** · PySpark |
| <img src="./assets/icons/database.svg" width="18" height="18" align="top" alt=""> | Bancos de dados | **SQL Server** · SQLite · Oracle · MySQL |
| <img src="./assets/icons/chart-column.svg" width="18" height="18" align="top" alt=""> | Analytics e BI | **Power BI** · Excel · Streamlit · Plotly |
| <img src="./assets/icons/map.svg" width="18" height="18" align="top" alt=""> | Dados geoespaciais | GeoPandas · Shapely · PyProj · NetworkX · RapidFuzz |
| <img src="./assets/icons/scan-eye.svg" width="18" height="18" align="top" alt=""> | Automação e imagens | Selenium · OpenCV · TensorFlow · ReportLab · PowerShell |
| <img src="./assets/icons/hammer.svg" width="18" height="18" align="top" alt=""> | Desenvolvimento e ferramentas | **Git** · GitHub Actions · pytest · Docker · Google Cloud Run · PySide6 · PyInstaller |

<sub>Em negrito, as tecnologias principais.</sub>

### <img src="./assets/icons/book-open.svg" width="20" height="20" align="top" alt=""> Acadêmicos · Ciência da Computação

| Projeto | Stack | O que é |
|---|---|---|
| [Nevou Cortes](https://github.com/brielgaa/barbearia-nevou-cortes) | PHP · MySQL | Agendamento web com perfis de cliente, barbeiro e administrador |
| [SistemaGame](https://github.com/brielgaa/Projeto-Java-Uninove---SistemaGame) | Java · Swing | Gestão de jogos, clientes e vendas com orientação a objetos |
| [O Estudante Universitário](https://github.com/brielgaa/GODOT-GAME) | Godot · GDScript | Jogo de plataforma 2D feito em equipe |

### <img src="./assets/icons/graduation-cap.svg" width="20" height="20" align="top" alt=""> Formação

**Bacharelado em Ciência da Computação** · UNINOVE · 2025–2028 *(em andamento)*
