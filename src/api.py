from fastapi import FastAPI
from src.vectorstore import build_db
from src.rag_chain import get_decision

app = FastAPI()

db = build_db()

@app.get("/")
def home():
    return {"message": "AI Prior Authorization API Running 🚀"}

@app.post("/predict")
def predict(data: dict):
    return get_decision(
        db,
        data["input"],
        data["tenant_id"],
        data.get("version")
    )