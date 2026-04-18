"""Run the pipeline over a batch of prompts read from a newline-delimited file.

Usage::

    python scripts/run_batch.py --prompts-file prompts.txt --output-dir data/outputs
"""

import argparse
from pathlib import Path

from anime_pipeline.logging_utils import setup_logging
from anime_pipeline.orchestration.batch_runner import BatchRunner
from anime_pipeline.pipeline import build_workflow


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the pipeline in batch mode.")
    parser.add_argument("--prompts-file", required=True, help="Path to a newline-delimited prompts file.")
    parser.add_argument("--output-dir", default="data/outputs", help="Directory for generated images.")
    parser.add_argument("--refinements", type=int, default=1, help="Number of refinement iterations.")
    args = parser.parse_args()

    setup_logging()
    prompts = Path(args.prompts_file).read_text(encoding="utf-8").splitlines()
    prompts = [p.strip() for p in prompts if p.strip()]

    workflow = build_workflow(
        output_dir=args.output_dir,
        style_template="high-quality anime illustration",
        negative_prompt="low quality, blurry, bad anatomy, extra fingers",
    )
    runner = BatchRunner(workflow)
    results = runner.run(prompts)

    for prompt, (best_path, score) in results:
        print({"prompt": prompt, "best_path": best_path, "score": score.total})


if __name__ == "__main__":
    main()
