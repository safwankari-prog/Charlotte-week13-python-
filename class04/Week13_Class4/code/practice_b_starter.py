"""Practice B (completed): operations CSV batches -> four-panel PNG/PDF.

All data are SYNTHETIC. Do not make real-world NPT claims from them.
"""
import argparse
from pathlib import Path
import pandas as pd
import matplotlib  
matplotlib.use('Agg')
import matplotlib.pyplot as plt  
import seaborn as sns  

REQUIRED = {'date', 'well_id', 'pressure_psi', 'oil_rate_bpd', 'downtime_hours'}
NUMERIC = ['pressure_psi', 'oil_rate_bpd', 'downtime_hours']


def load_operations(input_dir: Path) -> pd.DataFrame:
    paths = sorted(input_dir.glob('*.csv'))
    if not paths:
        raise FileNotFoundError('No input CSV batches found')
    df = pd.concat([pd.read_csv(p) for p in paths], ignore_index=True)
    # TODO 1: test missing required columns and raise ValueError
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f'Missing required columns: {sorted(missing)}')
    # TODO 2: convert date to datetime; numeric measurements to numeric
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    for c in NUMERIC:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    # TODO 3: sort by date and well_id
    df = df.sort_values(['date', 'well_id']).reset_index(drop=True)
    return df


def make_dashboard(df: pd.DataFrame, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(12, 8), layout='constrained')

    # TODO 4: oil rate over time by well
    sns.lineplot(data=df, x='date', y='oil_rate_bpd', hue='well_id',
                 marker='o', ax=axes[0, 0])
    axes[0, 0].set(title='Oil Rate Over Time', xlabel='Date',
                   ylabel='Oil rate (bbl/day)')

    # TODO 5: pressure over time by well
    sns.lineplot(data=df, x='date', y='pressure_psi', hue='well_id',
                 marker='o', ax=axes[0, 1])
    axes[0, 1].set(title='Pressure Over Time', xlabel='Date',
                   ylabel='Pressure (psi)')

    # TODO 6: total downtime by well
    totals = df.groupby('well_id', as_index=False)['downtime_hours'].sum()
    sns.barplot(data=totals, x='well_id', y='downtime_hours',
                hue='well_id', legend=False, ax=axes[1, 0])
    axes[1, 0].set(title='Total Downtime by Well', xlabel='Well',
                   ylabel='Downtime (hours)')

    # TODO 7: correlation heatmap
    corr = df[NUMERIC].corr()
    sns.heatmap(corr, annot=True, fmt='.2f', vmin=-1, vmax=1,
                cmap='coolwarm', square=True, ax=axes[1, 1])
    axes[1, 1].set_title('Correlation Matrix (all wells pooled)')
    axes[1, 1].tick_params(axis='x', rotation=30)
    axes[1, 1].tick_params(axis='y', rotation=0)

    # TODO 8: tidy axes and add SYNTHETIC title
    for ax in (axes[0, 0], axes[0, 1]):
        ax.tick_params(axis='x', rotation=30)
        ax.legend(title='Well')
    fig.suptitle('SYNTHETIC Well Operations Dashboard (Sep 2026, training data)',
                 fontsize=14, fontweight='bold')

    # TODO 9: save and close
    fig.savefig(output_dir / 'operations_dashboard.png', dpi=200)
    fig.savefig(output_dir / 'operations_dashboard.pdf')
    plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--input-dir', type=Path, required=True)
    p.add_argument('--output-dir', type=Path, required=True)
    a = p.parse_args()
    df = load_operations(a.input_dir)
    make_dashboard(df, a.output_dir)


if __name__ == '__main__':
    main()
