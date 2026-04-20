# Dependency Parser Comparison

## What This Is

A research case study (NLP 2026, Case Study 5.5) comparing transition-based and graph-based dependency parsers on English text. The project runs controlled experiments with spaCy (transition-based, arc-eager) and Supar biaffine parser (graph-based) on the UD English-EWT dataset, evaluating accuracy, speed, and memory trade-offs. Deliverables are Jupyter notebooks and a PDF poster presented at the Final Exam.

## Core Value

A reproducible, well-documented experimental comparison that clearly answers: when should you choose a transition-based parser over a graph-based one, and why.

## Requirements

### Validated

(None yet — ship to validate)

### Active

- [ ] Baseline transition-based parser (spaCy) setup and evaluation on UD English-EWT
- [ ] Baseline graph-based parser (Supar biaffine) setup and evaluation on UD English-EWT
- [ ] Accuracy metrics: UAS and LAS on test split
- [ ] Speed benchmarks: inference latency and throughput (sentences/sec)
- [ ] Memory profiling: peak RAM usage during inference
- [ ] Error analysis: confusion patterns, long vs short sentences, OOV behavior
- [ ] Structured Jupyter notebooks with clear sections and commentary
- [ ] PDF poster: motivation, methodology, results, conclusions

### Out of Scope

- Training parsers from scratch — use pretrained models (scope is comparison, not training)
- Languages other than English — English-only for focused analysis
- Constituency parsing — dependency parsing only per case study spec
- Multilingual datasets — UD English-EWT only for v1

## Context

- Course: NLP 2026, university assignment
- Case study assigned from: `case_studies.md` in this repo
- Graded at Final Exam: 50% of final exam grade
- Assessment criteria: quality of experiments and whether results justify conclusions
- Dataset: Universal Dependencies English-EWT (CoNLL-U format, standard train/dev/test split)
- Libraries: spaCy (arc-eager transition-based), Supar (Dozat & Manning biaffine graph-based)

## Constraints

- **Deliverable**: GitHub repo with Jupyter notebooks + PDF poster — no web app, no production system
- **Scope**: 4–5 weeks of individual work
- **Compute**: CPU-feasible inference required (GPU optional for Supar training, not required since pretrained weights available)
- **Deadline**: Final Exam (date TBD)

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| spaCy for transition-based | Fast, well-documented, easy latency measurement, arc-eager is classic transition approach | — Pending |
| Supar biaffine for graph-based | State-of-the-art graph-based, clean Python API, Dozat & Manning 2017 standard | — Pending |
| UD English-EWT as dataset | Freely available, standard benchmark, CoNLL-U format, clean train/dev/test split | — Pending |
| Use pretrained models only | Scope is comparison, not training — training from scratch is out of 4-5 week scope | — Pending |

---
*Last updated: 2026-04-20 after initialization*

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `/gsd-transition`):
1. Requirements invalidated? → Move to Out of Scope with reason
2. Requirements validated? → Move to Validated with phase reference
3. New requirements emerged? → Add to Active
4. Decisions to log? → Add to Key Decisions
5. "What This Is" still accurate? → Update if drifted

**After each milestone** (via `/gsd-complete-milestone`):
1. Full review of all sections
2. Core Value check — still the right priority?
3. Audit Out of Scope — reasons still valid?
4. Update Context with current state
