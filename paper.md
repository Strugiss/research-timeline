---
title: "research-timeline: A CLI tool for tracking the research process from first AI interaction to paper"
authors:
  - name: Alessandro Tulli
    affiliation: "N47Lab"
    orcid: "0009-0008-9201-6080"
date: 2026-12-04
version: "v0.4.0"
doi: "10.5281/zenodo.23247546"
repository: "https://github.com/Strugiss/research-timeline"
archive_doi: "10.5281/zenodo.23247546"
---

> **Prepared for the JOSS resubmission window (from February 2027). Not yet submitted.**
> The first submission (`openjournals/joss-reviews#11102`) was closed on 2026-08-07.

# Summary

`research-timeline` is a command-line tool that records the **process** of a research project — from the first AI interaction that shaped the idea to the final submission and publication — as a structured, versioned JSON timeline. Each event is typed (`T0`–`Tn` for ordered research phases, plus `pivot`, `control`, `submission`, `publication`, `milestone`), carries quantitative **metrics** (e.g., combined z-scores, shots, QPU backend), and **evidence** (git commit hashes, quantum-computing job IDs, data links, code links). The timeline lives as a single plain-JSON file inside the project repository, diffs cleanly with `git`, passes CI validation, and exports to LaTeX tables, Markdown, standalone HTML, schema.org JSON-LD, W3C PROV-O, RO-Crate 1.3 metadata, CSV, and a TikZ Gantt chart. It is deliberately minimal, offline-friendly, and free of cloud lock-in.

# Statement of Need

Independent researchers and small groups lack lightweight tooling to record *how* a result was produced — the design decisions, AI-assisted steps, failed experiments, controls, and final submission. The reproducibility literature (Baker, 2016) shows that process information is exactly what gets lost when results are shared, because it is scattered across notebooks, chat logs, and emails rather than versioned with the code. Standard task trackers and experiment trackers do not model research phases; general-purpose trackers do not record the role of generative AI in the workflow in a machine-readable way.

In the era of AI-assisted research, there is a need for a citable, versionable record that discloses the role AI played (`cognitive_prosthesis`, `co_pilot`, `autonomous_agent`) and anchors each step to verifiable evidence — commits, QPU job IDs, data/code links — so that "how the research happened" is as reproducible as the results themselves. `research-timeline` provides that record with a minimal, CI-friendly, schema-validated tool.

# State of the Field

Existing categories and how this tool differs:

- **Notes/task tools (Notion, Obsidian, Logseq, Trello)** — general-purpose notes, task boards, or graphs; no typed research phases, no JSON schema, no CI validation, and cloud-dependent storage.
- **Experiment trackers (Weights & Biases, MLflow, DVC)** — track model *runs*, artifacts, and metrics; they do not record researcher-level process events (first insight, pivot, control, submission) nor provide paper-oriented exports (LaTeX).
- **Notebooks (Jupyter, Quarto)** — rich narrative but unstructured; no enforcement of a timeline schema, no typed categories, no machine-readable JSON-LD export.
- **Lab notebooks (ELN, Code Ocean)** — heavyweight, instrument-locked, or cloud-bound; too heavy for long-term, single-author project process tracking.
- **Timeline generators (timeline-fishbone-generator, timeline-maker, SubThesis Timeline Generator, Research-Timeline-Planner, The Timeline Project)** — produce timeline *visuals* (Gantt, fishbone LaTeX TikZ) or plan multi-year projects; they do not record researcher-level process events with quantitative metrics and evidence, nor provide the AI-role disclosure and JSON-LD provenance that `research-timeline` adds. Verified 01/09/2026; an earlier claim of uniqueness was retracted (see README rettifica).

`research-timeline` fills a specific slot: a small dependency set (`typer`, `pydantic`, `rich`, `jsonschema`), git-native and JSON-backed, for the research *narrative* with an explicit schema, structured `evidence` fields, and LaTeX/JSON-LD/PROV-O/RO-Crate exports for the writing and archiving stages. It is not another task manager — it is a provenance instrument for the research process, and it is not the only timeline tool: it differs by design, not by existence.

# Software Design

The tool is a single Python package (Python >= 3.11) with a small API surface:

