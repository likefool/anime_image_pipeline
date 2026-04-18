from dataclasses import dataclass, field
from typing import Any


@dataclass
class AnimePromptSpec:
    subject: str
    pose: str
    expression: str
    outfit: str
    background: str
    lighting: str
    camera: str
    style: str
    negative_prompt: str


@dataclass
class GenerationResult:
    image_paths: list[str]
    seeds: list[int]
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class JudgeScore:
    adherence: float
    aesthetic: float
    anatomy: float
    style: float
    total: float
    feedback: str = ""


@dataclass
class PipelineResult:
    spec: AnimePromptSpec
    best_image_path: str
    scores: list[JudgeScore]
    metadata: dict[str, Any] = field(default_factory=dict)
