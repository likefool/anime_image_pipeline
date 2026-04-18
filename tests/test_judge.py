from anime_pipeline.llm.judge import Judge
from anime_pipeline.llm.planner import Planner


def test_judge_returns_score():
    planner = Planner("anime style", "bad anatomy")
    spec = planner.build_spec("test subject")
    judge = Judge()
    score = judge.score("fake_path.png", spec)
    assert 0.0 <= score.total <= 1.0
    assert isinstance(score.feedback, str)


def test_judge_score_fields():
    planner = Planner("anime style", "bad anatomy")
    spec = planner.build_spec("test subject")
    judge = Judge()
    score = judge.score("fake_path.png", spec)
    assert hasattr(score, "adherence")
    assert hasattr(score, "aesthetic")
    assert hasattr(score, "anatomy")
    assert hasattr(score, "style")
