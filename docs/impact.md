# Impact and growth

Snapshot of the public metrics on **2026-12-04**. These numbers are a
monitoring aid, not a measure of quality; they are volatile and incomplete
(especially software citations).

## PyPI — `research-timeline`

| Metric | Value |
|---|---|
| Downloads without mirrors (2026-08-09 → 2026-12-03) | **834** |
| Downloads including mirrors | 3,974 |
| Last day / week / month | 2 / 10 / **40** |
| Current version | 0.4.0 (2026-12-04) |

`pypistats` does not break downloads down by version. The without-mirrors
figure is the conservative one; the including-mirrors figure is inflated by
CI and mirror traffic.

## Zenodo

| Record | Version | Date | Views | Downloads |
|---|---|---|---|---|
| 24844337 | research-timeline 0.4.0 | 2026-12-04 | 29 | 1 |
| 24843698 | research-timeline 0.3.2 | 2026-12-04 | 29 | 1 |
| 24843454 | research-timeline 0.3.1 | 2026-12-04 | 29 | 1 |
| 23247547 | research-timeline 0.3.0 | 2026-10-08 | 29 | 1 |
| 21862618 | research-timeline 0.2.3 | 2026-08-09 | 137 | 17 |
| 21855315 | research-timeline 0.2.0 | 2026-08-08 | 137 | 17 |
| 21893741 | duplicate 0.2.0 | 2026-08-11 | 26 | 4 |
| 21938548 | PRL preprint | 2026-08-14 | 35 | 32 |
| 21893791 | π-echo dossier | 2026-08-11 | 12 | 33 |
| 21856082 | N47Lab-QuantumResearch | 2026-08-09 | 74 | 9 |
| 21830154 | N47Lab | 2026-08-06 | 22 | 1 |
| 21830151 | pasm-experiments | 2026-08-06 | 48 | 0 |

**Family totals** (counting each version family once, because Zenodo shares
the counter across versions): **383 views · 97 downloads**. Summing every row
would double-count the 0.3.x/0.4.0 and 0.2.x families.

## GitHub

| Repository | Stars | Forks | Open issues | Watchers |
|---|---|---|---|---|
| research-timeline | 0 | 0 | 0 | 0 |
| N47Lab | 0 | 0 | 0 | 0 |
| N47Lab-QuantumResearch | 0 | 0 | 0 | 0 |
| pasm-experiments | 0 | 0 | 0 | 0 |

## Citations (OpenAlex)

| Work | Type | Citations |
|---|---|---|
| research-timeline (concept `10.5281/zenodo.21830094`) | software | **2** |
| research-timeline 0.3.0 (`10.5281/zenodo.23247546`) | software | 0 |
| research-timeline v0.2.0 duplicate (`10.5281/zenodo.21893740`) | software | 0 |
| PRL preprint (`10.5281/zenodo.21938547`) | preprint | **2** |

> **Correction.** An earlier internal report said 8 citations for
> `research-timeline`. The OpenAlex data on 2026-12-04 shows **2** for the
> software and **2** for the PRL preprint. The 8 figure is not confirmed by any
> work and should not be repeated.

## What would move the needle

1. **JOSS 2027.** The first submission (`openjournals/joss-reviews#11102`) was
   closed on 2026-08-07. The public-history window opens around February 2027.
   Before resubmitting: freeze `paper.md` at the current release, collect
   external use, and decide whether the case is strong enough.
2. **A citable methods/software paper.** JORS or SoftwareX are alternatives if
   JOSS does not fit; both have costs (JORS APC £471; SoftwareX APC $1,560 with
   waiver).
3. **Use in the N47Lab paper(s).** Cite the concept DOI in the software
   availability statement of the PASM/PRL work.
4. **Comparison page.** Make the "how it compares" answer easy to find; this
   was an open item in the pyOpenSci review.
5. **Quarterly monitoring.** Re-run the same queries (PyPI, Zenodo, OpenAlex,
   GitHub) and update this page; do not compare numbers collected with
   different mirror settings.

## JOSS timeline

| Date | Action |
|---|---|
| 2026-08-07 | First JOSS submission closed |
| 2027-01 | Freeze the paper, collect impact evidence, ask for external feedback |
| 2027-02 | Resubmission window opens (~6 months of public history) |
| 2027-02/03 | Resubmit only if the software and impact case are solid |

## Caveats

- **PyPI**: `pypistats` is not an official PyPI service; mirrors and CI inflate
  the including-mirrors count.
- **Zenodo**: versions of the same concept share view/download counters; do not
  sum them.
- **OpenAlex**: software coverage is incomplete and DOI normalization can map a
  version DOI to the concept DOI.
- **GitHub**: stars and forks measure attention, not use; a single-maintainer
  project can be healthy with zero stars.
- **Software Heritage** archives the repository but exposes no view or citation
  metrics.
