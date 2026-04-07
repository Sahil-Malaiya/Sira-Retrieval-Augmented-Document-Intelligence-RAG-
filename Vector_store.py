# from pinecone import Pinecone
# from sentence_transformers import SentenceTransformer

# # Local embedding model (FREE, NO LIMIT)
# model = SentenceTransformer("all-MiniLM-L6-v2")  # 384 dim

# pc = Pinecone(api_key="pcsk_6D8XVA_N9Wg8P9zBWWVq9nfPN3mtpczwG3sLuALaeEd51Fe3XNuF9nGUvDLkBJRupx2GVR")
# index = pc.Index("sira-index")

# def embed_text(text: str):
#     return model.encode(text).tolist()

# def store_chunks(chunks, document_id):
#     vectors = []

#     for i, chunk in enumerate(chunks):
#         embedding = embed_text(chunk)

#         vectors.append({
#             "id": f"{document_id}_{i}",
#             "values": embedding,
#             "metadata": {
#                 "document_id": document_id,
#                 "chunk_id": i,
#                 "text": chunk
#             }
#         })

#     index.upsert(vectors)
import os
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

model = SentenceTransformer("all-MiniLM-L6-v2")

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index("sira-index")

def embed_text(text: str):
    return model.encode(text).tolist()

def store_chunks(chunks, document_id):
    vectors = []

    for i, chunk in enumerate(chunks):
        embedding = embed_text(chunk["text"])

        vectors.append({
            "id": f"{document_id}_{i}",
            "values": embedding,
            "metadata": {
                "document_id": document_id,
                "page": chunk["page"],
                "text": chunk["text"]
            }
        })

    index.upsert(vectors)
