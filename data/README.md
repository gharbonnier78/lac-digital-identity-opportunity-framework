# Data package

The data folder contains a preliminary, human-readable research snapshot. It is
intended to make the assumptions behind the paper inspectable before a full
reproducible merge of the source databases is released.

## Files

### `country_snapshot.csv`

One row for each of 33 sovereign Latin American and Caribbean states. It records:

- preliminary maturity archetype;
- research/commercial priority tier;
- principal missing stack;
- evidence confidence;
- short analytical rationale.

The archetype distribution is frozen for v0.1.0 at:

- 19 Nascent;
- 7 Technology-focused;
- 2 Regulation-driven;
- 5 Leader.

### `adoption_metrics_excerpt.csv`

Nine-country excerpt used to motivate the adoption-gap discussion. Values are
latest comparable non-missing public values used in the preliminary regional
report. They are not guaranteed to share the same reference year.

### `maturity_coordinates.csv`

Illustrative coordinates for Figure 3. They make the figure transparent and
editable, but they are not yet outputs from a fully automated scoring pipeline.

### `opportunity_scores.csv`

Illustrative feasibility and opportunity-pressure coordinates for Figure 5.
These are analytical estimates, not commercial forecasts.

### `source_registry.csv`

Registry of the main official, multilateral, research, industry, and working-paper
sources, including their default evidence class and intended analytical use.

### `field_dictionary.csv`

Definitions and permitted values for the most important fields.

## Planned v0.2 data pipeline

The next release should:

1. download a frozen UCL DPI Map snapshot;
2. download World Bank ID4D/Data360 series with metadata;
3. normalize observation year and denominator differences;
4. add OECD/IDB digital-government variables;
5. code idLAC participation and demonstrated cross-border services;
6. compute structural, adoption, trust, and interoperability sub-indices;
7. run clustering robustness tests;
8. publish a change log for every expert override.
