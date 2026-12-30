# Start here

[Home](../README.md) · [FAQ](FAQ.md) · [Glossary](GLOSSARY.md) · [Catalog](../references/catalog.json)

This page is for a participant who has not seen this repo or power systems.

Pick one track, run the base case, then beat the base case on the metric you care about most: cost, speed, energy, or reliability. Example challenges are starting points. You may bring your own problem within the theme. The catalog is a reference.

Questions and corrections: **arhams@stanford.edu**.

## Pick a track

| Track | The case | Your goal | Open |
|---|---|---|---|
| 1. Grid algorithms | Operators need AC-OPF or unit commitment that stays feasible. | Beat the solver base case on cost, speed, feasibility, or optimality gap. | [Track 1](../tracks/track-1-grid-algorithms/README.md) |
| 2. Intelligence per joule | Model serving costs energy. | Beat the measured base case on accuracy, joules, accuracy per joule, or latency. | [Track 2](../tracks/track-2-intelligence-per-joule/README.md) |
| 3. Self-driving grid | A simulated grid fails if lines stay overloaded. | Beat the Grid2Op sandbox base case on survival, line loading, or decision time. | [Track 3](../tracks/track-3-self-driving-grid/README.md) |

Open models is a shared toolbox, not a fourth track: [open-models](../tracks/open-models/README.md).

This repo does not publish an event date, venue, Devpost URL, or official judging sheet.

## Which track fits which background

| If you already... | Start with |
|---|---|
| Write Python and like solvers or math | [Track 1](../tracks/track-1-grid-algorithms/README.md) |
| Train or run language models and care about energy | [Track 2](../tracks/track-2-intelligence-per-joule/README.md) |
| Know control, simulation, or reinforcement learning | [Track 3](../tracks/track-3-self-driving-grid/README.md) |
| Have no grid background | Track 2 |
| Have no ML background | Track 1 first baseline |

## How to prepare

1. Read the [one-page prep sheet](../prep/PREP.md) ([PDF](../prep/prep-one-pager.pdf)).
2. Install Python 3.10 or newer.
3. From the repo root: `python3 -m venv .venv` then `source .venv/bin/activate`. On Windows use `.venv\Scripts\activate`.
4. Open your track page. Read the base case.
5. Run the base case. Keep the printed score.
6. Change one thing and run it again. Keep before vs after.
7. Read the must-read list on that track page if you want more context.
8. Optional: pick one starting point from [problem-statements.md](../references/problem-statements.md), or bring your own problem within the theme.
9. Credit every tool you used. Names and links are on your track `references.md` page and in [CREDITS.md](../references/CREDITS.md).

If a command fails, read the official docs linked next to that command. Then email arhams@stanford.edu with the error text.

## How to submit

Submit on Devpost. Link: **TBD**. The entry links the GitHub repo, `results.json`, a demo video, and slides.

1. Draft by the checkpoint.
2. Final at code freeze.
3. Benchmark on linked repos.
4. Expo judging.
5. Finalists.
6. Awards.

No dates are published in this repo yet.

## What you can ignore on day one

- The long catalog tables. Open your track `references.md` only when you need a second tool.
- Star counts. They are a snapshot, not a quality score.
- Contests that need a cluster, MATLAB, or a private dataset.
- Training a large model from scratch.

## Where to go next

| Need | Page |
|---|---|
| Track chooser | [README.md](../README.md) |
| How to submit | Devpost link **TBD**. See **How to submit** above |
| Add a case or reference | [CONTRIBUTING.md](../CONTRIBUTING.md) |
| Ten common questions | [FAQ.md](FAQ.md) |
| Jargon in plain words | [GLOSSARY.md](GLOSSARY.md) |
| Starting-point problems | [problem-statements.md](../references/problem-statements.md) |
| Public contests | [competitions.md](../references/competitions.md) |
| Who built each tool | [who-built-what.md](../references/who-built-what.md) |
| Machine-readable list | [catalog.json](../references/catalog.json) |
