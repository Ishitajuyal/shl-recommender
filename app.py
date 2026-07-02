from fastapi import FastAPI
from pydantic import BaseModel
from rag import search_assessments
from prompts import SYSTEM_PROMPT

app = FastAPI(
    title="SHL Assessment Recommender API"
)

class UserRequest(BaseModel):
    user_query: str


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/chat")
def chat(request: UserRequest):

    user_query = request.user_query.lower()

    # Ask clarifying question if query is too short
    if len(user_query.split()) < 3:
        return {
            "response":
            "Please provide more details like role, required skills, or preferred assessment duration."
        }

    results = search_assessments(user_query)

    if not results:
        return {
            "response":
            "No matching assessments found. Try adding required skills or job role."
        }

    recommendations = []

    for item in results:

        recommendations.append({
            "assessment_name": item["name"],
            "skills": item["skills"],
            "duration": f"{item['duration']} mins",
            "reason":
            "Recommended because it matches the requested skills."
        })

    return {
        "system_prompt": SYSTEM_PROMPT,
        "response": recommendations
    }