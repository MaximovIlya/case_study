

import time
import tracemalloc
import statistics
import psutil
import os
from typing import Callable, Any


def run_benchmark(
    fn: Callable,
    sentences: list,
    n_warmup: int = 1,
    n_runs: int = 5,
    batch_size: int = 1,
    label: str = "parser",
) -> dict:
    
    n = len(sentences)
    if n == 0:
        raise ValueError("sentences list is empty")

   
    for _ in range(n_warmup):
        _run_batched(fn, sentences, batch_size)

    
    sps_values = []
    for _ in range(n_runs):
        t0 = time.perf_counter()
        _run_batched(fn, sentences, batch_size)
        elapsed = time.perf_counter() - t0
        sps_values.append(n / elapsed)

    mean_sps = statistics.mean(sps_values)
    std_sps  = statistics.stdev(sps_values) if len(sps_values) > 1 else 0.0

   
    proc = psutil.Process(os.getpid())
    rss_before = proc.memory_info().rss

    tracemalloc.start()
    _run_batched(fn, sentences, batch_size)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    rss_after = proc.memory_info().rss

    return {
        "label":              label,
        "n_sentences":        n,
        "batch_size":         batch_size,
        "n_warmup":           n_warmup,
        "n_runs":             n_runs,
        "mean_sps":           round(mean_sps, 2),
        "std_sps":            round(std_sps, 2),
        "min_sps":            round(min(sps_values), 2),
        "max_sps":            round(max(sps_values), 2),
        "mean_latency_ms":    round(1000 / mean_sps, 3),
        "peak_tracemalloc_mb": round(peak_bytes / 1e6, 2),
        "peak_rss_mb":        round(max(0.0, rss_after - rss_before) / 1e6, 2),
    }


def benchmark_by_length(
    fn: Callable,
    sentences: list,
    bins: list = None,
    n_warmup: int = 1,
    n_runs: int = 3,
    label: str = "parser",
) -> dict:
    if bins is None:
        bins = [(1, 10), (11, 20), (21, 30), (31, 9999)]

    results = {}
    for lo, hi in bins:
        bucket = [s for s in sentences if lo <= _sent_len(s) <= hi]
        if not bucket:
            continue
        bin_label = f"{lo}-{hi}" if hi < 9999 else f"{lo}+"
        results[bin_label] = run_benchmark(
            fn, bucket,
            n_warmup=n_warmup,
            n_runs=n_runs,
            batch_size=1,
            label=f"{label} len={bin_label}",
        )
    return results


def _run_batched(fn: Callable, sentences: list, batch_size: int) -> Any:
   
    results = []
    for i in range(0, len(sentences), batch_size):
        batch = sentences[i : i + batch_size]
        results.extend(fn(batch) if batch_size > 1 else [fn(batch)])
    return results


def _sent_len(sentence) -> int:
    
    if isinstance(sentence, dict):
        return len(sentence.get("tokens", []))
    if isinstance(sentence, str):
        return len(sentence.split())
    return len(sentence)
