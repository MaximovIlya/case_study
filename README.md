# Case Study 5.5 — Comparing Transition-Based and Graph-Based Dependency Parsers

**NLP 2026 University Course**

## Overview

Empirical comparison of two dependency parsing paradigms on UD English-EWT:

| Model | Paradigm | Algorithm |
|-------|----------|-----------|
| spaCy `en_core_web_trf` | Transition-based | Arc-eager (greedy, left-to-right) |
| Supar `biaffine-dep-en` | Graph-based | Biaffine attention + MST/Eisner |

Metrics reported: **UAS** and **LAS** (official CoNLL 2018 scorer), inference throughput (sentences/sec), peak memory.

---

## Setup

### 1. Python environment

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_trf
```

### 2. Official eval script

```bash
python eval/download_eval_script.py
```

### 3. Dataset

```bash
git clone --depth 1 https://github.com/UniversalDependencies/UD_English-EWT.git data/UD_English-EWT
```

See `data/README.md` for details and the test-split guard.

---

## Running the project

Run notebooks in order:

| Notebook | Content |
|----------|---------|
| `notebooks/00_data_exploration.ipynb` | Load data, distributions, displaCy trees |
| `notebooks/01_spacy_baseline.ipynb`  | spaCy inference + UAS/LAS evaluation |
| `notebooks/02_supar_baseline.ipynb`  | Supar inference + UAS/LAS evaluation |
| `notebooks/03_speed_memory.ipynb`    | Throughput & memory benchmarks |
| `notebooks/04_error_analysis.ipynb`  | Error breakdown by length, arc, deprel |
| `notebooks/05_summary_figures.ipynb` | 300 DPI poster figures |



---

## Running tests

```bash
pytest tests/ -v
```

Tests cover `src/loader.py` (CoNLL-U loading, MWT filtering, PUNCT exclusion, protected-file guard) and `src/benchmark.py` (timing protocol, batch modes).

---

## Project structure

```
.
├── data/
│   ├── README.md                       # Dataset download instructions
│   └── UD_English-EWT/                 # Downloaded corpus
│       ├── en_ewt-ud-train.conllu
│       ├── en_ewt-ud-dev.conllu
│       └── en_ewt-ud-test.conllu
├── eval/
│   ├── download_eval_script.py         # Downloads conll18_ud_eval.py
│   └── conll18_ud_eval.py              # Official CoNLL 2018 scorer (downloaded)
├── figures/                            # Generated plots (300 DPI)
├── notebooks/
│   ├── 00_data_exploration.ipynb
│   ├── 01_spacy_baseline.ipynb
│   ├── 02_supar_baseline.ipynb
│   ├── 03_speed_memory.ipynb
│   ├── 04_error_analysis.ipynb
│   └── 05_summary_figures.ipynb
├── results/                            # JSON metrics + CSVs
├── src/
│   ├── loader.py                       # CoNLL-U loading utility
│   ├── evaluator.py                    # Delegates to official eval script
│   └── benchmark.py                   # Timing + memory profiling
├── tests/
│   ├── test_loader.py
│   └── test_benchmark.py
└── requirements.txt
```

---

## Expected results (reference)

| Model | UAS | LAS | SPS (bs=1) | SPS (bs=32) |
|-------|-----|-----|-----------|------------|
| spaCy arc-eager | ~90 | ~87 | ~50 | ~200 |
| Supar biaffine  | ~93 | ~91 | ~20 | ~150 |

*Actual numbers depend on hardware. GPU will substantially increase Supar throughput.*

---

## Key design decisions

- **Gold tokenisation**: both parsers receive UD gold tokens via `Doc.from_words()` (spaCy) and direct word lists (Supar) — no retokenisation mismatch.
- **PUNCT exclusion**: standard for UD evaluation; handled in `src/loader.py`.
- **Official scorer only**: `src/evaluator.py` delegates to `conll18_ud_eval.py` via subprocess — no hand-rolled UAS/LAS.
- **Dual-layer memory**: tracemalloc (Python allocations) + psutil RSS delta (OS view).
- **Test split guard**: `src/loader.py` raises `ValueError` if you try to open a file containing `TEST_DO_NOT_USE_UNTIL_FINAL` in its name.

---

## Deliverables

- GitHub repository with all notebooks in runnable state
- PDF poster with Figures 1–4 from `notebooks/05_summary_figures.ipynb`
