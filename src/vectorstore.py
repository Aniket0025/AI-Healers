import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from src.loader import load_policies
from src.config import EMBEDDING_MODEL, DB_PATH

def build_db():
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    index_file = os.path.join(DB_PATH, "index.faiss")

    if os.path.exists(index_file):
        print("⚡ Loading existing DB...")
        return FAISS.load_local(DB_PATH, embeddings, allow_dangerous_deserialization=True)

    print("🚀 Creating new DB...")

    files = [
        {"path": "data/insurer_a_v1.pdf", "tenant_id": "insurer_a", "version": "v1"},
        {"path": "data/insurer_a_v2.pdf", "tenant_id": "insurer_a", "version": "v2"},
    ]

    docs = load_policies(files)

    db = FAISS.from_documents(docs, embeddings)

    os.makedirs(DB_PATH, exist_ok=True)
    db.save_local(DB_PATH)

    print("✅ DB ready!")

    return db