"""Week 13 Class 5 independent assessment. Finish TODOs without copying solutions.

Sample:
python code/assessment_starter.py --input data/synthetic_well_daily.csv --output-dir outputs
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

REQUIRED = {"date", "well_id", "oil_rate_bpd", "pressure_psi", "downtime_hours"}


def load_and_clean(input_file: Path) -> pd.DataFrame:
    """Return a clean, chronologically sorted DataFrame; preserve missing pressures."""
  # TODO 1: pd.read_csv(input_file). Use clear error for missing file.
    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    df = pd.read_csv(input_file)

    # TODO 2: detect missing REQUIRED columns; raise ValueError identifying them.
    missing_cols = REQUIRED - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing required columns: {sorted(missing_cols)}")

    # TODO 3: convert 'date' to datetime; reject invalid dates.
    df["date"] = pd.to_datetime(df["date"], errors="raise")

    # TODO 4: convert three numeric measurement columns using pd.to_numeric.
    numeric_cols = ["oil_rate_bpd", "pressure_psi", "downtime_hours"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # TODO 5: handle missing pressure values honestly; validate oil rate and downtime.
    if (df["oil_rate_bpd"] < 0).any():
        raise ValueError("oil_rate_bpd cannot be negative")

    if (df["downtime_hours"] < 0).any():
        raise ValueError("downtime_hours cannot be negative")



    # TODO 6: sort by date and well_id, returning a new DataFrame.
    df = df.sort_values(["date", "well_id"]).reset_index(drop=True)

    return df


def make_dashboard(df: pd.DataFrame, output_dir: Path) -> tuple[Path, Path]:
    """Create and save a 2x2 chart to PNG and PDF; return both paths."""

    # TODO 7: create output directory and 2x2 subplots.
    output_dir.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # TODO 8: plot oil_rate_bpd trend by well (time series).
    sns.lineplot(
        data=df,
        x="date",
        y="oil_rate_bpd",
        hue="well_id",
        marker="o",
        ax=axes[0, 0]
    )
    axes[0, 0].set_title("Oil Rate Trend")
    axes[0, 0].set_ylabel("Oil Rate (bpd)")
    axes[0, 0].set_xlabel("Date")

    # TODO 9: plot pressure_psi trend by well on log y-axis (ignore NaN readings).
    pressure_df = df.dropna(subset=["pressure_psi"])
    sns.lineplot(
        data=pressure_df,
        x="date",
        y="pressure_psi",
        hue="well_id",
        marker="o",
        ax=axes[0, 1],
        legend=False
    )
    axes[0, 1].set_yscale("log")
    axes[0, 1].set_title("Pressure Trend")
    axes[0, 1].set_ylabel("Pressure (psi)")
    axes[0, 1].set_xlabel("Date")

    # TODO 10: chart downtime sum per well, with readable units.
    downtime = (
        df.groupby("well_id")["downtime_hours"]
        .sum()
        .reset_index()
    )

    sns.barplot(
        data=downtime,
        x="well_id",
        y="downtime_hours",
        ax=axes[1, 0]
    )
    axes[1, 0].set_title("Total Downtime by Well")
    axes[1, 0].set_ylabel("Downtime (hours)")
    axes[1, 0].set_xlabel("Well")

    # TODO 11: heatmap of 3-column numeric correlation matrix.
    corr = df[
        ["oil_rate_bpd", "pressure_psi", "downtime_hours"]
    ].corr(numeric_only=True)

    sns.heatmap(
        corr,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        ax=axes[1, 1]
    )
    axes[1, 1].set_title("Numeric Correlations")

    # TODO 12: add titles, axis units, date labels and SYNTHETIC heading.
    fig.suptitle(
        "SYNTHETIC Well Health Dashboard",
        fontsize=16,
        fontweight="bold"
    )

    plt.tight_layout(rect=[0, 0, 1, 0.96])

    # TODO 13: save well_health_dashboard.png/.pdf and close figure.
    png_file = output_dir / "well_health_dashboard.png"
    pdf_file = output_dir / "well_health_dashboard.pdf"

    fig.savefig(png_file, dpi=300, bbox_inches="tight")
    fig.savefig(pdf_file, bbox_inches="tight")

    plt.close(fig)

    return png_file, pdf_file
  

def main() -> None:
    parser = argparse.ArgumentParser(description="Synthetic well operations dashboard")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    df = load_and_clean(args.input)
    files = make_dashboard(df, args.output_dir)
    print("Saved:", *files)


if __name__ == "__main__":
    main()
