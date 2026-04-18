from anime_pipeline.llm.planner import Planner


def test_planner_builds_spec():
    planner = Planner("anime style", "bad anatomy")
    spec = planner.build_spec("girl in city")
    assert spec.subject == "girl in city"
    assert spec.style == "anime style"
    assert spec.negative_prompt == "bad anatomy"


def test_planner_has_default_fields():
    planner = Planner("anime style", "bad anatomy")
    spec = planner.build_spec("hero on rooftop")
    assert spec.pose
    assert spec.expression
    assert spec.outfit
    assert spec.background
    assert spec.lighting
    assert spec.camera
