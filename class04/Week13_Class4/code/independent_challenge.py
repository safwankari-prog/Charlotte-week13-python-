"""Practice C (25 min, independent).
No AI-generated answers, peer coding, or mentor code. Notes/docs allowed.
Complete save_daily_trend() ONLY; the supplied CLI helps test your function.
"""
from pathlib import Path
import argparse
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def save_daily_trend(df: pd.DataFrame, value_column: str, output_file: Path) -> Path:
    """Save one line chart showing DAILY SUM of value_column across all rows.

    Requirements:
    (1) Require nonempty df with columns 'date' and value_column; otherwise raise ValueError.
    (2) Parse dates and coerce numbers; reject invalid numeric values via ValueError.
    (3) Group by date, sum value_column, and sort dates ascending.
    (4) Draw a labelled time-series line plot with title and units in ylabel if known.
    (5) Create output parent directory, save PNG, close figure and return output_file.
    Do not mutate the caller's df. Do not use pre-written solutions.
    """
 
    if df.empty:
        raise ValueError("df must be nonempty")

    if "date" not in df.columns or value_column not in df.columns:
        raise ValueError("required columns missing")

    data = df.copy()

    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    if data["date"].isna().any():
        raise ValueError("invalid date values")

    data[value_column] = pd.to_numeric(data[value_column], errors="coerce")
    if data[value_column].isna().any():
        raise ValueError("invalid numeric values")

    daily = (
        data.groupby(data["date"].dt.date)[value_column]
        .sum()
        .sort_index()
    )

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(daily.index, daily.values, marker="o")

    ax.set_title(f"Daily {value_column.replace('_', ' ').title()}")
    ax.set_xlabel("Date")

    ylabel = value_column.replace("_", " ").title()
    if value_column.endswith("_usd"):
        ylabel += " (USD)"
    ax.set_ylabel(ylabel)

    fig.autofmt_xdate()

    output_file.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_file, format="png", bbox_inches="tight")
    plt.close(fig)

    return output_file


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--input-dir', type=Path, required=True)
    p.add_argument('--output-dir', type=Path, required=True)
    a = p.parse_args()
    files = sorted(a.input_dir.glob('*.csv'))
    if not files:
        raise FileNotFoundError('No CSV batches')
    df = pd.concat([pd.read_csv(file) for file in files], ignore_index=True)
    outfile = save_daily_trend(df, 'revenue_usd', a.output_dir / 'daily_revenue.png')
    print('Saved:', outfile)
if __name__ == '__main__':
    main()
