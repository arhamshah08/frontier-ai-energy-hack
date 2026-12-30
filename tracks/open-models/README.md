# Open models toolbox

[Start here](../../guide/START-HERE.md) · [Home](../../README.md) · [FAQ](../../guide/FAQ.md) · [Glossary](../../guide/GLOSSARY.md) · [References](references.md) · [Credits](../../references/CREDITS.md)

Shared toolbox for the three tracks. Downloadable grid and time-series models live here. Tracks 1, 2, and 3 link to this page when a forecast or a grid foundation model helps. Catalog tables are in [references.md](references.md).

This is a toolbox. Pick a track first: [Track 1](../track-1-grid-algorithms/README.md), [Track 2](../track-2-intelligence-per-joule/README.md), or [Track 3](../track-3-self-driving-grid/README.md). Example challenges are starting points. You may bring your own problem within the theme.

## What you can take from here

| Need | Start with |
|---|---|
| Day-ahead or hourly load forecast | [Chronos-2](https://huggingface.co/amazon/chronos-2) or [TimesFM](https://huggingface.co/google/timesfm-2.5-200m-pytorch) |
| AC-OPF training data | [OPFData](https://huggingface.co/datasets/aigrids/OPFData) |
| Grid foundation model pointers | Entries in [references.md](references.md) |

Read the license on every model card. Some Moirai weights are non-commercial.

## Base case

Chronos-2 24h CISO forecast vs seasonal naive. The CISO series is in [data/ciso_hourly_2025.csv](../../references/data/ciso_hourly_2025.csv), public-domain EIA-930 data. See [data/README.md](../../references/data/README.md).

The ask: beat the base case on the metric you care about most: MAE, RMSE, or runtime versus seasonal naive. Show before vs after.

### Chronos-2 vs seasonal naive

Use [Chronos](https://github.com/amazon-science/chronos-forecasting), credited to Amazon Science. Install `pip install "chronos-forecasting>=3.0"` from the [Chronos README](https://github.com/amazon-science/chronos-forecasting). Pandas is required for `predict_df`. Load Chronos-2 with `BaseChronosPipeline.from_pretrained("amazon/chronos-2")`. The [Chronos-2 quickstart](https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/quickstart/) says CPU works with `device_map="cpu"`.

You need Python 3.10 or newer, a laptop CPU, and internet for the first weight download. A GPU is faster and optional. Run from the repo root.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "chronos-forecasting>=3.0"
pip install "pandas[pyarrow]"
python3 - <<'PY'
import pandas as pd
from chronos import BaseChronosPipeline

pipeline = BaseChronosPipeline.from_pretrained("amazon/chronos-2", device_map="cpu")

df = pd.read_csv("references/data/ciso_hourly_2025.csv", parse_dates=["utc_time_end"])
ciso = df.sort_values("utc_time_end")
holdout = ciso.tail(24)
history = ciso.iloc[:-24]
context = history.tail(24 * 14)
actual = holdout["demand_mw"].astype(float).to_numpy()
naive = history.tail(24)["demand_mw"].astype(float).to_numpy()

context_df = pd.DataFrame({
    "item_id": "CISO",
    "timestamp": context["utc_time_end"].dt.tz_localize(None),
    "target": context["demand_mw"].astype(float),
})
pred_df = pipeline.predict_df(
    context_df,
    prediction_length=24,
    quantile_levels=[0.1, 0.5, 0.9],
)
forecast = pred_df["0.5"].astype(float).to_numpy()
mae_model = abs(forecast - actual).mean()
mae_naive = abs(naive - actual).mean()
print("forecast rows:", len(pred_df))
print("Chronos-2 MAE MW:", round(float(mae_model), 1))
print("seasonal naive MAE MW:", round(float(mae_naive), 1))
PY
```

On Windows, activate with `.venv\Scripts\activate`.

You should see 24 forecast rows and two MAE numbers. Write both down. Seasonal naive copies demand from the same hour one day earlier.

The Chronos README now also documents Chronos-3. This base case stays on Chronos-2 because that model card is already in this catalog and runs on CPU.

## Starting points

These are examples, not a required list.

- Compare three time-series foundation models on one ISO.
- Evaluate a grid foundation model on one OPF case.
- Use weather covariates with a multivariate forecaster.
- Bring your own open-models problem and a before vs after score.

## How to prepare

1. Run the Chronos-2 vs seasonal naive base case from the repo root.
2. Change one thing and record before vs after.
3. Read [Foundation Models for the Electric Power Grid](https://arxiv.org/abs/2407.09434) if your track needs a grid model, or the [Chronos paper](https://arxiv.org/abs/2403.07815) if you need a forecast.

## Add your case

Organizers, sponsors, and participants can propose a case or a reference. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## References

Full catalog tables for this toolbox: [references.md](references.md). Credits: [CREDITS.md](../../references/CREDITS.md).
