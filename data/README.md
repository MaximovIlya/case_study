# Data

## UD English-EWT (Universal Dependencies English Web Treebank)

### Download

```bash
# Option 1 — direct from UD GitHub (recommended)
git clone --depth 1 https://github.com/UniversalDependencies/UD_English-EWT.git data/UD_English-EWT

# Option 2 — wget specific files
mkdir -p data/UD_English-EWT
BASE=https://raw.githubusercontent.com/UniversalDependencies/UD_English-EWT/master
wget -P data/UD_English-EWT $BASE/en_ewt-ud-train.conllu
wget -P data/UD_English-EWT $BASE/en_ewt-ud-dev.conllu
wget -P data/UD_English-EWT $BASE/en_ewt-ud-test.conllu
```

### Expected paths

| Split | Path |
|-------|------|
| Train | `data/UD_English-EWT/en_ewt-ud-train.conllu` |
| Dev   | `data/UD_English-EWT/en_ewt-ud-dev.conllu`   |
| Test  | `data/UD_English-EWT/en_ewt-ud-test.conllu`  |

### Statistics (reference)

| Split | Sentences | Tokens |
|-------|-----------|--------|
| Train | 12,543    | 204,585 |
| Dev   | 2,002     | 25,148  |
| Test  | 2,077     | 25,096  |

### Important

- **Do not** load or evaluate on the test split until the final phase.
  The loader (`src/loader.py`) will raise `ValueError` if you try to open
  a file whose name contains `TEST_DO_NOT_USE_UNTIL_FINAL`.
  Rename the test file to that prefix if you want the guard to fire:
  ```bash
  mv data/UD_English-EWT/en_ewt-ud-test.conllu \
     data/UD_English-EWT/TEST_DO_NOT_USE_UNTIL_FINAL_en_ewt-ud-test.conllu
  ```
- PUNCT tokens are excluded from UAS/LAS evaluation (UD standard).
- MWT (multi-word token) lines and empty nodes are stripped automatically.
