# Track 1: Grid algorithms

[Start here](../../guide/START-HERE.md) · [Home](../../README.md) · [FAQ](../../guide/FAQ.md) · [Glossary](../../guide/GLOSSARY.md) · [References](references.md) · [Credits](../../references/CREDITS.md)

Prep guide for participants. Catalog tables live in [references.md](references.md). Example challenges are starting points. You may bring your own problem within this theme.

## The case

A grid operator has to choose generator setpoints that serve every load at low cost, without overloading lines or pushing voltages out of range. That math is AC optimal power flow (AC-OPF). Related unit-commitment problems decide which plants run.

Who has the problem: grid operators, and the teams that write their planning software.

Why it matters: a slow or failed solve delays a plan. A cheap answer that breaks a line or voltage limit is not usable.

What exists today: nonlinear solvers such as Ipopt, often through [pandapower](https://github.com/e2nIEE/pandapower) or [PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl). Public test cases live in [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) and [PGLib-UC](https://github.com/power-grid-lib/pglib-uc).

New words: OPF, AC-OPF, unit commitment, PGLib. Plain definitions are in [GLOSSARY.md](../../guide/GLOSSARY.md).

## Base case

Run one of these. Both already work on a laptop.

| Base case | What you get |
|---|---|
| pandapower `case14` AC-OPF | Cost near `8081.53` on pandapower 3.5 |
| A small unit commitment instance | Cost and feasibility on a tiny plant set |

The ask: beat the base case on the metric you care about most: cost, speed, feasibility, or optimality gap. Show before vs after.

This repo does not publish an official judging sheet.

### pandapower case14 AC-OPF

Use [pandapower](https://github.com/e2nIEE/pandapower), credited to Fraunhofer IEE and the University of Kassel. Install from the official [getting started](https://www.pandapower.org/start/) page: `pip install pandapower[all]`. AC optimal power flow uses `pp.runopp`, documented in [Optimization with PYPOWER](https://pandapower.readthedocs.io/en/stable/opf/pypower_run.html).

You need Python 3.10 or newer and a laptop CPU.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandapower[all]
python3 - <<'PY'
import pandapower as pp
import pandapower.networks as pn

net = pn.case14()
pp.runpp(net)
print("power flow converged:", bool(net.converged))
print("max line loading %:", round(float(net.res_line.loading_percent.max()), 2))

pp.runopp(net)
print("AC-OPF cost:", round(float(net.res_cost), 2))
print("OPF max line loading %:", round(float(net.res_line.loading_percent.max()), 2))
PY
```

On Windows, activate with `.venv\Scripts\activate`.

You should see `power flow converged: True` and an AC-OPF cost near `8081.53` on pandapower 3.5. Write those numbers down.

### Small unit commitment instance

A tiny 3-unit, 4-hour instance is enough to start. This script uses only the Python standard library.

```bash
python3 - <<'PY'
# 3 units, 4 hours. Cost = no-load if on + marginal * output.
units = [
    {"name": "A", "pmin": 10, "pmax": 50, "noload": 100, "marg": 20},
    {"name": "B", "pmin": 5, "pmax": 40, "noload": 80, "marg": 30},
    {"name": "C", "pmin": 5, "pmax": 30, "noload": 50, "marg": 40},
]
demand = [40, 70, 90, 60]

def dispatch(on, load):
    order = sorted(on, key=lambda u: u["marg"])
    left = load
    cost = 0.0
    for u in on:
        cost += u["noload"]
    for u in order:
        take = min(u["pmax"], max(u["pmin"], left) if left > 0 else 0)
        if left <= 0:
            take = 0
        take = min(u["pmax"], left)
        if 0 < take < u["pmin"]:
            return None
        cost += u["marg"] * take
        left -= take
    return None if left > 1e-9 else cost

# Base case: keep every unit on in every hour.
total = 0.0
for load in demand:
    c = dispatch(units, load)
    if c is None:
        raise SystemExit("infeasible")
    total += c
print("hours:", len(demand))
print("all-on UC cost:", round(total, 2))
print("feasible:", True)
PY
```

Write down the all-on cost. A later step can turn units off, add a MIP solver such as [HiGHS](https://github.com/ERGO-Code/HiGHS), or solve a public [PGLib-UC](https://github.com/power-grid-lib/pglib-uc) case.

## Starting points

These are examples, not a required list.

- Warm-start AC-OPF with a learned guess.
- Beat a classical solver on a public PGLib-OPF case without breaking feasibility.
- Add one variable-fixing rule to a unit commitment solve.
- Score an ML OPF surrogate on topology changes.
- Bring your own grid-algorithms problem and a before vs after score.

More rows: [problem-statements.md](../../references/problem-statements.md).

## How to prepare

1. Install Python 3.10 or newer and run one base case above.
2. Change one thing and record before vs after.
3. Optional: read the must-read list.

Must-read (5):

1. [pandapower](https://github.com/e2nIEE/pandapower): run power flow and AC-OPF.
2. [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf): public OPF cases.
3. [DC3](https://arxiv.org/abs/2104.12225): learned optimization with hard constraints.
4. [OPFData](https://arxiv.org/abs/2406.07234): public AC-OPF training sets.
5. [Learning to Fix](https://arxiv.org/abs/2609.39396): ML that speeds up unit commitment.

## Approaches that have worked

- Classical OPF on public cases: [PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl) with [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf).
- GO Competition solvers: Challenge 1 winners included gollnlp (LLNL). Data: [Challenge 1](https://data.openei.org/submissions/6153).
- Learned feasible setpoints: [DC3](https://github.com/locuslab/DC3) and the [DC3 paper](https://arxiv.org/abs/2104.12225).
- Predict and fix unit-commitment binaries: [Learning to Fix](https://arxiv.org/abs/2609.39396).
- Evolve a scored heuristic: [FunSearch for unit commitment](https://arxiv.org/abs/2506.12495) and [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve).

## Add your case

Organizers, sponsors, and participants can propose a case or a reference. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## How to submit

Submit on Devpost. Link: **TBD**. The entry links the GitHub repo, `results.json`, a demo video, and slides. Sequence: draft by checkpoint, final at code freeze, benchmark on linked repos, expo judging, finalists, awards. No dates in this repo yet.

## References

Full catalog tables for this track: [references.md](references.md). Theme catalog for downloadable models: [open models](../../references/open-models/README.md). Credits: [CREDITS.md](../../references/CREDITS.md).
