from fastapi import FastAPI

from github_fetch import get_user_data
from analyzer import analyze_repositories
from recommender import recommend_skills
from llm_engine import generate_ai_feedback
from readme_analyzer import calculate_portfolio_score
from commit_analyzer import analyze_commits
from resume_score import evaluate_profile
from pdf_export import create_report


app = FastAPI()


@app.get("/")


def home():

    return {
        "message":
        "running"
    }


@app.get(
    "/analyze/{username}"
)

def analyze(
    username
):

    data = (
        get_user_data(
            username
        )
    )

    analytics = (
        analyze_repositories(
            data[
                "repos"
            ]
        )
    )

    recommendations = (
        recommend_skills(
            analytics[
                "top_skills"
            ]
        )
    )

    portfolio = (
        calculate_portfolio_score(
            data[
                "repos"
            ]
        )
    )

    commits = (
        analyze_commits(
            data[
                "repos"
            ]
        )
    )

    resume = (
        evaluate_profile(
            data[
                "repos"
            ]
        )
    )

    ai = (
        generate_ai_feedback(
            data[
                "profile"
            ],
            analytics
        )
    )

    pdf = (
        create_report(

            username,

            analytics,

            portfolio,

            ai
        )
    )

    data[
        "analytics"
    ] = analytics

    data[
        "recommended_skills"
    ] = recommendations

    data[
        "portfolio"
    ] = portfolio

    data[
        "commit_stats"
    ] = commits

    data[
        "resume"
    ] = resume

    data[
        "report"
    ] = pdf

    data[
        "ai_feedback"
    ] = ai

    return data