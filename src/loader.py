

from pathlib import Path
import conllu


_PROTECTED_STEM = "TEST_DO_NOT_USE_UNTIL_FINAL"


def load_conllu(path: str, filter_punct: bool = True) -> list:
    path = Path(path)
    if _PROTECTED_STEM in path.stem:
        raise ValueError(
            f"Refusing to load protected test file: {path.name}\n"
            "Run the test split exactly once at the end (Phase 3).\n"
            "Use the dev split for all development and debugging."
        )

    sentences = []
    with open(path, encoding="utf-8") as f:
        for token_list in conllu.parse_incr(f):
            tokens = []
            for tok in token_list:
                
                if isinstance(tok["id"], tuple):
                    continue
              
                if isinstance(tok["id"], float):
                    continue
                
                if filter_punct and tok.get("upos") == "PUNCT":
                    continue
                tokens.append({
                    "id":     tok["id"],
                    "form":   tok["form"],
                    "upos":   tok["upos"],
                    "head":   tok["head"],
                    "deprel": _basic_deprel(tok["deprel"]),
                })
            if tokens:
                sentences.append({"tokens": tokens, "meta": token_list.metadata})
    return sentences


def sentence_text(sentence: dict) -> str:
    return sentence["meta"].get("text", " ".join(t["form"] for t in sentence["tokens"]))


def sentence_count(path: str) -> int:
    path = Path(path)
    if _PROTECTED_STEM in path.stem:
        raise ValueError(f"Protected test file: {path.name}")
    count = 0
    with open(path, encoding="utf-8") as f:
        for _ in conllu.parse_incr(f):
            count += 1
    return count


def _basic_deprel(deprel: str) -> str:
    if deprel is None:
        return "_"
    return deprel.split(":")[0]
