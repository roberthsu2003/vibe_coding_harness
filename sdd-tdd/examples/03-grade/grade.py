def score_to_grade(score: int) -> str:
    """Convert a 0-100 score to a letter grade for this exercise."""
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    for minimum, grade in ((90, "A"), (80, "B"), (70, "C"), (60, "D")):
        if score >= minimum:
            return grade
    return "F"
