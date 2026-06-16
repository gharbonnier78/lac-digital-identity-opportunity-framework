#!/usr/bin/env python3
"""Validate the committed research snapshot.

The checks are intentionally conservative: schema completeness, uniqueness,
allowed categorical values, score ranges, and expected regional coverage.
"""
from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def require_columns(df: pd.DataFrame, required: set[str], name: str) -> None:
    missing = required - set(df.columns)
    if missing:
        fail(f"{name}: missing columns {sorted(missing)}")


def check_range(series: pd.Series, low: float, high: float, name: str) -> None:
    numeric = pd.to_numeric(series, errors="coerce")
    bad = numeric.notna() & ~numeric.between(low, high)
    if bad.any():
        fail(f"{name}: values outside [{low}, {high}]: {series[bad].tolist()}")


def main() -> None:
    countries = pd.read_csv(DATA / "country_snapshot.csv")
    require_columns(
        countries,
        {
            "country", "iso3", "subregion", "preliminary_archetype",
            "research_priority", "principal_missing_stack",
            "evidence_confidence", "analytical_rationale",
        },
        "country_snapshot.csv",
    )
    if len(countries) != 33:
        fail(f"country_snapshot.csv: expected 33 sovereign states, found {len(countries)}")
    if countries["country"].duplicated().any():
        fail("country_snapshot.csv: duplicate country names")
    if countries["iso3"].duplicated().any():
        fail("country_snapshot.csv: duplicate ISO3 codes")
    allowed_arch = {"Nascent", "Technology-focused", "Regulation-driven", "Leader"}
    unknown_arch = set(countries["preliminary_archetype"]) - allowed_arch
    if unknown_arch:
        fail(f"country_snapshot.csv: unknown archetypes {sorted(unknown_arch)}")
    allowed_conf = {"High", "Medium", "Low"}
    unknown_conf = set(countries["evidence_confidence"]) - allowed_conf
    if unknown_conf:
        fail(f"country_snapshot.csv: unknown confidence values {sorted(unknown_conf)}")

    counts = countries["preliminary_archetype"].value_counts().to_dict()
    expected = {"Nascent": 19, "Technology-focused": 7, "Regulation-driven": 2, "Leader": 5}
    if counts != expected:
        fail(f"country_snapshot.csv: archetype counts {counts}, expected {expected}")

    adoption = pd.read_csv(DATA / "adoption_metrics_excerpt.csv")
    require_columns(
        adoption,
        {
            "country", "iso3", "foundational_id_pct", "online_digital_id_pct",
            "reported_online_use_pct", "remote_auth_available", "note",
        },
        "adoption_metrics_excerpt.csv",
    )
    for col in ["foundational_id_pct", "online_digital_id_pct", "reported_online_use_pct"]:
        check_range(adoption[col], 0, 100, f"adoption_metrics_excerpt.csv/{col}")

    maturity = pd.read_csv(DATA / "maturity_coordinates.csv")
    require_columns(
        maturity,
        {"market", "technology_axis_0_100", "governance_axis_0_100", "bubble_size_illustrative", "archetype"},
        "maturity_coordinates.csv",
    )
    check_range(maturity["technology_axis_0_100"], 0, 100, "maturity technology axis")
    check_range(maturity["governance_axis_0_100"], 0, 100, "maturity governance axis")

    opp = pd.read_csv(DATA / "opportunity_scores.csv")
    require_columns(
        opp,
        {"market", "feasibility_score_0_100", "opportunity_pressure_0_100", "bubble_size_illustrative", "archetype", "research_priority"},
        "opportunity_scores.csv",
    )
    check_range(opp["feasibility_score_0_100"], 0, 100, "opportunity feasibility")
    check_range(opp["opportunity_pressure_0_100"], 0, 100, "opportunity pressure")

    sources = pd.read_csv(DATA / "source_registry.csv")
    require_columns(
        sources,
        {"source_name", "analytical_role", "url_or_location", "source_class", "default_confidence", "usage_note"},
        "source_registry.csv",
    )
    if sources["source_name"].duplicated().any():
        fail("source_registry.csv: duplicate source names")

    print("Validation passed")
    print(f"  countries: {len(countries)}")
    print(f"  archetypes: {counts}")
    print(f"  adoption rows: {len(adoption)}")
    print(f"  opportunity rows: {len(opp)}")
    print(f"  registered sources: {len(sources)}")


if __name__ == "__main__":
    main()
