# import requests
# from pinecone import Pinecone
# from sentence_transformers import SentenceTransformer

# model = SentenceTransformer("all-MiniLM-L6-v2")

# pc = Pinecone(api_key="pcsk_6D8XVA_N9Wg8P9zBWWVq9nfPN3mtpczwG3sLuALaeEd51Fe3XNuF9nGUvDLkBJRupx2GVR")
# index = pc.Index("sira-index")

# GEMINI_API_KEY = "AIzaSyAGnDC9aajBNMOs8hVn5t2TyFoMkTV5gwQ"

# def embed_query(text: str):
#     return model.encode(text).tolist()

# def generate_answer(prompt: str):
#     url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"
#     headers = {"Content-Type": "application/json"}
#     params = {"key": GEMINI_API_KEY}

#     body = {
#         "contents": [{
#             "parts": [{"text": prompt}]
#         }]
#     }

#     res = requests.post(url, headers=headers, params=params, json=body)
#     res.raise_for_status()

#     return res.json()["candidates"][0]["content"]["parts"][0]["text"]

# def ask_question(question: str, document_id: str):
#     query_embedding = embed_query(question)

#     results = index.query(
#         vector=query_embedding,
#         top_k=5,
#         include_metadata=True,
#         filter={"document_id": document_id}
#     )

#     if not results.matches:
#         return "Answer not found in the document."

#     context = "\n\n".join(
#         f"- {match.metadata['text']}"
#         for match in results.matches
#     )

#     prompt = f"""
# You are an assistant answering questions from a document.

# Rules:
# - Answer ONLY from the given context
# - If the answer is not present, say exactly: "Answer not found in the document."
# - Use clear headings
# - Use bullet points
# - Keep explanations short and structured
# - Avoid long paragraphs

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

#     return generate_answer(prompt).strip()
import os
import requests
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

model = SentenceTransformer("all-MiniLM-L6-v2")

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index("sira-index")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def embed_query(text: str):
    return model.encode(text).tolist()

def generate_answer(prompt: str):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"
    headers = {"Content-Type": "application/json"}
    params = {"key": GEMINI_API_KEY}

    body = {
        "contents": [{
            "parts": [{"text": prompt}]
        }]
    }

    res = requests.post(url, headers=headers, params=params, json=body)
    res.raise_for_status()

    return res.json()["candidates"][0]["content"]["parts"][0]["text"]

def ask_question(question: str, document_id: str):
    query_embedding = embed_query(question)

    results = index.query(
        vector=query_embedding,
        top_k=5,
        include_metadata=True,
        filter={"document_id": document_id}
    )

    if not results.matches:
        return "This topic is not covered in the uploaded document."

    context = ""
    pages = set()
    scores = []

    for match in results.matches:
        meta = match.metadata
        context += meta["text"] + "\n\n"
        if "page" in meta:
            pages.add(meta["page"])

        scores.append(match.score)

    avg_score = sum(scores) / len(scores)

    confidence = (
        "High" if avg_score > 0.8 else
        "Medium" if avg_score > 0.6 else
        "Low"
    )

    prompt = f"""
You are an AI assistant answering questions strictly from the provided context.

Rules:
- Use ONLY the given context.
- Be simple and human-readable.
- Use bullet points ONLY in Key Points.
- Do NOT overuse bullets.
- If something is missing, say: "Not mentioned in the document."

Format:

Definition:
Write 1–2 clear sentences.

Key Points:
- 2 to 4 bullets only if needed.

Example:
Write 1 short example OR "Not mentioned in the document."

Summary:
- Max 1–2 bullets.

Context:
{context}

Question:
{question}

Answer:
"""

    answer = generate_answer(prompt).strip()
    return answer


