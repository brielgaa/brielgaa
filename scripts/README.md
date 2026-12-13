# Gerador do README do perfil

Os dois READMEs (`README.md` e `README.en.md`) e os 74 SVGs em `assets/` são gerados por `scripts/build.py`. **Não edite esses arquivos à mão**: altere o gerador e rode-o de novo.

## Uso

```bash
npm ci --prefix scripts          # baixa os ícones nas versões fixadas (simple-icons, lucide-static)
python3 scripts/build.py         # regenera assets/ e os dois READMEs
python3 scripts/build.py --check # só confere: falha se algo versionado diferir do que o gerador produz
```

Requisitos: Python 3.10+ (só biblioteca padrão) e Node/npm (apenas para baixar os ícones).
Rode o `--check` antes de cada commit. Ele também pode rodar em CI (GitHub Actions) com `npm ci --prefix scripts` seguido de `python scripts/build.py --check`.

## Onde mudar cada coisa (`scripts/build.py`)

| O que | Onde |
| --- | --- |
| Textos PT/EN (título, bio, botões, formação, "Também uso") | `TXT` |
| Stack do painel (7 itens) e grupos complementares | `CORE`, `TECH`, `extra_groups` em `TXT` |
| Projetos (descrição, destaques, status, links, chips, cor) | `PROJECTS` |
| Princípios de "Como trabalho" | `PRINCIPLES` |
| Cores dos temas e dos projetos | `BRAND`, `TH`, `PCOLOR` |
| Tamanhos de fonte dos cards (desktop / celular) | `FD`, `FM` |

Cada alteração gera automaticamente as quatro variantes de cada imagem: tema claro e escuro, desktop e celular (`*-compact-*`). Os textos alternativos também são gerados.

## Regras que o gerador garante

- As alturas dos cards são calculadas por linha e por idioma, então os cards lado a lado ficam sempre alinhados.
- As quebras de linha são balanceadas, sem palavra sozinha na última linha.
- Há `assert`s para textos que estourariam a largura. Se um texto novo não couber, o gerador falha em vez de produzir imagem cortada.
- Contraste mínimo WCAG de 4,5:1 nos textos pequenos. As cores atuais foram conferidas: botão principal `#2F62E0` com texto branco a 5,3:1.

## Restrições de renderização do GitHub

- Temas e celular funcionam via `<picture>` com `media="(prefers-color-scheme: dark)"` e `media="(max-width: 767px)"`.
- Links dentro de SVG não funcionam quando o SVG é exibido como imagem. Por isso, cada card ou botão inteiro é envolvido por um `<a>` no README.
- Os ícones são embutidos nos SVGs (Simple Icons, CC0; Lucide, ISC), sem imagens externas, fontes web ou scripts.

## Métricas

Só entram métricas verificáveis em fontes públicas:

| Métrica | Fonte |
| --- | --- |
| 376 testes e benchmark de 21,8 s para 1,3 s do GeoFusion | Repositório `brielgaa/geofusion` (`docs/operational-performance.md`) |
| 82 testes do Prumexa | Estudo de caso no portfólio |

Ao mudar um número, atualize a fonte antes.
