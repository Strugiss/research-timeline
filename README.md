# research-timeline

**Track, visualize, and export research timelines — from first AI interaction to scientific discovery.**

[![CI](https://github.com/Strugiss/research-timeline/actions/workflows/ci.yml/badge.svg)](https://github.com/Strugiss/research-timeline/actions/workflows/ci.yml)
[![Docs](https://github.com/Strugiss/research-timeline/actions/workflows/docs.yml/badge.svg)](https://github.com/Strugiss/research-timeline/actions/workflows/docs.yml)
[![PyPI](https://img.shields.io/pypi/v/research-timeline)](https://pypi.org/project/research-timeline/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23247546.svg)](https://doi.org/10.5281/zenodo.23247546)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)

`research-timeline` documents the **process** of research, not just its artifacts: every milestone of a project (the first AI interaction that shaped the protocol, the first QPU commit with its evidence, pivots, controls, submissions, publications) is recorded in a single versioned JSON file with typed events, quantitative metrics, and supporting evidence.

> **RETTIFICA (01/09/2026)**: una precedente asserzione di unicità di questo
> strumento è stata formulata senza una verifica di mercato documentata. La
> verifica del 01/09/2026 ha evidenziato strumenti simili esistenti
> (timeline-fishbone-generator, timeline-maker, SubThesis Timeline Generator,
> Research-Timeline-Planner, The Timeline Project, altri). Questo strumento non
> è unico: si distingue per tracciamento AI→scoperta, evidence QPU e disclosure
> `ai_role`, ma la sua esistenza non è isolata.

## Terminal preview

Real output (v0.4.0, Typer + rich):

```console
$ research-timeline init -n "PASM DTC Discovery" -d "Classical prethermal DTC via PASM on IBM Quantum" -a "Alessandro Tulli" -o timeline.json
[OK] Initialized timeline at timeline.json
  Project: PASM DTC Discovery (quantum)
  Author: Alessandro Tulli (without academic degrees)

$ research-timeline log T1 --type T1 --desc "First QPU campaign: 14 experiments, Z>50 sigma" --z-combined 50.0 --backend ibm_kingston --job-ids abc123,def456 --tags commit,qpu -f timeline.json
[OK] Logged event T1: First QPU campaign: 14 experiments, Z>50 sigma

$ research-timeline validate -f timeline.json
[OK] Timeline is valid!

$ research-timeline stats -f timeline.json
Events:      1
Date window: 2026-12-04 .. 2026-12-04 (0 days)
By type:
  T1             1
By tag:
  commit         1
  qpu            1
```

## Features

| Feature | Description |
|---|---|
| **Typed events** | `T0`, `T1`…`Tn` (ordered research phases) plus `pivot`, `control`, `submission`, `publication`, `milestone` |
| **Metrics & evidence** | Attach z-scores, shots, backends, IBM Quantum job IDs, git commits, data/code links to any event |
| **AI-role disclosure** | Each timeline declares how AI was used: `cognitive_prosthesis`, `co_pilot`, `autonomous_agent` |
| **Exports** | LaTeX table (papers/reports), Markdown, standalone HTML, schema.org JSON-LD, W3C PROV-O (JSON-LD), RO-Crate 1.3 metadata, CSV, publication-ready Gantt (TikZ) |
| **JSON Schema draft-07** | Machine-readable schema (`schema/timeline.schema.json`) with `validate` and CI-friendly exit codes |
| **Filters & stats** | `--type`, `--tag`, `--since`, `--until`; duration window, per-type and per-tag counts |
| **Date ranges** | `--end-date` turns a point event into a range (rendered as a bar in the Gantt) |
| **Git-native storage** | One human-readable, diff-friendly JSON file — zero lock-in |

## How it compares

A Markdown log or a notebook is readable but not machine-checkable.
`research-timeline` keeps the narrative and adds a typed, validated record:
JSON Schema validation, deterministic exports (LaTeX, Markdown, HTML, JSON-LD,
PROV-O, RO-Crate, CSV, Gantt), and traceability from each claim to its evidence (commit,
QPU job ID, DOI). General timeline generators do not model research evidence
or the declared AI role.

## Install

```bash
pip install research-timeline
```

## Quick start (3 steps)

```bash
# 1) initialize a timeline
research-timeline init -n "My project" -d "What the research is about" -a "Your Name" -o timeline.json

# 2) log a typed event with metrics and evidence
research-timeline log T1 --type T1 --desc "First result" --z-score 5.0 --git-commit abc1234 --tags result -f timeline.json

# 3) export (latex | markdown | html | jsonld | csv | gantt | prov)
research-timeline export --format latex -o timeline.tex --file timeline.json
```

See [`example/timeline.json`](example/timeline.json) for a real-world timeline
(the PASM DTC Discovery project, N47Lab MatterMemory research program) and the
generated exports in `example/`.

## Documentation

Full documentation: **https://strugiss.github.io/research-timeline/** — install, commands, file format, exports, comparison and impact.

- [Comparison and standards](https://strugiss.github.io/research-timeline/comparison/)
- [Impact and growth](https://strugiss.github.io/research-timeline/impact/)

## AI Usage Disclosure

This package was developed with the assistance of generative AI tools
(interactive AI coding assistants with agentic workflows): initial code
scaffolding, the test suite, and documentation drafting (June–August 2026).
All AI-assisted output was reviewed by the human author, with AI-assisted
review for verification; design decisions (schema, event types, export
contracts, `ai_role` semantics) and the final acceptance of every change were
made by the human author.

This is an **AI-augmented** development model: the AI extends the author's
capabilities (the `cognitive_prosthesis` role recorded by the tool itself),
while every decision, review, and responsibility remain human. See
[docs/ai-disclosure.md](docs/ai-disclosure.md) and [AI_POLICY.md](AI_POLICY.md)
for the full policy.

## Citation

If you use `research-timeline` in your research, please cite it:

```bibtex
@software{tulli_research_timeline_2026,
  author  = {Tulli, Alessandro},
  title   = {research-timeline: track, validate, and export the research process as a typed JSON timeline},
  year    = {2026},
  doi     = {10.5281/zenodo.23247546},
  url     = {https://github.com/Strugiss/research-timeline},
  license = {MIT}
}
```

A machine-readable citation is provided in [CITATION.cff](CITATION.cff).

## Community & archive

- pyOpenSci software submission: [issue #338](https://github.com/pyOpenSci/software-submission/issues/338)
- Archived on Zenodo: [10.5281/zenodo.23247546](https://doi.org/10.5281/zenodo.23247546)
- Software Heritage: `swh:1:snp:6757d33a1765a99d106685de0d210cd9a6027974`

## Links

- N47Lab main site: https://n47lab.altervista.org/
- Source code: https://github.com/Strugiss/research-timeline

## License

MIT — see [LICENSE](LICENSE).

## Contributing

Contributions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md) for tests, coding conventions, and governance.

```bash
pip install -e ".[dev]"
pytest tests/ -v
```

CI runs on Python 3.11–3.14 and enforces coverage ≥75%.
