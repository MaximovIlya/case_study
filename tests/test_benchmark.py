"""Unit tests for src/benchmark.py."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.benchmark import run_benchmark, benchmark_by_length, _sent_len


def dummy_fn(batch):
    return [None] * len(batch)


SENTS = [
    {'tokens': [{'form': w} for w in 'The cat sat'.split()], 'meta': {}},
    {'tokens': [{'form': w} for w in 'Hello world'.split()], 'meta': {}},
    {'tokens': [{'form': w} for w in 'A very long example sentence here'.split()], 'meta': {}},
]


class TestRunBenchmark:
    def test_returns_expected_keys(self):
        result = run_benchmark(dummy_fn, SENTS, n_warmup=0, n_runs=2, batch_size=1)
        for key in ('mean_sps', 'std_sps', 'min_sps', 'max_sps',
                    'mean_latency_ms', 'peak_tracemalloc_mb', 'peak_rss_mb'):
            assert key in result

    def test_positive_sps(self):
        result = run_benchmark(dummy_fn, SENTS, n_warmup=0, n_runs=2)
        assert result['mean_sps'] > 0

    def test_raises_on_empty_sentences(self):
        import pytest
        with pytest.raises(ValueError):
            run_benchmark(dummy_fn, [], n_warmup=0, n_runs=1)

    def test_batch_mode(self):
        result = run_benchmark(dummy_fn, SENTS, n_warmup=0, n_runs=2, batch_size=2)
        assert result['batch_size'] == 2

    def test_n_sentences_correct(self):
        result = run_benchmark(dummy_fn, SENTS, n_warmup=0, n_runs=2)
        assert result['n_sentences'] == len(SENTS)


class TestBenchmarkByLength:
    def test_returns_dict_of_results(self):
        results = benchmark_by_length(
            dummy_fn, SENTS,
            bins=[(1, 3), (4, 99)],
            n_warmup=0, n_runs=2,
        )
        assert isinstance(results, dict)
        for v in results.values():
            assert 'mean_sps' in v

    def test_skips_empty_bins(self):
        results = benchmark_by_length(
            dummy_fn, SENTS,
            bins=[(100, 200)],  # no sentences this long
            n_warmup=0, n_runs=2,
        )
        assert results == {}


class TestSentLen:
    def test_dict_format(self):
        sent = {'tokens': [{'form': 'a'}, {'form': 'b'}]}
        assert _sent_len(sent) == 2

    def test_string_format(self):
        assert _sent_len('hello world') == 2

    def test_list_format(self):
        assert _sent_len(['a', 'b', 'c']) == 3
