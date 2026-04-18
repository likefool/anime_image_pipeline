from anime_pipeline.schemas import AnimePromptSpec


class Refiner:
    """Applies LLM-guided feedback to produce an improved AnimePromptSpec."""

    def improve(self, spec: AnimePromptSpec, feedback: str) -> AnimePromptSpec:
        # Replace with a real LLM call to incorporate feedback into the spec.
        return AnimePromptSpec(
            subject=spec.subject,
            pose=spec.pose,
            expression=spec.expression,
            outfit=spec.outfit,
            background=spec.background,
            lighting=spec.lighting,
            camera=spec.camera,
            style=spec.style,
            negative_prompt=(
                ", ".join(filter(None, [spec.negative_prompt, feedback.strip()]))
            ),
        )
