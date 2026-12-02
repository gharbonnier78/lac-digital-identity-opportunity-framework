# Global DPI Observatory — research extension v0.2
The original LAC publication remains unchanged on main. This research branch is a public-source extension at global scale, as of 2 December 2026.

- [Part II manuscript](part-ii.md): research questions, detailed démarche, sources, actor cases, competitive metrics, strategic hypotheses and work packages.
- [Evidence and normalized data contract](docs/data-contract.md): source-specific caveats, temporal entity relationships and acceptance gates.
- [Source register](data/source-register.csv)
- [Competitive seed](data/competitive-seed.csv): selected evidence records, not comprehensive supplier footprints.
- [Candidate extraction script](scripts/extract_procurement_candidates.py): local CSV input, explicit column mapping, SHA-256 manifest, no automatic award attribution.

## Diagrams
![Research pipeline](figures/research-pipeline.svg)

![Industrial knowledge graph](figures/industrial-graph.svg)

![Value migration](figures/value-migration.svg)

## Build
From this directory, with Pandoc, a LaTeX engine (e.g. XeLaTeX), and rsvg-convert installed:
```sh
pandoc part-ii.md --pdf-engine=xelatex -V geometry:margin=22mm -o part-ii.pdf
```
The rendered local report delivered in the conversation includes additional layout and Part I map imagery; the command generates a source-derived manuscript PDF, not a byte-identical copy.

## Procurement candidate extraction
Download the official dataset from its source page and retain the original schema. Example:
```sh
python scripts/extract_procurement_candidates.py raw.csv candidates.csv --description-column "Contract Description" --source-url https://financesone.worldbank.org/d/DS00005 --snapshot 2026-12-02
```
Inspect exact column names first. The script flags candidates only; false negatives, false positives, JV attribution, currency and ownership must be reviewed. Do not publish claims of global market share.

## State
Part I structural baseline: 212 entries, 43 all three qualifying pillars, 58 two, 46 one, 65 none (UCL snapshot 2026-11-06). This is not integrated maturity. Part II: method, evidence sample and diagrams committed; bulk procurement ingestion, coverage-adjusted competition measures, complete country dossiers and independent review remain open. No confidential records or proprietary materials.
