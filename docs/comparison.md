# Comparison and standards

This page answers two questions that come up in peer review: how
`research-timeline` relates to existing tools, and which standards it speaks.
The comparison is at the level of **categories**, not a feature-by-feature
scoreboard; verify the current feature set of each tool before citing it.

## Where it sits

`research-timeline` is a **process record**, not a task manager, an experiment
tracker, a notebook, or a timeline drawing tool. It stores the research
narrative as a typed, schema-validated JSON file that lives next to the code
and exports to paper- and archive-oriented formats.

| Category | Examples | What it records | Typed research phases | Structured evidence | Schema validation | Paper/archive exports | AI-role disclosure | Offline / git-native |
|---|---|---|---|---|---|---|---|---|
| Notes and task tools | Notion, Obsidian, Logseq, Trello | notes, tasks, boards | no | free text | no | no | no | mixed |
| Experiment trackers | Weights & Biases, MLflow, DVC | runs, artifacts, metrics | no | run metadata | no | no | no | mixed |
| Notebooks | Jupyter, Quarto | narrative and code | no | free text | no | no | no | yes |
| Electronic lab notebooks | ELN platforms, Code Ocean | lab records, environments | no | platform-specific | no | no | no | usually cloud |
| Timeline generators | fishbone/TikZ/Gantt generators, project planners | visuals and plans | no | no | no | visual only | no | yes |
| **research-timeline** | this project | **process events with metrics and evidence** | **yes** (`T0`…`Tn`, `pivot`, `control`, `submission`, `publication`, `milestone`) | **git commits, job IDs, data/code links** | **JSON Schema draft-07** | **LaTeX, Markdown, HTML, JSON-LD, PROV-O, RO-Crate, CSV, Gantt** | **yes** (`ai_role`) | **yes** |

## Standards

| Standard | How it is used |
|---|---|
| **JSON Schema draft-07** | `schema/timeline.schema.json` validates the timeline; `validate` adds checks draft-07 cannot express (duplicate IDs, `end_date >= date`, URIs, finite/non-negative metrics) |
| **ISO 8601** | event dates and optional `end_date` |
| **ORCID** | author identifier, validated as a URI |
| **DOI** | Zenodo archives; concept DOI `10.5281/zenodo.23247546` |
| **schema.org** | `--format jsonld`: root `Dataset`, events as `Event`, ORCID in `sameAs`, metrics as `PropertyValue` |
| **W3C PROV-O** | `--format prov`: `prov:Activity` with `xsd:dateTime`, `prov:used`, `prov:wasInformedBy`, `prov:Bundle` |
| **RO-Crate 1.3** | `--format ro-crate`: `ro-crate-metadata.json`, root `Dataset`, `hasPart` events, author/ORCID |
| **Software Heritage** | repository snapshots and SWHID citations |
| **CITATION.cff** | machine-readable citation metadata |

## What it deliberately does not do

- No database, server, dashboard, or multi-user sync: one JSON file, versioned
  with the project.
- No live experiment control and no replacement for an ELN: it records what
  happened and why, not the instrument state.
- No automatic web lookup: validation is local and deterministic.
- No claim of uniqueness: the tool differs by design, not by existence.

## Related projects

The README and `docs/about.md` describe the positioning in the research
workflow. For the JOSS/pyOpenSci reviews, the relevant point is that the
project records **researcher-level process events with verifiable evidence**,
which general-purpose trackers and timeline generators do not model.
