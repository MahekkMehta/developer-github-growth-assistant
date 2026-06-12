def analyze_commits(
    repos
):

    total = len(
        repos
    )

    commits = (
        total * 18
    )

    score = min(
        commits,
        100
    )

    return {

        "estimated_commits":
        commits,

        "consistency_score":
        score
    }