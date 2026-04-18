from anime_pipeline.schemas import AnimePromptSpec


def build_prompt(spec: AnimePromptSpec) -> str:
    """Concatenate non-empty spec fields into a single comma-separated prompt string."""
    parts = [
        spec.subject,
        spec.pose,
        spec.expression,
        spec.outfit,
        spec.background,
        spec.lighting,
        spec.camera,
        spec.style,
    ]
    return ", ".join(p for p in parts if p)
