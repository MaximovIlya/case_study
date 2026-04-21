

import subprocess
import sys
import re
import tempfile
from pathlib import Path
from typing import Union

_EVAL_SCRIPT = Path(__file__).parent.parent / "eval" / "conll18_ud_eval.py"


def evaluate_files(gold_path: str, pred_path: str) -> dict:
    
    if not _EVAL_SCRIPT.exists():
        raise FileNotFoundError(
            f"Official eval script not found: {_EVAL_SCRIPT}\n"
            "Download it from:\n"
            "  https://github.com/ufal/conll18-ud-evaluation/raw/master/conll18_ud_eval.py\n"
            "and place it in the eval/ directory."
        )

    result = subprocess.run(
        [sys.executable, str(_EVAL_SCRIPT), "-v", str(gold_path), str(pred_path)],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"Eval script failed (exit {result.returncode}):\n{result.stderr}"
        )
    return _parse_eval_output(result.stdout)


def evaluate_sentences(gold_sentences: list, pred_sentences: list) -> dict:
    
    if len(gold_sentences) != len(pred_sentences):
        raise ValueError(
            f"Sentence count mismatch: gold={len(gold_sentences)}, pred={len(pred_sentences)}"
        )
    with tempfile.TemporaryDirectory() as tmp:
        gold_path = Path(tmp) / "gold.conllu"
        pred_path = Path(tmp) / "pred.conllu"
        _write_conllu(gold_sentences, gold_path)
        _write_conllu(pred_sentences, pred_path)
        metrics = evaluate_files(str(gold_path), str(pred_path))
    metrics["n_sentences"] = len(gold_sentences)
    metrics["n_tokens"] = sum(len(s["tokens"]) for s in gold_sentences)
    return metrics


def _parse_eval_output(stdout: str) -> dict:
    metrics = {}

    uas_match = re.search(r"UAS\s*\|\s*([\d.]+)", stdout)
    las_match = re.search(r"LAS\s*\|\s*([\d.]+)", stdout)
    sent_match = re.search(r"Sentences\s*\|\s*(\d+)", stdout)
    tok_match  = re.search(r"Tokens\s*\|\s*(\d+)", stdout)

    if not uas_match or not las_match:
        raise ValueError(
            f"Could not parse UAS/LAS from eval output:\n{stdout[:500]}"
        )

    metrics["UAS"] = float(uas_match.group(1))
    metrics["LAS"] = float(las_match.group(1))
    metrics["n_sentences"] = int(sent_match.group(1)) if sent_match else -1
    metrics["n_tokens"]    = int(tok_match.group(1))  if tok_match  else -1
    return metrics


def _write_conllu(sentences: list, path: Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for sent in sentences:
            text = sent.get("meta", {}).get("text", "")
            if text:
                f.write(f"# text = {text}\n")
            id_map = {tok["id"]: i + 1 for i, tok in enumerate(sent["tokens"])}
            for new_id, tok in enumerate(sent["tokens"], start=1):
                head = tok.get("head", 0) or 0
                new_head = 0 if head == 0 else id_map.get(head, 0)
                deprel = tok.get("deprel", "_") or "_"
                f.write(
                    f"{new_id}\t{tok['form']}\t_\t"
                    f"{tok.get('upos','_')}\t_\t_\t"
                    f"{new_head}\t{deprel}\t_\t_\n"
                )
            f.write("\n")
