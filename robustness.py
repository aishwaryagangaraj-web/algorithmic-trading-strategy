def calculate_robustness(
    return_pct,
    max_drawdown,
    wfa_score
):

    # Normalize return score
    return_score = min(
        return_pct,
        100
    )

    # Drawdown score
    drawdown_score = max(
        0,
        100 - (max_drawdown * 2)
    )

    # Final weighted score
    robustness = (
        (return_score * 0.4)
        + (drawdown_score * 0.2)
        + (wfa_score * 0.4)
    )

    return round(robustness, 2)


if __name__ == "__main__":

    return_pct = 62.43
    max_drawdown = 12
    wfa_score = 92.00

    score = calculate_robustness(
        return_pct,
        max_drawdown,
        wfa_score
    )

    print(
        f"Robustness Score: {score}"
    )