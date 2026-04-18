from anime_pipeline.schemas import AnimePromptSpec


class Planner:
    """Builds a structured AnimePromptSpec from a free-form user prompt."""

    def __init__(self, style_template: str, negative_prompt: str) -> None:
        self.style_template = style_template
        self.negative_prompt = negative_prompt

    def build_spec(self, user_prompt: str) -> AnimePromptSpec:
        # Replace with a real LLM call to decompose the user prompt.
        return AnimePromptSpec(
            subject=user_prompt,
            pose="dynamic but natural pose",
            expression="confident and expressive",
            outfit="stylish anime outfit",
            background="beautiful detailed background",
            lighting="cinematic lighting",
            camera="medium shot, slight low angle",
            style=self.style_template,
            negative_prompt=self.negative_prompt,
        )
