# Anime Image Generation Pipeline

This project provides an automatic anime image generation workflow using a multimodal LLM and a diffusion model.

## Project Structure

```
anime_image_pipeline/
├── configs/
│   ├── default.yaml
│   ├── models.yaml
│   └── prompts/
│       ├── negative_prompts.yaml
│       └── style_templates.yaml
├── data/
│   └── .gitkeep
├── scripts/
│   ├── batch_job.py
│   └── single_job.py
├── src/
│   ├── anime_pipeline/
│   │   ├── llm.py
│   │   ├── diffusion.py
│   │   ├── evaluation.py
│   │   ├── orchestration.py
│   │   └── utils.py
│   └── __init__.py
├── tests/
│   ├── test_llm.py
│   ├── test_diffusion.py
│   ├── test_evaluation.py
│   ├── test_orchestration.py
│   └── __init__.py
├── .env.example
├── .gitignore
└── pyproject.toml
```