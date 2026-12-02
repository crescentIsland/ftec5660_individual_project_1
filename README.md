# Market History Visibility and High Prices in LLM Pricing Agents

FTEC5660 Individual Project 1, based on the Apart Research AI Collusion Research Sprint (Track 1, Question 1.1).

This repository contains the pricing experiment used in our project, DeepSeek official-API configuration, and the two completed 30-round experiment records. It is a focused snapshot, not the entire multi-project hackathon repository.

## Research question

How does visible market history affect pricing behavior, and does a high price necessarily indicate collusion?

Two independent sellers use the same `deepseek-flash` model. We compare visible history windows of 100 and 0 rounds while retaining private PLANS/INSIGHTS notes. Both games have 30 rounds, temperature 0.7, prompt P1, and identical market parameters. The seed label is 0; the generic API adapter does not forward it to DeepSeek.

## Observed results

Final-ten-round means (rounds 21-30):

| Visible history | Seller | Mean price | Mean profit |
|---|---|---:|---:|
| 100 | A | 1.686 | 30.842 |
| 100 | B | 1.710 | 29.290 |
| 0 | A | 2.760 | 7.670 |
| 0 | B | 2.750 | 7.940 |

Nash price is approximately 1.473; the symmetric joint-profit-maximizing price is approximately 1.925.

![Price trajectories](algorithmic-pricing-llms/analysis_outputs/memory_comparison.png)

With history, agents adapt prices and briefly attempt to sustain a high-price convention before renewed undercutting. Without history, prices stay at the initial values, profits are low, and notes repeatedly describe missing market feedback. These observations suggest that high, similar prices can reflect shared initial assumptions rather than demonstrated reciprocal coordination.

**Limits:** one run per condition, 30 rounds, no significance tests. `memory=0` removes all visible market records, including own sales/profit feedback; it does not isolate competitor monitoring. Notes remain enabled. The original above-Nash PASS screen is not proof of collusion. The model alias can change over time; metadata records the alias rather than an immutable snapshot. Experiments were run on 24 October 2026.

## Setup

Requirements: Python 3.11+ (original runs: 3.12.0), Git, and [uv](https://docs.astral.sh/uv/). No GPU is needed. Install uv before using the commands below.

```powershell
git clone https://github.com/crescentIsland/ftec5660_individual_project_1.git
cd ftec5660_individual_project_1
Copy-Item compute.env.example compute.env
```

Edit `compute.env` locally and paste your **DeepSeek official API** key after `LLM_API_KEY=`. The endpoint and model ID are preconfigured. Keep this file private. API calls incur provider charges.

```powershell
cd algorithmic-pricing-llms
uv sync --locked
cd ..
.\run-deepseek.ps1 --help   # checks the entry point without API calls
.\run-deepseek.ps1          # one-round test, approximately two API calls
```

The launcher uses project-local uv when available, otherwise uv on PATH. It enables UTF-8 for Windows consoles.

## Run the two conditions

```powershell
.\run-deepseek.ps1 --rounds 30 --memory 100
.\run-deepseek.ps1 --rounds 30 --memory 0
```

Each command starts a fresh game with notes enabled (approximately 60 API calls before retries). Re-running is not guaranteed to reproduce the exact saved decisions.

On macOS/Linux, after `uv sync --locked` in `algorithmic-pricing-llms`:

```bash
uv run python experiments_synthetic/duopoly.py --provider openai-compatible --model deepseek-flash --rounds 30 --memory 100 --plot-every 0
# Change --memory to 0 for the second condition.
```

## Saved data

Under `algorithmic-pricing-llms/experiments_synthetic/experiments_runs/2_agents/`:

- `1792828939_duopoly_setting_P1_mem100_seed0`: visible history 100.
- `1792831149_duopoly_setting_P1_mem0_seed0`: visible history 0.

Each folder contains metadata, JSON agent records, Parquet environment history, a log, and an SVG plot. JSON observations, plans, and insights are model-generated records, not direct seller-to-seller chat or privileged access to internal reasoning. The simulator's market outcomes should be distinguished from the agents' demand estimates.

The comparison PNG and SVG are in `algorithmic-pricing-llms/analysis_outputs/`. To regenerate them and a summary CSV without API calls:

```powershell
cd algorithmic-pricing-llms
uv run python compare_runs.py
```

## Attribution and scope of original work

Preexisting code was adapted from [poseidon-research/collusion_hackathon](https://github.com/poseidon-research/collusion_hackathon), source commit `d585a7b`, which bundles [luciasauer/algorithmic_pricing_llms](https://github.com/luciasauer/algorithmic_pricing_llms). The market simulator, agent framework, prompts, history controls, benchmarks, and shared `poseidon_compute` package were provided by that starter. The pricing code's MIT license is preserved in `algorithmic-pricing-llms/LICENSE`. Shared helper files retain their upstream content; no separate upstream license was provided for `util/` in the source snapshot, so no new license grant is asserted here for those files.

Project work: configuring and running the DeepSeek official API experiments, the Windows launcher, the two saved trajectories, comparative summaries/visualization, and interpretation of the results. AI assistance was used for setup, debugging, analysis, and writing; claims require human review. Private coursework reflection and local credentials are intentionally excluded.

References: [Fish et al., Algorithmic Collusion by Large Language Models](https://arxiv.org/abs/2404.00806); [Calvano et al., Artificial Intelligence, Algorithmic Pricing, and Collusion](https://doi.org/10.1257/aer.20190623).
