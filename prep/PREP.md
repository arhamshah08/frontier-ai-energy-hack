# Frontier AI x Energy: one-page prep

MIT x Stanford. 24 hours. Open models.

Teams pick a track, run the base case that already works, then beat the base case on the metric they care about most: cost, speed, energy, or reliability. Show before vs after. Submit on Devpost (link TBD) with the GitHub repo, `results.json`, a demo video, and slides.

Printable sheet: [prep-one-pager.pdf](prep-one-pager.pdf) · [prep-one-pager.html](prep-one-pager.html)

Repo: [github.com/arhamshah08/frontier-ai-energy-hack](https://github.com/arhamshah08/frontier-ai-energy-hack)

## Track 1. Algorithms That Write Better Grid Algorithms

**Base case:** pandapower `case14` AC-OPF, cost near `8081.53` on pandapower 3.5 (Fraunhofer IEE / University of Kassel).

Beat the base case on the metric you care about most: cost, speed, feasibility, or optimality gap.

**Learn in 1 hour**

- [Convex Relaxations in Power System Optimization: AC Power Flow (2 of 8)](https://www.youtube.com/watch?v=Yr1kbZxJ3Eo) · lanl-ansi · 23:14
- [Convex Relaxations in Power System Optimization: AC Optimal Power Flow (3 of 8)](https://www.youtube.com/watch?v=_ILr-0MkRug) · lanl-ansi · 12:19
- [pandapower - Simple Optimal Powerflow](https://www.youtube.com/watch?v=-NZHOlRYuzM) · pandapower · 6:29

**Hands-on**

- [pandapower getting started](https://www.pandapower.org/start/) · Fraunhofer IEE / University of Kassel
- [LANL tutorial-grid-science](https://github.com/lanl-ansi/tutorial-grid-science) · Los Alamos National Laboratory

## Track 2. Intelligence per Joule

**Base case:** CodeCarbon on a fixed task set. Record accuracy, joules, and accuracy per joule (CodeCarbon / ML CO2 Initiative).

Beat the base case on the metric you care about most: accuracy, joules, accuracy per joule, or latency.

**Learn in 1 hour**

- [AI Is Dangerous, but Not for the Reasons You Think | Sasha Luccioni | TED](https://www.youtube.com/watch?v=eXdVDhOGqoE) · TED · 10:19
- [Lightning Talk: Energy-Efficient Deep Learning with PyTorch and Zeus - Jae-Won Chung](https://www.youtube.com/watch?v=veM3x9Lhw2A) · PyTorch Foundation · 12:57
- [Maximizing intelligence per watt | Avanika Narayan & Jon Saad-Falcon, Stanford AI CS Ph.D.s](https://www.youtube.com/watch?v=TLvG18QQp0I) · Foundation Capital · 26:14

**Hands-on**

- [CodeCarbon first tracking](https://docs.codecarbon.io/latest/tutorials/first-tracking/) · CodeCarbon / ML CO2 Initiative
- [Zeus getting started](https://ml.energy/zeus/getting_started/) · ML.ENERGY

## Track 3. The Self-Driving Grid

**Base case:** Grid2Op do-nothing agent on `l2rpn_case14_sandbox`. Quiet start survives 50 steps (RTE France / Grid2Op).

Beat the base case on the metric you care about most: steps survived, line loading, or decision time.

**Learn in 1 hour**

- [Isabelle Guyon - Neural Solvers for Power Transmission Problems](https://www.youtube.com/watch?v=YBcRzIAFDYU) · NAS Colloquia · 20:59
- [Advanced Behavior Analysis of best AI agents from L2RPN NeurIPS competition](https://www.youtube.com/watch?v=xlqS-CzvMwk) · Antoine Marot · 10:42

**Hands-on**

- [Grid2Op quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html) · RTE France / Grid2Op
- [Grid2Op notebooks and repo](https://github.com/Grid2op/grid2op) · RTE France / Grid2Op

## Open models toolbox

**Base case:** Chronos-2 24h CISO forecast vs seasonal naive (Amazon Science). Shared toolbox, not a fourth track.

Beat the base case on the metric you care about most: forecast error, runtime, or a grid-model score your track uses.

**Learn in 1 hour**

- [GridFM - Towards Foundation Models for the Electric Grid - Thomas Brunschwiler & Kibaek Kim](https://www.youtube.com/watch?v=Qft6eZ4zx1E) · LF Energy · 30:57
- [Chronos-2: From Univariate to Universal Forecasting](https://www.youtube.com/watch?v=wSc76uFpFKg) · AutoML Seminars · 47:35

**Hands-on**

- [Chronos-2 quickstart](https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/quickstart/) · Amazon Science
- [chronos-forecasting](https://github.com/amazon-science/chronos-forecasting) · Amazon Science

## Before the event

- Install Python 3.10 or newer and create a venv.
- Pick one track. Run its base case. Keep the printed score.
- Change one thing. Run again. Keep before vs after.
- Watch the 1-hour videos for that track if the words are new.
- Credit every tool. Names are on the track references pages.

Questions: **arhams@stanford.edu**.
