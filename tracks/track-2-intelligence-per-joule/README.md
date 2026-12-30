# Track 2: Intelligence per joule

[Start here](../../guide/START-HERE.md) · [Home](../../README.md) · [FAQ](../../guide/FAQ.md) · [Glossary](../../guide/GLOSSARY.md) · [References](references.md) · [Credits](../../references/CREDITS.md)

Prep guide for participants. Catalog tables live in [references.md](references.md). Example challenges are starting points. You may bring your own problem within this theme.

## The case

Teams that run language models pay for energy on every query. A larger model, a longer reasoning trace, or a wasteful serving stack can raise joules without raising useful answers.

Who has the problem: people who train or serve models, and operators who pay the power bill.

Why it matters: energy per query sets cost, heat, and how many users a machine can serve.

What exists today: local energy trackers such as [CodeCarbon](https://github.com/mlco2/codecarbon) and [Zeus](https://github.com/ml-energy/zeus), public leaderboards such as [ML.ENERGY](https://ml.energy/leaderboard/) and [AI Energy Score](https://huggingface.co/spaces/AIEnergyScore/Leaderboard), and the [intelligence-per-watt](https://github.com/HazyResearch/intelligence-per-watt) harness.

New words: joule, watt, inference, quantization, RAPL. Plain definitions are in [GLOSSARY.md](../../guide/GLOSSARY.md).

## Base case

Run CodeCarbon on a fixed task set. Write down accuracy, joules, and accuracy per joule. A later step is the same task set through [intelligence-per-watt](https://github.com/HazyResearch/intelligence-per-watt) or Zeus.

The ask: beat the base case on the metric you care about most: accuracy, joules, accuracy per joule, or latency. Show before vs after. Also report raw accuracy so a cheap wrong system cannot win.

This repo does not publish an official judging sheet. The task set below is a laptop starting point, not a locked contest set.

### CodeCarbon on a fixed task set

Use [CodeCarbon](https://github.com/mlco2/codecarbon), credited to the CodeCarbon / ML CO2 Initiative authors. Install from the official [quickstart](https://docs.codecarbon.io/latest/tutorials/first-tracking/): `pip install codecarbon`.

You need Python 3.10 or newer and a laptop. A GPU is optional.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install codecarbon
python3 - <<'PY'
from codecarbon import EmissionsTracker

TASKS = [
    ("17+25", "42"),
    ("9*8", "72"),
    ("100-37", "63"),
    ("2**10", "1024"),
    ("81/9", "9.0"),
    ("15+16+17", "48"),
    ("7*7*2", "98"),
    ("50-8-8", "34"),
    ("3**4", "81"),
    ("144/12", "12.0"),
]

def baseline_solve(question):
    # Starting solver: evaluate the arithmetic string.
    return str(eval(question, {"__builtins__": {}}, {}))

correct = 0
repeats = 1000
with EmissionsTracker(project_name="track-2-base-case") as tracker:
    for _ in range(repeats):
        for question, answer in TASKS:
            pred = baseline_solve(question)
            correct += int(pred == answer)

energy_kwh = tracker.final_emissions_data.energy_consumed
joules = energy_kwh * 3.6e6
n = len(TASKS) * repeats
accuracy = correct / n
print("tasks:", n)
print("accuracy:", round(accuracy, 3))
print("energy J:", round(joules, 3))
print("accuracy per joule:", round(accuracy / joules, 8) if joules else "n/a")
PY
```

On Windows, activate with `.venv\Scripts\activate`.

Write down accuracy, joules, and accuracy per joule. CodeCarbon also writes `emissions.csv` in the working folder.

After this, you can swap in a small local model, then measure with [Zeus](https://ml.energy/zeus/getting_started/) (`pip install zeus`, then `python -m zeus.show_env`) or [intelligence-per-watt](https://github.com/HazyResearch/intelligence-per-watt). Those tools can need a GPU, RAPL permission, Python 3.13, or a Rust compiler. Read their docs before you install them.

## Starting points

These are examples, not a required list.

- Raise intelligence per joule on a laptop task slice.
- Cap reasoning tokens and plot accuracy versus joules.
- Route easy queries to a smaller model.
- Measure GPU energy of two serving engines.
- Bring your own intelligence-per-joule problem and a before vs after score.

More rows: [problem-statements.md](../../references/problem-statements.md).

## How to prepare

1. Install Python 3.10 or newer and run the CodeCarbon base case above.
2. Change one thing and record before vs after.
3. Optional: measure one small local model with Zeus or intelligence-per-watt.

Must-read (5):

1. [CodeCarbon](https://github.com/mlco2/codecarbon): first energy measurement.
2. [Intelligence per Watt](https://hazyresearch.stanford.edu/intelligence-per-watt/): IPJ and IPW definitions.
3. [Zeus](https://github.com/ml-energy/zeus): measure model energy.
4. [ML.ENERGY Leaderboard](https://ml.energy/leaderboard/): public joules-per-token scores.
5. [AWQ](https://arxiv.org/abs/2306.00978): 4-bit weight quantization that keeps accuracy.

## Approaches that have worked

- Measure first, then change one thing: [CodeCarbon](https://github.com/mlco2/codecarbon), then [Zeus](https://github.com/ml-energy/zeus).
- Compare public serving energy: [ML.ENERGY Leaderboard](https://ml.energy/leaderboard/) and [AI Energy Score](https://huggingface.co/spaces/AIEnergyScore/Leaderboard).
- 4-bit quantization: [AWQ](https://github.com/mit-han-lab/llm-awq) and [AutoAWQ](https://github.com/casper-hansen/AutoAWQ).
- Cap reasoning tokens and plot accuracy versus joules.
- Route easy queries to a smaller model.

## Add your case

Organizers, sponsors, and participants can propose a case or a reference. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## How to submit

Submit on Devpost. Link: **TBD**. The entry links the GitHub repo, `results.json`, a demo video, and slides. Sequence: draft by checkpoint, final at code freeze, benchmark on linked repos, expo judging, finalists, awards. No dates in this repo yet.

## References

Full catalog tables for this track: [references.md](references.md). Theme catalog for downloadable models: [open models](../../references/open-models/README.md). Credits: [CREDITS.md](../../references/CREDITS.md).
