"""Practice A: inspect, modify and run a complete multi-batch retail dashboard."""
import argparse
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

REQUIRED = {'date','branch','visits','orders','revenue_usd'}

def load_batches(input_dir: Path) -> pd.DataFrame:
    paths = sorted(input_dir.glob('*.csv'))
    if not paths:
        raise FileNotFoundError(f'No CSV files found in {input_dir}')
    frame = pd.concat((pd.read_csv(p) for p in paths), ignore_index=True)
    missing = REQUIRED - set(frame.columns)
    if missing:
        raise ValueError(f'Missing required columns: {sorted(missing)}')
    frame['date'] = pd.to_datetime(frame['date'], errors='raise')
    for col in ('visits','orders','revenue_usd'):
        frame[col] = pd.to_numeric(frame[col], errors='raise')
    if frame.duplicated(['date','branch']).any():
        raise ValueError('Duplicate daily branch records')
    return frame.sort_values(['date','branch']).reset_index(drop=True)

def make_dashboard(df: pd.DataFrame, output_dir: Path):
    output_dir.mkdir(parents=True,exist_ok=True)
    daily = df.groupby('date',as_index=False)[['revenue_usd','orders']].sum()
    by_branch = df.groupby('branch',as_index=False)['revenue_usd'].sum()
    fig, axes = plt.subplots(2, 2, figsize=(12, 8), layout='constrained')
    sns.lineplot(data=daily, x='date', y='revenue_usd', ax=axes[0,0], errorbar=None)
    median_revenue = daily['revenue_usd'].median()
    axes[0,0].axhline(
        median_revenue,
        color='red',
        linestyle='--',
        label=f'Median = {median_revenue:.2f}'
    ) 
    axes[0,0].legend()
    axes[0,0].set(title='Daily revenue', ylabel='Revenue (USD)', xlabel='Date')
    sns.barplot(data=by_branch, x='branch', y='revenue_usd', ax=axes[0,1], color='steelblue')
    axes[0,1].set(title='Revenue by branch', ylabel='Total revenue (USD)', xlabel='Branch')
    sns.scatterplot(data=df, x='visits', y='orders', hue='branch', ax=axes[1,0])
    axes[1,0].set(title='Visits vs orders', xlabel='Visits', ylabel='Orders')
    sns.heatmap(df[['visits','orders','revenue_usd']].corr(), vmin=-1, vmax=1, annot=True, fmt='.2f', ax=axes[1,1])
    axes[1,1].set_title('Correlation (descriptive only)')
    fig.suptitle( f"SYNTHETIC retail operations dashboard "
    f"({df.date.min().date()} to {df.date.max().date()})"
    )
    png=output_dir/'retail_dashboard.png';pdf=output_dir/'retail_dashboard.pdf'
    fig.savefig(png,dpi=180,bbox_inches='tight')
    fig.savefig(pdf,bbox_inches='tight')
    plt.close(fig)
    return png,pdf

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--input-dir',type=Path,required=True);parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args();data=load_batches(args.input_dir)
    print(f'Loaded {len(data)} records from {data.date.min().date()} to {data.date.max().date()}')
    print('Saved:',*[str(p) for p in make_dashboard(data,args.output_dir)])
if __name__=='__main__': main()
