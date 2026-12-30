# AGENTS.md

Instructions for coding or chat agents using this repo.

This pack is a prep guide for the Frontier AI x Energy hackathon. Three tracks: grid algorithms, intelligence per joule, and the self-driving grid. Theme: open models and AI, used across all three tracks. Downloadable models are catalogued in `references/open-models/`. The catalog is a reference.

Each track gives a base case that already runs. The ask is to beat that base case on the metric the team cares about most: cost, speed, energy, or reliability. Show before vs after. Example challenges are starting points. Teams may bring their own problem within the theme.

## Start

1. If the user is new, send them to `guide/START-HERE.md` or `prep/PREP.md`, then one track page.
2. Ask which track the user wants. If unsure, show the three track cases and goals.
3. Read the matching track `README.md`. Use `references.md` or `references/catalog.json` only when a resource is needed.
4. Reply with the track base case, 3 to 5 credited resources, links, and what is missing.

## Rules

1. Cite the author or org on every resource. Never present catalogued work as ours.
2. Prefer open licenses and public datasets. Flag non-commercial weights (for example some Moirai checkpoints) and registration-only data.
3. Do not invent papers, scores, dates, or star counts. If a number is not in `references/catalog.json`, say it is unverified.
4. Deduplicate: if a tool is listed on another track, point there instead of repeating it as new.
5. Questions: arhams@stanford.edu.

## Files

| Path | Contents |
|---|---|
| `README.md` | Track chooser: case, goal, how to prepare, how to submit |
| `guide/START-HERE.md` | Participant prep path |
| `prep/PREP.md` | One-page participant prep sheet |
| `prep/prep-one-pager.pdf` | Printable one-page prep sheet |
| `CONTRIBUTING.md` | How to propose a case or reference |
| `guide/FAQ.md` | Ten newcomer questions and answers |
| `guide/GLOSSARY.md` | Jargon in plain words |
| `references/catalog.json` | All entries: track, category, name, url, author, license, stars, description |
| `tracks/track-1-grid-algorithms/README.md` | Track 1 case, base case, prep |
| `tracks/track-1-grid-algorithms/references.md` | Track 1 catalog tables |
| `tracks/track-2-intelligence-per-joule/README.md` | Track 2 case, base case, prep |
| `tracks/track-2-intelligence-per-joule/references.md` | Track 2 catalog tables |
| `tracks/track-3-self-driving-grid/README.md` | Track 3 case, base case, prep |
| `tracks/track-3-self-driving-grid/references.md` | Track 3 catalog tables |
| `references/open-models/README.md` | Theme catalog of downloadable models |
| `references/open-models/references.md` | Open models catalog tables |
| `references/data/ciso_hourly_2025.csv` | CISO hourly demand for the optional Track 3 Chronos-2 forecast |
| `references/CREDITS.md` | Sources mined for this catalog |
| `references/competitions.md` | Contests, prizes, and hackathons |
| `references/problem-statements.md` | Starting-point problem library |
| `references/talks-and-posts.md` | Public posts and talks |
| `references/who-built-what.md` | Builder index |
| `tools/scripts/` | Validate, generate, and link-check scripts |
