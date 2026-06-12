from sentence_transformers import (
    SentenceTransformer
)

from sklearn.metrics.pairwise import (
    cosine_similarity
)

import numpy as np


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


skill_database = [

    "Python",

    "FastAPI",

    "Docker",

    "TensorFlow",

    "PyTorch",

    "React",

    "NodeJS",

    "PostgreSQL",

    "AWS",

    "Kubernetes",

    "Machine Learning",

    "LLM",

    "NLP",

    "Data Engineering"
]


def recommend_skills(
    top_skills
):

    if not top_skills:
        return []

    user_text = (
        " ".join(
            top_skills
        )
    )

    user_embedding = (
        model.encode(
            [user_text]
        )
    )

    skill_embeddings = (
        model.encode(
            skill_database
        )
    )

    scores = cosine_similarity(
        user_embedding,
        skill_embeddings
    )[0]

    order = np.argsort(
        scores
    )[::-1]

    recommendations = []

    for i in order:

        skill = (
            skill_database[i]
        )

        if skill not in top_skills:

            recommendations.append(
                skill
            )

        if len(
            recommendations
        ) == 5:

            break

    return recommendations