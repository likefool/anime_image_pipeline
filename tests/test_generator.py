import tempfile
from pathlib import Path

from anime_pipeline.diffusion.generator import Generator
from anime_pipeline.llm.planner import Planner


def test_generator_creates_files():
    planner = Planner("anime style", "bad anatomy")
    spec = planner.build_spec("warrior in snow")

    with tempfile.TemporaryDirectory() as tmpdir:
        generator = Generator(output_dir=tmpdir)
        result = generator.generate(spec, num_images=2)

    assert len(result.image_paths) == 2
    assert len(result.seeds) == 2


def test_generator_metadata_contains_prompt():
    planner = Planner("anime style", "bad anatomy")
    spec = planner.build_spec("warrior in snow")

    with tempfile.TemporaryDirectory() as tmpdir:
        generator = Generator(output_dir=tmpdir)
        result = generator.generate(spec, num_images=1)

    assert "prompt" in result.metadata
    assert "negative_prompt" in result.metadata
