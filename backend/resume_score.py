def evaluate_profile(
    repos
):

    score = 50

    if len(
        repos
    ) > 5:

        score += 20

    described = 0

    for repo in repos:

        if repo.get(
            "description"
        ):

            described += 1

    score += min(
        described,
        30
    )

    return {

        "resume_score":
        score,

        "readme_score":
        min(
            score + 5,
            100
        )
    }