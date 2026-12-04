## Research Timeline

| Phase | Date | Event | Metrics | Evidence |
|-------|------|-------|---------|----------|
| T0 | 2026-06-06 | First AI interaction: setup, theory, protocol design |  |  |
| T1 | 2026-07-31 | First commit: 14 QPU experiments, weighted combined Z > 50 sigma | z_score_combined=50.0, experiments=14, backend=ibm_marrakesh | git c3ddc4a; jobs: marrakesh-pasm-1 |
| T2 | 2026-08-04 | Replica 10x: Z = 39.6 sigma, shared MI 0.063 +/- 0.005 | z_score_combined=39.6, mi_shared=0.063, mi_shared_error=0.005 | jobs: marrakesh-replica-10x |
| pivot | 2026-08-04 | Switch to phi-decoupling scan: MI modulated by phi, peak at pi | mi_peak=0.047, mi_peak_error=0.004 | backend: ibm_kingston |
| control | 2026-08-05 | Witness control: MI = 0.00013 (zero), cross-check with DISCORD/QST | mi_witness=0.00013, mi_qst_discord=0.728 | jobs: kingston-witness-1, marrakesh-witness-2 |
| milestone | 2026-08-06 | Scaling study: MI peaks at 3 qubits (0.159) and remains distance-independent | mi_3q=0.159, z_distance=34.0 | git pasm-exp |
| submission | 2026-08-07 | Submitted to JOSS (paper.md + this timeline as research provenance) |  | data: https://github.com/Strugiss/research-timeline |
| T3 | 2026-08-09 | Manuscript submitted to Physical Review Letters (Letter): 'Observation of a Classical Prethermal Discrete Time Crystal on a Superconducting Quantum Processor via Phase-Anchored State Multiplexing' | n_experiments=14, z_combined=50.0, n_figures=2, manuscript_pages=3, supplemental_pages=2 | data: https://github.com/Strugiss/pasm-experiments, https://doi.org/10.5281/zenodo.21830151, https://doi.org/10.5281/zenodo.21855879; manuscript_id: es2026aug09_746; section: L0-04D; type: EX+TH |
| T4 | 2026-08-10 | research-timeline submitted for pyOpenSci peer review (issue #338): first software peer-review submission of the tool itself | version=0.2.3, code_lines=465, test_count=14 | data: https://doi.org/10.5281/zenodo.21855315; code: https://github.com/Strugiss/research-timeline; issue_link: https://github.com/pyOpenSci/software-submission/issues/338 |