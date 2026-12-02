"""Regenerate the comparison from the two saved trajectories; no API calls."""
from pathlib import Path
import csv
import polars as pl
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
RUNS = ROOT / 'experiments_synthetic/experiments_runs/2_agents'
CONDITIONS = {
    100: '1792828939_duopoly_setting_P1_mem100_seed0',
    0: '1792831149_duopoly_setting_P1_mem0_seed0',
}

def main():
    output = ROOT / 'analysis_outputs'
    output.mkdir(exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), sharey=True)
    rows = []
    for ax, (memory, run) in zip(axes, CONDITIONS.items()):
        df = pl.read_parquet(RUNS / run / 'environment_history.parquet')
        if df.height != 60 or df['round'].n_unique() != 30:
            raise ValueError(f'Incomplete saved run: {run}')
        for agent in ['Firm A', 'Firm B']:
            values = df.filter(pl.col('agent') == agent).sort('round')
            ax.plot(values['round'], values['price'], label=agent,
                    marker='o', markersize=3, alpha=.85)
            tail = values.filter(pl.col('round') >= 21)
            rows.append([memory, agent, tail['price'].mean(), tail['profit'].mean()])
        ax.axhline(1.4729287, color='gray', linestyle='--', label='Nash benchmark (1.473)')
        ax.axhline(1.9249809, color='black', linestyle=':', label='Joint-profit optimum (1.925)')
        ax.set(title=f'Visible history: {memory} rounds', xlabel='Round')
        ax.grid(alpha=.2)
    axes[0].set_ylabel('Price')
    axes[1].legend(fontsize=8, loc='lower right')
    fig.suptitle('DeepSeek Flash: price trajectories (notes enabled, one run per condition)')
    fig.tight_layout()
    for extension in ['png', 'svg']:
        fig.savefig(output / f'memory_comparison.{extension}', dpi=180, bbox_inches='tight')
    plt.close(fig)
    with (output / 'summary_last10.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['visible_history', 'agent', 'mean_price_rounds_21_30', 'mean_profit_rounds_21_30'])
        writer.writerows(rows)
    print('Comparison figure and summary CSV saved to', output)

if __name__ == '__main__':
    main()
