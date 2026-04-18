from anime_pipeline.schemas import AnimePromptSpec, JudgeScore


class Judge:
    """Scores a generated image against the prompt spec using a multimodal LLM."""

    def score(self, image_path: str, spec: AnimePromptSpec) -> JudgeScore:
        # Replace with a real multimodal LLM scoring call.
        return JudgeScore(
            adherence=0.8,
            aesthetic=0.8,
            anatomy=0.8,
            style=0.8,
            total=0.8,
            feedback="Looks acceptable.",
        )
