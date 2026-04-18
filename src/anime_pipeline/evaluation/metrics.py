from anime_pipeline.schemas import JudgeScore


def combined_score(score: JudgeScore) -> float:
    """Return the aggregate score for a JudgeScore."""
    return score.total