- `research_timeline.cli` — Typer-based CLI: commands `init`, `log`, `edit`, `remove`, `list`, `export`, `stats`, `validate`.
- `research_timeline.models` — Pydantic models (`ProjectInfo`, `Author`, `Event`, `Metrics`, `Evidence`, `ResearchTimeline`) enforcing the data model, including the `ai_role` disclosure field for the author.
- Storage: one JSON document, validated against `schema/timeline.schema.json` (JSON Schema draft-07).
- Typed event IDs: `T0`–`Tn`, `pivot`, `control`, `submission`, `publication`, `milestone`. Invalid or duplicate IDs are rejected at the CLI boundary.
- Metrics and evidence: free-form key/value pairs attached to an event (e.g., `z_score_combined`, `mi_shared`, `shots`, `backend`, `job_ids`, `git_commit`, `data_links`, `code_links`), so that quantitative results of a physics experiment can be anchored to the event. URIs, finite numbers, and non-negative shot counts are validated.
- Exporters: LaTeX table (`--format latex`), Markdown, standalone HTML, schema.org JSON-LD (`Dataset` + `Event`), W3C PROV-O, RO-Crate 1.3, CSV, and TikZ Gantt.
- Engineering trade-off: **simplicity over power** — no database, no cloud, no lock-in; a single file readable by any JSON parser, diffable in `git`, durable across decades.

# Research Impact Statement

This tool was used inside the N47Lab research program on sub-planckian phase-imprint dark-matter candidates explored with phase-anchored state multiplexing (PASM) on IBM Quantum hardware — to record the full process: the first AI interaction that designed the protocol (T0), the first commit with 14 QPU experiments and combined significance (Z > 50 sigma), the replica study (Z = 39.6 sigma), the phi-scan pivot, the witness control (no signal), the QST/discord checks, the distance-independence extension (Z = 34 sigma), the QPU scaling limit (3-qubit peak), and the first JOSS submission (2026-08-07). The resulting timeline (`example/timeline.json`) is the authoritative process record of that research, archived with the repository in Software Heritage (snapshot `swh:1:snp:6757d33a1765a99d106685de0d210cd9a6027974`), and intended as a reusable, tested product for other groups. The project is also under pyOpenSci peer review (submission #338).

# AI Usage Disclosure

This project used AI assistance during script development and documentation drafting (June–August 2026). All AI-assisted outputs were reviewed line-by-line by the human author; algorithmic behavior is covered by the test suite in `tests/` and by CI. The design decisions (schema, event types, export contracts, `ai_role` semantics) were made by the human author, with AI as a cognitive prosthesis.

# Installation

```bash
pip install research-timeline
# or from source:
pip install git+https://github.com/Strugiss/research-timeline.git
```

# Usage

```bash
# Initialize a timeline
research-timeline init --name "My Project" --desc "My research" --author "Jane Doe" --output timeline.json

# Log a typed event with metrics and evidence
research-timeline log T1 --type T1 --desc "First QPU run" --z-combined 50.0 \
  --git-commit c3ddc4a --job-ids abc,def --backend ibm_kingston --file timeline.json

# Edit, list, export, validate
research-timeline edit T1 --desc "First QPU run (replicated)" --file timeline.json
research-timeline list --metrics --file timeline.json
research-timeline export --format latex -o timeline.tex --file timeline.json
research-timeline export --format ro-crate -o ro-crate-metadata.json --file timeline.json
research-timeline validate --file timeline.json
```

# Testing

```bash
pip install -e ".[dev]"
pytest tests/ -v       # 60 tests
```

# References

- Baker, M. (2016) "1,500 scientists lift the lid on reproducibility", Nature 533, 452–454. doi:10.1038/533452a
- Zenodo archive: concept DOI 10.5281/zenodo.23247546 (v0.4.0: 10.5281/zenodo.24844337)
- Software Heritage archive: `swh:1:snp:6757d33a1765a99d106685de0d210cd9a6027974`
- pyOpenSci review: https://github.com/pyOpenSci/software-submission/issues/338
- N47Lab research program (PASM): https://github.com/Strugiss/N47Lab-QuantumResearch
- JSON Schema draft-07: https://json-schema.org
- RO-Crate 1.3: https://w3id.org/ro/crate/1.3
- W3C PROV-O: https://www.w3.org/TR/prov-o/
