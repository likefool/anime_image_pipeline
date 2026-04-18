from anime_pipeline.schemas import JudgeScore


class Ranker:
    """Selects the best image from a set of scored candidates."""

    def select_best(
        self,
        image_paths: list[str],
        scores: list[JudgeScore],
    ) -> tuple[str, JudgeScore]:
        if not image_paths or not scores:
            raise ValueError("image_paths and scores must be non-empty")
        best_idx = max(range(len(scores)), key=lambda i: scores[i].total)
        return image_paths[best_idx], scores[best_idx]
