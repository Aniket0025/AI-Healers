import json
from src.retriever import get_retriever
from src.reranker import rerank
from src.llm_openrouter import call_llm


def get_decision(db, user_input, tenant_id, version=None):
    try:
        print("🔍 Retrieving documents...")

        # 1️⃣ Retrieve documents
        retriever = get_retriever(db, tenant_id, version)
        docs = retriever.invoke(str(user_input))

        # 2️⃣ Rerank (optional)
        docs = rerank(str(user_input), docs)

        # 3️⃣ Build context
        context = "\n\n".join([doc.page_content for doc in docs])

        # 4️⃣ Prompt
        prompt = f"""
You are an AI insurance approval system.

Your job:
Decide whether the treatment should be:
- Approved
- Rejected
- Review

Rules:
- Use ONLY the policy context
- Do NOT guess
- If unclear → return Review
- Always return valid JSON only

Patient:
{user_input}

Policy Context:
{context}

Return ONLY JSON:
{{
  "decision": "Approved/Rejected/Review",
  "reason": "short clear reason"
}}
"""

        print("🤖 Calling AI model...")
        response = call_llm(prompt)
        print("🧠 Raw response:", response)

        # 5️⃣ Parse JSON safely
        try:
            start = response.find("{")
            end = response.rfind("}") + 1
            json_str = response[start:end]
            parsed = json.loads(json_str)
        except Exception as e:
            print("❌ JSON parsing failed:", e)
            parsed = {
                "decision": "Review",
                "reason": "Could not parse AI response"
            }

        # 6️⃣ Remove duplicate sources
        seen = set()
        unique_sources = []

        for d in docs:
            key = (d.metadata.get("page"), d.metadata.get("source"))
            if key not in seen:
                seen.add(key)
                unique_sources.append({
                    "page": d.metadata.get("page"),
                    "version": d.metadata.get("version"),
                    "source": d.metadata.get("source")
                })

        # 7️⃣ Final output
        return {
            "decision": parsed.get("decision", "Review"),
            "reason": parsed.get("reason", "No reason provided"),
            "sources": unique_sources
        }

    except Exception as e:
        print("❌ System Error:", str(e))
        return {
            "decision": "Error",
            "reason": str(e),
            "sources": []
        }