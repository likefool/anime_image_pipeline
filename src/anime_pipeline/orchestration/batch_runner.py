from anime_pipeline.orchestration.workflow import Workflow
from anime_pipeline.schemas import JudgeScore


class BatchRunner:
    """Runs the workflow over a list of prompts and returns all results."""

    def __init__(self, workflow: Workflow) -> None:
        self.workflow = workflow

    def run(self, prompts: list[str]) -> list[tuple[str, tuple[str, JudgeScore]]]:
        results: list[tuple[str, tuple[str, JudgeScore]]] = []
        for prompt in prompts:
            results.append((prompt, self.workflow.run(prompt)))
        return results
