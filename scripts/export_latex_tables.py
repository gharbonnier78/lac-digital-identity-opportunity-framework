#!/usr/bin/env python3
"""Export committed CSV snapshots to LaTeX tables used by the manuscript."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "paper" / "generated"
OUT.mkdir(parents=True, exist_ok=True)


def esc(value: object) -> str:
    if pd.isna(value):
        return "--"
    text = str(value)
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def country_table() -> None:
    df = pd.read_csv(DATA / "country_snapshot.csv")
    lines = [
        r"\begin{longtable}{p{0.17\linewidth}p{0.15\linewidth}p{0.12\linewidth}p{0.44\linewidth}}",
        r"\caption{Preliminary country archetypes and principal missing stack. The table is a research snapshot, not an official ranking or procurement forecast.}\label{tab:country-snapshot}\\",
        r"\toprule",
        r"Country & Archetype & Priority & Principal missing stack \\",
        r"\midrule",
        r"\endfirsthead",
        r"\toprule",
        r"Country & Archetype & Priority & Principal missing stack \\",
        r"\midrule",
        r"\endhead",
    ]
    for _, row in df.iterrows():
        lines.append(
            f"{esc(row.country)} & {esc(row.preliminary_archetype)} & {esc(row.research_priority)} & {esc(row.principal_missing_stack)} \\\\"
        )
    lines += [r"\bottomrule", r"\end{longtable}"]
    (OUT / "country_snapshot_table.tex").write_text("\n".join(lines), encoding="utf-8")


def adoption_table() -> None:
    df = pd.read_csv(DATA / "adoption_metrics_excerpt.csv")
    lines = [
        r"\begin{table}[htbp]",
        r"\centering",
        r"\small",
        r"\caption{Adoption indicators used in the preliminary heatmap. Values are the latest comparable non-missing public observations used in the source report and may refer to different observation years.}",
        r"\label{tab:adoption-excerpt}",
        r"\begin{tabular}{lrrrr}",
        r"\toprule",
        r"Country & Foundational ID & Online e-ID & Reported use & Remote auth \\",
        r"\midrule",
    ]
    for _, row in df.iterrows():
        use = "--" if pd.isna(row.reported_online_use_pct) else f"{row.reported_online_use_pct:.1f}"
        lines.append(
            f"{esc(row.country)} & {row.foundational_id_pct:.1f} & {row.online_digital_id_pct:.1f} & {use} & {esc(row.remote_auth_available)} \\\\"
        )
    lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    (OUT / "adoption_excerpt_table.tex").write_text("\n".join(lines), encoding="utf-8")


def source_table() -> None:
    df = pd.read_csv(DATA / "source_registry.csv")
    df = df.iloc[:11]
    lines = [
        r"\begin{longtable}{p{0.25\linewidth}p{0.25\linewidth}p{0.15\linewidth}p{0.24\linewidth}}",
        r"\caption{Core public data and institutional sources.}\label{tab:source-registry}\\",
        r"\toprule",
        r"Source & Analytical role & Class & Default confidence \\",
        r"\midrule",
        r"\endfirsthead",
        r"\toprule",
        r"Source & Analytical role & Class & Default confidence \\",
        r"\midrule",
        r"\endhead",
    ]
    for _, row in df.iterrows():
        lines.append(
            f"{esc(row.source_name)} & {esc(row.analytical_role)} & {esc(row.source_class)} & {esc(row.default_confidence)} \\\\"
        )
    lines += [r"\bottomrule", r"\end{longtable}"]
    (OUT / "source_registry_table.tex").write_text("\n".join(lines), encoding="utf-8")


def archetype_counts() -> None:
    df = pd.read_csv(DATA / "country_snapshot.csv")
    c = df["preliminary_archetype"].value_counts()
    text = (
        f"Nascent: {int(c.get('Nascent', 0))}; "
        f"Technology-focused: {int(c.get('Technology-focused', 0))}; "
        f"Regulation-driven: {int(c.get('Regulation-driven', 0))}; "
        f"Leader: {int(c.get('Leader', 0))}."
    )
    (OUT / "archetype_counts.tex").write_text(esc(text), encoding="utf-8")


if __name__ == "__main__":
    country_table()
    adoption_table()
    source_table()
    archetype_counts()
    print(f"Generated LaTeX tables in {OUT}")
