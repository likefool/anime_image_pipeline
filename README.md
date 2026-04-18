# Anime Image Generation Pipeline

Automatic anime image generation workflow using:

- **Multimodal LLM** for prompt planning and quality judging
- **Diffusion model** for image generation
- **Refinement loop** for iterative quality improvement

---

## Workflow

```
User Prompt
    │
    ▼
┌─────────┐     ┌───────────┐     ┌────────┐     ┌────────┐
│ Planner │────▶│ Generator │────▶│ Judge  │────▶│ Ranker │
└─────────┘     └───────────┘     └────────┘     └────────┘
                                       │
                                  score < threshold?
                                       │
                                  ┌────▼─────┐
                                  │ Refiner  │ (loop up to max_refinements)
                                  └──────────┘
```

1. **Planner** (`llm/planner.py`) — decomposes a free-form prompt into a structured `AnimePromptSpec`.
2. **Generator** (`diffusion/generator.py`) — produces N candidate images from the spec.
3. **Judge** (`llm/judge.py`) — scores each image with a multimodal LLM.
4. **Ranker** (`evaluation/ranker.py`) — selects the best-scoring candidate.
5. **Refiner** (`llm/refiner.py`) — applies judge feedback to improve the spec when the score is too low.

---

## Project Structure

```
anime_image_pipeline/
├── configs/
│   ├── default.yaml                  # Pipeline and generation settings
│   ├── models.yaml                   # LLM and diffusion model configuration
│   └── prompts/
│       ├── style_templates.yaml      # Reusable style prompt fragments
│       └── negative_prompts.yaml     # Negative prompt presets
├── data/
│   ├── inputs/                       # Optional source materials
│   ├── outputs/                      # Generated images
│   └── runs/                         # Per-run metadata JSON files
├── scripts/
│   ├── run_single.py                 # Run pipeline for a single prompt
│   ├── run_batch.py                  # Run pipeline over a list of prompts
│   └── export_results.py             # Export run metadata to a summary JSON
├── src/
│   └── anime_pipeline/
│       ├── __init__.py
│       ├── main.py                   # CLI entry point
│       ├── pipeline.py               # Workflow factory
│       ├── config.py                 # YAML config loader
│       ├── schemas.py                # Shared dataclasses
│       ├── logging_utils.py          # Logging setup
│       ├── llm/
│       │   ├── planner.py
│       │   ├── judge.py
│       │   └── refiner.py
│       ├── diffusion/
│       │   ├── generator.py
│       │   └── upscaler.py
│       ├── evaluation/
│       │   ├── ranker.py
│       │   └── metrics.py
│       ├── orchestration/
│       │   ├── workflow.py
│       │   └── batch_runner.py
│       └── utils/
│           ├── file_io.py
│           ├── image_utils.py
│           └── prompt_utils.py
├── tests/
│   ├── test_planner.py
│   ├── test_judge.py
│   ├── test_generator.py
│   └── test_pipeline.py
├── .env.example
├── .gitignore
└── pyproject.toml
```

---

## Quick Start

### Install

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

### Run (single prompt)

```bash
anime-pipeline --prompt "anime girl in a rainy city"
# or
python -m anime_pipeline.main --prompt "anime girl in a rainy city"
```

### Run (batch)

```bash
python scripts/run_batch.py --prompts-file prompts.txt --output-dir data/outputs
```

### Test

```bash
pytest
```

---

## Configuration

Copy `.env.example` to `.env` and fill in your API keys:

```env
LLM_API_KEY=your-key-here
LLM_MODEL=your-llm-model
DIFFUSION_MODEL=your-diffusion-model
OUTPUT_DIR=data/outputs
RUNS_DIR=data/runs
```

Edit `configs/default.yaml` to tune pipeline behaviour (number of candidates, minimum score threshold, etc.).