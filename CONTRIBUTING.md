# Contributing

Anyone can propose a case or a reference: organizers, sponsors, and participants.

Questions: **arhams@stanford.edu**. Feedback form: [forms.gle/k1pnQ4dtvfcGkuGK6](https://forms.gle/k1pnQ4dtvfcGkuGK6).

## Propose a case

A case is a problem a team can run. It needs:

1. A theme that fits Frontier AI x Energy, or one of the three tracks.
2. A base case that already runs, with public install docs.
3. A metric a team can report before vs after, such as cost, speed, energy, or reliability.
4. Author credit and license notes for any data, model, or simulator.

Open a GitHub issue with the **New case** template, or send a pull request that adds the case to a track page or to [problem-statements.md](references/problem-statements.md). Label example challenges as starting points. Do not lock teams to one metric.

## Propose a reference

A reference is a catalog row: repo, model, dataset, paper, person, community, contest, or talk.

1. Add one object to [catalog.json](references/catalog.json) with `track`, `category`, `name`, `url`, `author`, and `description`.
2. Keep the description factual. Credit the original authors. Do not invent scores or star counts.
3. From the repo root, run:

```bash
python3 tools/scripts/validate.py
python3 tools/scripts/generate_pages.py
python3 tools/scripts/check_links.py
```

`generate_pages.py` rewrites the per-track `references.md` tables. It does not rewrite track prep guides.

Open a GitHub issue with the **New reference** template, or send a pull request.

## Tracks

| Track | Folder |
|---|---|
| 1. Grid algorithms | [track-1-grid-algorithms](tracks/track-1-grid-algorithms/README.md) |
| 2. Intelligence per joule | [track-2-intelligence-per-joule](tracks/track-2-intelligence-per-joule/README.md) |
| 3. Self-driving grid | [track-3-self-driving-grid](tracks/track-3-self-driving-grid/README.md) |

Theme catalog for downloadable models: [references/open-models](references/open-models/README.md).
