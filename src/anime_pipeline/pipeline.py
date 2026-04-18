from anime_pipeline.diffusion.generator import Generator
from anime_pipeline.evaluation.ranker import Ranker
from anime_pipeline.llm.judge import Judge
from anime_pipeline.llm.planner import Planner
from anime_pipeline.llm.refiner import Refiner
from anime_pipeline.orchestration.workflow import Workflow


def build_workflow(
    output_dir: str,
    style_template: str,
    negative_prompt: str,
    min_accept_score: float = 0.80,
) -> Workflow:
    """Assemble and return a fully wired Workflow instance."""
    return Workflow(
        planner=Planner(style_template=style_template, negative_prompt=negative_prompt),
        generator=Generator(output_dir=output_dir),
        judge=Judge(),
        refiner=Refiner(),
        ranker=Ranker(),
        min_accept_score=min_accept_score,
    )
