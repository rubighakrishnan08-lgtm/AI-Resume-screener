def calculate_final_score(
    similarity_score,
    skill_score
):
    """
    Combine similarity and skill score
    """

    final_score = (
        0.7 * similarity_score
        +
        0.3 * skill_score
    )

    return round(final_score, 4)
