"""Convenience entry point: run the pipeline for a single prompt.

Usage::

    python scripts/run_single.py --prompt "anime girl in a rainy city"
"""

from anime_pipeline.main import main

if __name__ == "__main__":
    main()
