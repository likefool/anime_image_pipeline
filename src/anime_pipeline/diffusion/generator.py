from pathlib import Path

from anime_pipeline.schemas import AnimePromptSpec, GenerationResult
from anime_pipeline.utils.prompt_utils import build_prompt


class Generator:
    """Generates candidate images from an AnimePromptSpec using a diffusion model."""

    def __init__(self, output_dir: str) -> None:
        self.output_dir = Path(output_dir)

    def generate(
        self,
        spec: AnimePromptSpec,
        num_images: int = 4,
        seeds: list[int] | None = None,
    ) -> GenerationResult:
        prompt = build_prompt(spec)
        seeds = seeds or list(range(num_images))
        image_paths: list[str] = []

        # Replace with real diffusion model inference.
        for i in range(num_images):
            path = self.output_dir / f"candidate_{i}.png"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()
            image_paths.append(str(path))

        return GenerationResult(
            image_paths=image_paths,
            seeds=seeds,
            metadata={"prompt": prompt, "negative_prompt": spec.negative_prompt},
        )
