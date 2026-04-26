# routes/chat.py

from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from app.agents.llm_agent import llm_agent
from bson import ObjectId

app = FastAPI()

@app.get("/ask")
def chat(user_id: int, query: str):
    result=llm_agent(user_id, query)
    return {"response": jsonable_encoder(result, custom_encoder={ObjectId: str})}