"""Unit tests for src/loader.py."""

import pytest
import tempfile
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.loader import load_conllu, sentence_text, sentence_count, _basic_deprel


SAMPLE_CONLLU = """\
# text = The cat sat on the mat .
1\tThe\tthe\tDET\t_\t_\t2\tdet\t_\t_
2\tcat\tcat\tNOUN\t_\t_\t3\tnsubj\t_\t_
3\tsat\tsit\tVERB\t_\t_\t0\troot\t_\t_
4\ton\ton\tADP\t_\t_\t3\tobl\t_\t_
5\tthe\tthe\tDET\t_\t_\t6\tdet\t_\t_
6\tmat\tmat\tNOUN\t_\t_\t4\tnmod\t_\t_
7\t.\t.\tPUNCT\t_\t_\t3\tpunct\t_\t_

# text = Hello world !
1\tHello\thello\tINTJ\t_\t_\t0\troot\t_\t_
2\tworld\tworld\tNOUN\t_\t_\t1\tnsubj\t_\t_
3\t!\t!\tPUNCT\t_\t_\t1\tpunct\t_\t_

"""

MWT_CONLLU = """\
# text = Can't stop
1-2\tCan't\t_\t_\t_\t_\t_\t_\t_\t_
1\tCa\tcan\tAUX\t_\t_\t3\taux\t_\t_
2\tn't\tnot\tPART\t_\t_\t3\tadvmod\t_\t_
3\tstop\tstop\tVERB\t_\t_\t0\troot\t_\t_

"""


def write_tmp(content: str) -> Path:
    f = tempfile.NamedTemporaryFile(mode='w', suffix='.conllu',
                                    delete=False, encoding='utf-8')
    f.write(content)
    f.close()
    return Path(f.name)


class TestLoadConllu:
    def test_loads_sentences(self):
        path = write_tmp(SAMPLE_CONLLU)
        sents = load_conllu(str(path))
        assert len(sents) == 2

    def test_punct_excluded_by_default(self):
        path = write_tmp(SAMPLE_CONLLU)
        sents = load_conllu(str(path), filter_punct=True)
        forms = [t['form'] for t in sents[0]['tokens']]
        assert '.' not in forms

    def test_punct_included_when_disabled(self):
        path = write_tmp(SAMPLE_CONLLU)
        sents = load_conllu(str(path), filter_punct=False)
        forms = [t['form'] for t in sents[0]['tokens']]
        assert '.' in forms

    def test_mwt_tokens_excluded(self):
        path = write_tmp(MWT_CONLLU)
        sents = load_conllu(str(path), filter_punct=False)
        assert len(sents) == 1
        forms = [t['form'] for t in sents[0]['tokens']]
        assert "Can't" not in forms
        assert 'Ca' in forms

    def test_token_fields_present(self):
        path = write_tmp(SAMPLE_CONLLU)
        sents = load_conllu(str(path))
        tok = sents[0]['tokens'][0]
        for field in ('id', 'form', 'upos', 'head', 'deprel'):
            assert field in tok

    def test_protected_stem_raises(self):
        path = write_tmp(SAMPLE_CONLLU)
        protected = path.parent / 'TEST_DO_NOT_USE_UNTIL_FINAL_data.conllu'
        path.rename(protected)
        with pytest.raises(ValueError, match='protected'):
            load_conllu(str(protected))

    def test_meta_present(self):
        path = write_tmp(SAMPLE_CONLLU)
        sents = load_conllu(str(path))
        assert 'meta' in sents[0]


class TestSentenceText:
    def test_returns_metadata_text(self):
        path = write_tmp(SAMPLE_CONLLU)
        sents = load_conllu(str(path))
        text = sentence_text(sents[0])
        assert 'cat' in text

    def test_fallback_to_forms(self):
        sent = {'tokens': [{'form': 'Hello'}, {'form': 'world'}], 'meta': {}}
        assert 'Hello' in sentence_text(sent)


class TestBasicDeprel:
    def test_strips_subtype(self):
        assert _basic_deprel('nsubj:pass') == 'nsubj'

    def test_basic_unchanged(self):
        assert _basic_deprel('nsubj') == 'nsubj'

    def test_none_returns_underscore(self):
        assert _basic_deprel(None) == '_'


class TestSentenceCount:
    def test_count_matches_load(self):
        path = write_tmp(SAMPLE_CONLLU)
        assert sentence_count(str(path)) == 2
