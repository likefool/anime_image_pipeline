import argparse

from anime_pipeline.logging_utils import setup_logging
from anime_pipeline.pipeline import build_workflow


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the anime image generation pipeline.")
    parser.add_argument("--prompt", required=True, help="User prompt describing the anime image.")
    parser.add_argument("--output-dir", default="data/outputs", help="Directory for generated images.")
    parser.add_argument("--refinements", type=int, default=1, help="Number of refinement iterations.")
    args = parser.parse_args()

    setup_logging()
    workflow = build_workflow(
        output_dir=args.output_dir,
        style_template="high-quality anime illustration",
        negative_prompt="low quality, blurry, bad anatomy, extra fingers",
    )
    best_path, score = workflow.run(args.prompt, refinements=args.refinements)
    print({"best_path": best_path, "score": score.total, "feedback": score.feedback})


if __name__ == "__main__":
    main()
