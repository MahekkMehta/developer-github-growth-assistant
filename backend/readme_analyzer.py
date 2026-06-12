def calculate_portfolio_score(
    repos
):

    if not repos:

        return {}

    score = 0

    suggestions = []

    total = len(
        repos
    )

    described = 0

    stars = 0

    for repo in repos:

        stars += (
            repo[
                "stars"
            ]
        )

        if repo.get(
            "description"
        ):

            described += 1

    score += min(
        total * 2,
        30
    )

    score += min(
        described * 2,
        30
    )

    score += min(
        stars,
        40
    )

    if described < total:

        suggestions.append(
            "Add descriptions to repositories"
        )

    if stars < 10:

        suggestions.append(
            "Create showcase projects"
        )

    if total < 5:

        suggestions.append(
            "Build more public repositories"
        )

    score = min(
        score,
        100
    )

    return {

        "portfolio_score":
        score,

        "suggestions":
        suggestions
    }