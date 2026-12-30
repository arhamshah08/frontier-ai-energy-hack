# Track 3: Self-driving grid

[Start here](../../guide/START-HERE.md) · [Home](../../README.md) · [FAQ](../../guide/FAQ.md) · [Glossary](../../guide/GLOSSARY.md) · [References](references.md) · [Credits](../../references/CREDITS.md)

Prep guide for participants. Catalog tables live in [references.md](references.md). Example challenges are starting points. You may bring your own problem within this theme.

## The case

A grid operator has to keep supply equal to demand every few minutes, and keep every line inside its thermal limit. When a line overloads, the operator can switch topology, redispatch plants, or curtail load. Software that does this in a simulator is scored on whether the grid stays alive.

Who has the problem: transmission operators, and teams that build assistants for those operators.

Why it matters: a late or unsafe action can cascade into a blackout. A useful agent has to survive scenarios it has not seen.

What exists today: [Grid2Op](https://github.com/Grid2op/grid2op) simulators, public L2RPN contests, and open agents such as [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines).

New words: Grid2Op, L2RPN, topology, chronic, DER, VPP. Plain definitions are in [GLOSSARY.md](../../guide/GLOSSARY.md).

## Base case

Run the Grid2Op do-nothing agent on `l2rpn_case14_sandbox`. On a quiet start it survives 50 steps.

The ask: beat the base case on the metric you care about most: steps survived, scenarios survived, max line loading, or decision time. Show before vs after.

This repo does not publish an official judging sheet.

### Grid2Op do-nothing agent

Use [Grid2Op](https://github.com/Grid2op/grid2op), credited to RTE France and the Grid2Op contributors. Install from the official docs: `pip install grid2op` ([quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html)). The first agent is `DoNothingAgent`.

You need Python 3.10 or newer, a laptop CPU, and internet for the first environment download. The sandbox data is about 294 MB and lands in `~/data_grid2op`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install grid2op
python3 - <<'PY'
import grid2op
from grid2op.Agent import DoNothingAgent

env = grid2op.make("l2rpn_case14_sandbox")
agent = DoNothingAgent(env.action_space)

obs = env.reset()
reward = env.reward_range[0]
done = False
steps = 0
max_rho = 0.0
while not done and steps < 50:
    act = agent.act(obs, reward, done)
    obs, reward, done, info = env.step(act)
    steps += 1
    max_rho = max(max_rho, float(obs.rho.max()))

print("steps survived:", steps)
print("episode finished:", bool(done))
print("max line loading ratio:", round(max_rho, 3))
env.close()
PY
```

On Windows, activate with `.venv\Scripts\activate`.

You should see 50 steps survived, `episode finished: False`, and a max line loading ratio below 1.0 on a quiet sandbox start. `rho` is line loading as a fraction of the thermal limit. `1.0` means 100 percent.

A later step is LightSim2Grid for speed, then a public agent from [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines).

### Optional: Chronos-2 forecast for the grid agent

A load forecast can feed a Track 3 agent. This is optional. The Grid2Op do-nothing run above stays the first base case.

Use [Chronos](https://github.com/amazon-science/chronos-forecasting), credited to Amazon Science. Install `pip install "chronos-forecasting>=3.0"` from the [Chronos README](https://github.com/amazon-science/chronos-forecasting). The [Chronos-2 quickstart](https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/quickstart/) says CPU works with `device_map="cpu"`. The CISO series is in [references/data/ciso_hourly_2025.csv](../../references/data/ciso_hourly_2025.csv), public-domain EIA-930 data.

```bash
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

Seasonal naive copies demand from the same hour one day earlier. A later agent can read this forecast before it acts. More downloadable models: [open models catalog](../../references/open-models/README.md).

## Starting points

These are examples, not a required list.

- Keep a Grid2Op sandbox alive longer than the do-nothing agent.
- Reproduce a public L2RPN agent on a larger case.
- Cut CityLearn neighborhood peak and carbon.
- Forecast day-ahead load with an open model.
- Bring your own self-driving-grid problem and a before vs after score.

More rows: [problem-statements.md](../../references/problem-statements.md).

## How to prepare

1. Install Python 3.10 or newer and run the do-nothing base case above.
2. Change one thing and record before vs after.
3. Optional: run more sandbox chronics and write down survival.

Must-read (5):

1. [Grid2Op quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html): install and run one episode.
2. [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines): public heuristic and RL agents.
3. [GridSentinel](https://github.com/kaust-merge/GridSentinel): L2RPN AI4REALNET 2026 winner.
4. [Maze L2RPN 2022 submission](https://github.com/enlite-ai/maze-l2rpn-2022-submission): public winning agent.
5. [Managing power grids through topology actions](https://arxiv.org/abs/2304.00765): what topology control can and cannot do.

## Approaches that have worked

- Start from DoNothing, then reconnect a line or shed load only when `rho` is high.
- Clone a public baseline: [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines) or [RL2Grid](https://github.com/emarche/RL2Grid).
- L2RPN WCCI 2022 winner: [enliteAI Maze](https://github.com/enlite-ai/maze-l2rpn-2022-submission).
- L2RPN Paris Region 2023 winner: [La Javaness agent](https://github.com/lajavaness/l2rpn-2023-ljn-agent).
- L2RPN AI4REALNET 2026 winner: [KAUST GridSentinel](https://github.com/kaust-merge/GridSentinel). Contest page: [AI4REALNET](https://ai4realnet.eu/ai-competitions/).

## Add your case

Organizers, sponsors, and participants can propose a case or a reference. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## How to submit

Submit on Devpost. Link: **TBD**. The entry links the GitHub repo, `results.json`, a demo video, and slides. Sequence: draft by checkpoint, final at code freeze, benchmark on linked repos, expo judging, finalists, awards. No dates in this repo yet.

## References

Full catalog tables for this track: [references.md](references.md). Theme catalog for downloadable models: [open models](../../references/open-models/README.md). Credits: [CREDITS.md](../../references/CREDITS.md).
