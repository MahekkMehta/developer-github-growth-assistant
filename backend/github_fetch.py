from github import Github
from dotenv import load_dotenv
import os


load_dotenv()

TOKEN = os.getenv(
    "GITHUB_TOKEN"
)

github = Github(
    TOKEN
)


def get_user_data(
    username
):

    try:

        user = (
            github.get_user(
                username
            )
        )

        profile = {

            "name":
            user.name,

            "username":
            user.login,

            "followers":
            user.followers,

            "following":
            user.following,

            "public_repos":
            user.public_repos,

            "bio":
            user.bio,

            "location":
            user.location
        }

        repos = []

        for repo in user.get_repos():

            try:

                description = (
                    repo.description
                )

            except:
                description = ""

            repos.append({

                "name":
                repo.name,

                "language":
                repo.language,

                "stars":
                repo.stargazers_count,

                "forks":
                repo.forks_count,

                "description":
                description,

                "size":
                repo.size
            })

        return {

            "profile":
            profile,

            "repos":
            repos
        }

    except Exception as e:

        return {
            "error":
            str(e)
        }