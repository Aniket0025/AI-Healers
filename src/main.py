from src.vectorstore import build_db
from src.rag_chain import get_decision

db = build_db()

test = {
    "treatment": "Cosmetic surgery",
    "cost": 20000
}

result = get_decision(db, test, "insurer_a", "v1")

print(result)