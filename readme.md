# 🏥 AI Healers – Intelligent Prior Authorization System

## 🚀 Overview

**AI Healers** is an AI-powered healthcare prior authorization system that automates insurance decision-making using **Retrieval-Augmented Generation (RAG)** and **Large Language Models (LLMs)**.

The system analyzes **insurance policy documents (PDFs)** and dynamically evaluates treatment requests to return:

- ✅ Approval decisions  
- ❌ Rejections  
- ⚠️ Review cases  

Along with **clear reasoning and source traceability**.

---

## 🎯 Problem Statement

Manual prior authorization in healthcare is:

- ⏳ Slow and time-consuming  
- ❌ Error-prone  
- 😡 Frustrating for patients and providers  

AI Healers solves this by delivering:

👉 **Instant, explainable, policy-driven decisions**

---

## 💡 Solution

AI Healers uses:

- 📄 Policy PDFs as knowledge base  
- 🔍 FAISS vector search for retrieval  
- 🤖 LLM (OpenRouter) for reasoning  
- 🧠 RAG pipeline for accurate decisions  

---

## 🏗️ Architecture

User Input (Treatment + Cost)
↓
Retriever (FAISS Vector DB)
↓
Relevant Policy Chunks
↓
LLM (OpenRouter)
↓
Decision + Reason + Sources



---

## ⚙️ Tech Stack

- **Backend:** FastAPI  
- **LLM API:** OpenRouter  
- **Embeddings:** HuggingFace (BGE model)  
- **Vector DB:** FAISS  
- **Language:** Python  

---

## 📁 Project Structure

Ai-Healers/
│
├── data/
│ ├── insurer_a_v1.pdf
│ └── insurer_a_v2.pdf
│
├── db/
│ └── faiss_index/
│
├── src/
│ ├── api.py
│ ├── rag_chain.py
│ ├── vectorstore.py
│ ├── retriever.py
│ ├── loader.py
│ ├── llm_openrouter.py
│ ├── config.py
│ └── main.py
│
├── .env
├── requirements.txt
├── README.md




---

## 🔑 Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd Ai-Healers


2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
python -m pip install -r requirements.txt
4️⃣ Add API Key

Create .env file:

OPENROUTER_API_KEY=your_api_key_here
5️⃣ Run Application
uvicorn src.api:app --reload
6️⃣ Open API Docs

👉 http://127.0.0.1:8000/docs

🧪 API Usage
🔹 Endpoint
POST /predict
🔹 Request Format
{
  "input": {
    "treatment": "Blood test",
    "cost": 2000
  },
  "tenant_id": "insurer_a",
  "version": "v1"
}
🔹 Response Format
{
  "decision": "Approved",
  "reason": "Diagnostic test is covered under policy",
  "sources": [
    {
      "page": 5,
      "version": "v1",
      "source": "data/insurer_a_v1.pdf"
    }
  ]
}
🧪 Test Cases
✅ 1. Basic Approval
{
  "treatment": "Blood test",
  "cost": 2000
}
❌ 2. Cosmetic Surgery
{
  "treatment": "Cosmetic surgery",
  "cost": 20000
}
⚠️ 3. High Cost
{
  "treatment": "Heart surgery",
  "cost": 150000
}
🔥 4. Emergency Case
{
  "treatment": "Burns 40%",
  "cost": 45000
}
🧠 5. Unknown Case
{
  "treatment": "Rare neurological disorder",
  "cost": 80000
}
🔁 6. Version Comparison
"version": "v1"

vs

"version": "v2"