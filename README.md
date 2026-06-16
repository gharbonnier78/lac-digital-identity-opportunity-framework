# LAC Digital Identity Opportunity Framework

**ArXiv-style working paper and reproducible research package mapping digital identity maturity, citizen-centered government-service gaps, idLAC interoperability, and commercial opportunities across 33 Latin American and Caribbean countries.**

[![Paper](https://img.shields.io/badge/paper-PDF-blue)](dist/lac-digital-identity-opportunity-framework-v0.1.0.pdf)
[![Version](https://img.shields.io/badge/version-v0.1.0-green)](CHANGELOG.md)
[![Docs license](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey)](LICENSE-DOCS)
[![Code license](https://img.shields.io/badge/code-MIT-lightgrey)](LICENSE)

## Purpose

Latin America and the Caribbean generally have stronger foundational identity assets than their online service experience suggests. The research question is therefore not only whether a country has a civil registry, national credential, biometric system, or government portal. It is whether those assets have become **trusted, interoperable, citizen-centered digital public infrastructure**.

This repository provides:

- a full arXiv-style working paper;
- nine publication-ready figures in PDF, SVG, and PNG;
- a preliminary 33-country maturity and opportunity snapshot;
- adoption and opportunity-score excerpts used by the figures;
- a traceable registry of official database sources;
- scripts for validation and LaTeX table generation;
- a reproducible LaTeX build and GitHub Actions workflow.

## Central proposition

> The strongest opportunity is often not where identity is absent, but where foundational identity assets already exist and the missing stack is orchestration: reusable authentication, consent and data governance, citizen redress, relying-party integration, service redesign, observability, and cross-border interoperability.

## Repository structure

```text
.
├── paper/                    # LaTeX manuscript, sections, bibliography, generated tables
├── figures/
│   ├── pdf/                  # Publication figures used by LaTeX
│   ├── svg/                  # Editable vector sources
│   └── png/                  # Web and presentation exports
├── data/                     # Preliminary country, adoption, source, and score datasets
├── scripts/                  # Validation, table export, and figure-format utilities
├── docs/                     # Methodology, evidence protocol, figure catalog, roadmap
├── dist/                     # Compiled paper and figure review PDF
├── third_party/              # Referencing and redistribution policy
└── .github/workflows/        # Automated paper build
```

## Quick start

### Build with Docker-free local tools

Requirements: Python 3.10+, `pandas`, `latexmk`, and a reasonably complete TeX Live distribution.

```bash
python -m pip install -r requirements.txt
make validate
make paper
```

The paper is written to:

```text
dist/lac-digital-identity-opportunity-framework-v0.1.0.pdf
```

### Rebuild generated tables

```bash
python scripts/export_latex_tables.py
```

### Validate the research snapshot

```bash
python scripts/validate_data.py
```

## Figures

1. Identity assets to digital public infrastructure
2. Five-layer digital identity architecture
3. LAC maturity archetypes: technology vs governance
4. Adoption-gap heatmap
5. Commercial opportunity matrix
6. idLAC interoperability network
7. Citizen-centered life-event journey
8. Full-system commercial stack
9. Evidence-quality pyramid

See [`docs/figure_catalog.md`](docs/figure_catalog.md) for captions, interpretation, and caveats.

## Data caveat

The committed CSV files are a **preliminary analytical snapshot**, not an official country ranking, procurement forecast, or legal opinion. In particular:

- archetypes require revalidation against the exact UCL DPI Map snapshot;
- adoption values are the latest comparable non-missing values used in the preliminary report, not necessarily same-year observations;
- Figure 3 coordinates and Figure 5 opportunity scores are transparent analytical estimates for research design;
- country opportunity tiers combine need and actionability and are not revenue forecasts;
- supplier statements are treated as leads unless confirmed through government, procurement, standards, or multilateral evidence.

## Primary database sources

- UCL IIPP Digital Public Infrastructure Map
- World Bank ID4D Global Dataset and Data360
- World Bank Global Findex
- OECD/IDB Digital Government Index for LAC
- IDB project RG-T4698 on digital ID and civil registries
- OAS / Red GEALC / idLAC regional interoperability sources
- official national identity and digital-government portals

The complete source registry is in [`data/source_registry.csv`](data/source_registry.csv).

## Suggested GitHub metadata

**Repository name**

```text
lac-digital-identity-opportunity-framework
```

**Short description**

```text
ArXiv-style paper and reproducible dataset mapping digital identity maturity, citizen-service gaps, idLAC interoperability, and full-stack opportunities across 33 LAC countries.
```

## Independence and trademarks

This is an independent research package. It is not an official publication of IN Groupe, IDEMIA, the Biometrics Institute, UCL, the World Bank, the IDB, the OAS, Red GEALC, or any government. Product names and trademarks remain the property of their respective owners.

## Citation

Use the metadata in [`CITATION.cff`](CITATION.cff), or cite:

> Harbonnier, G. (2026). *From Identity Assets to Digital Public Infrastructure: A Maturity and Market-Opportunity Framework for Digital Identity in Latin America and the Caribbean*. Working paper, version 0.1.0.

## License

- Code: [MIT](LICENSE)
- Original paper, figures, and documentation: [CC BY 4.0](LICENSE-DOCS)
- Third-party publications and datasets retain their own terms; see [`third_party/README.md`](third_party/README.md).
