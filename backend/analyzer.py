import pandas as pd


def analyze_repositories(repos):

    if len(repos) == 0:
        return {}

    df = pd.DataFrame(repos)

    df["stars"] = df["stars"].fillna(0)
    df["forks"] = df["forks"].fillna(0)
    df["language"] = df["language"].fillna("Unknown")

    language_stats = (
        df["language"]
        .value_counts()
        .to_dict()
    )

    total_stars = int(
        df["stars"].sum()
    )

    total_forks = int(
        df["forks"].sum()
    )

    repo_count = len(df)

    score = (
        repo_count * 5
        + total_stars * 2
        + total_forks
    )

    score = min(score, 100)

    top_skills = (
        df["language"]
        .value_counts()
        .head(5)
        .index
        .tolist()
    )

    return {

        "repo_count": repo_count,

        "total_stars": total_stars,

        "total_forks": total_forks,

        "language_stats": language_stats,

        "top_skills": top_skills,

        "growth_score": score
    }