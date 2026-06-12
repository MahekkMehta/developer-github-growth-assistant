from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv(
        "GROQ_API_KEY"
    )
)


def generate_ai_feedback(
    profile,
    analytics
):

    prompt = f"""

You are an expert developer mentor.

Analyze this GitHub profile.

Profile:
{profile}

Analytics:
{analytics}

Generate:

1 Strengths

2 Missing Skills

3 Suggested Projects

4 Learning Roadmap

5 Career Advice

Keep response practical.

"""

    try:

        response = (
            client.chat.completions.create(

                model=
                "llama-3.3-70b-versatile",

                messages=[
                    {
                        "role":
                        "user",

                        "content":
                        prompt
                    }
                ]
            )
        )

        return (
            response
            .choices[0]
            .message
            .content
        )

    except Exception as e:

        return str(e)