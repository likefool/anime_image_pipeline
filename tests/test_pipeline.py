import tempfile

from anime_pipeline.pipeline import build_workflow


def test_build_workflow_returns_workflow():
    with tempfile.TemporaryDirectory() as tmpdir:
        wf = build_workflow(tmpdir, "anime style", "bad anatomy")
    assert wf is not None


def test_workflow_run_returns_path_and_score():
    with tempfile.TemporaryDirectory() as tmpdir:
        wf = build_workflow(tmpdir, "anime style", "bad anatomy")
        best_path, score = wf.run("anime girl in a rainy city", refinements=0)

    assert isinstance(best_path, str)
    assert 0.0 <= score.total <= 1.0


def test_workflow_run_with_refinement():
    with tempfile.TemporaryDirectory() as tmpdir:
        wf = build_workflow(tmpdir, "anime style", "bad anatomy")
        best_path, score = wf.run("mage casting a spell", refinements=1)

    assert best_path
    assert score is not None
