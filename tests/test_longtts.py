import pytest
import ai.longtts as mod

CASES = [
    ("lts_semantic_split", (1,)),
    ("lts_param_snapshot", (1,)),
    ("lts_segment_retry", (1,)),
    ("lts_resume_played", (1,)),
    ("lts_chunk_disk", (1,)),
    ("lts_sample_align", (1,)),
    ("load_longtts", (1,)),
    ("build_longtts", (1,)),
    ("render_longtts", (1,)),
    ("validate_longtts", (1,)),
    ("metrics_longtts", (1,)),
    ("audit_longtts", (1,)),
    ("fallback_longtts", (1,)),
    ("determinism_longtts", (1,)),
    ("replay_longtts", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
