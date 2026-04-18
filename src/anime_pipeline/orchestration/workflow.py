from anime_pipeline.diffusion.generator import Generator
from anime_pipeline.evaluation.ranker import Ranker
from anime_pipeline.llm.judge import Judge
from anime_pipeline.llm.planner import Planner
from anime_pipeline.llm.refiner import Refiner
from anime_pipeline.schemas import JudgeScore


class Workflow:
    """End-to-end pipeline: plan → generate → judge → refine → rank."""

    def __init__(
        self,
        planner: Planner,
        generator: Generator,
        judge: Judge,
        refiner: Refiner,
        ranker: Ranker,
        min_accept_score: float = 0.80,
    ) -> None:
        self.planner = planner
        self.generator = generator
        self.judge = judge
        self.refiner = refiner
        self.ranker = ranker
        self.min_accept_score = min_accept_score

    def run(self, user_prompt: str, refinements: int = 1) -> tuple[str, JudgeScore]:
        spec = self.planner.build_spec(user_prompt)
        result = self.generator.generate(spec)
        scores = [self.judge.score(path, spec) for path in result.image_paths]
        best_path, best_score = self.ranker.select_best(result.image_paths, scores)

        current_spec = spec
        current_best = best_path
        current_score = best_score

        for _ in range(refinements):
            if current_score.total >= self.min_accept_score:
                break
            current_spec = self.refiner.improve(current_spec, current_score.feedback)
            result = self.generator.generate(current_spec)
            scores = [self.judge.score(path, current_spec) for path in result.image_paths]
            current_best, current_score = self.ranker.select_best(result.image_paths, scores)

        return current_best, current_score
