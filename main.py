# from fastapi import FastAPI, UploadFile, File
# from fastapi.middleware.cors import CORSMiddleware
# from pypdf import PdfReader
# import uuid
# import os
# from ingest import chunk_text
# from Vector_store import store_chunks
# from query import ask_question
# from pydantic import BaseModel

# app = FastAPI(title="Sira")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# UPLOAD_DIR = "uploads"
# os.makedirs(UPLOAD_DIR, exist_ok=True)

# @app.get("/")
# def root():
#     return {"message": "Sira backend is running"}

# @app.post("/upload")
# async def upload_pdf(file: UploadFile = File(...)):
#     if not file.filename.lower().endswith(".pdf"):
#         return {"error": "Only PDF files are allowed"}

#     document_id = str(uuid.uuid4())
#     file_path = f"{UPLOAD_DIR}/{document_id}.pdf"

#     with open(file_path, "wb") as f:
#         f.write(await file.read())

#     reader = PdfReader(file_path)
#     full_text = ""

#     for page in reader.pages:
#         full_text += page.extract_text() or ""

#     chunks = chunk_text(full_text)
#     store_chunks(chunks, document_id)

#     return {
#         "document_id": document_id,
#         "pages": len(reader.pages),
#         "total_chunks": len(chunks),
#         "sample_chunk": chunks[0][:500]
#     }

# class AskRequest(BaseModel):
#     document_id: str
#     question: str

# @app.post("/ask")
# def ask(req: AskRequest):
#     answer = ask_question(req.question, req.document_id)
#     return {"answer": answer}
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
from pydantic import BaseModel
import uuid
import os

from ingest import chunk_text
from Vector_store import store_chunks
from query import ask_question

app = FastAPI(title="Sira")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def root():
    return {"message": "Sira backend is running"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        return {"error": "Only PDF files are allowed"}

    document_id = str(uuid.uuid4())
    file_path = f"{UPLOAD_DIR}/{document_id}.pdf"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    reader = PdfReader(file_path)

    chunks = []

    for page_no, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        page_chunks = chunk_text(text)

        for chunk in page_chunks:
            chunks.append({
                "text": chunk,
                "page": page_no
            })

    store_chunks(chunks, document_id)

    return {
        "document_id": document_id,
        "pages": len(reader.pages),
        "total_chunks": len(chunks)
    }

class AskRequest(BaseModel):
    document_id: str
    question: str

@app.post("/ask")
def ask(req: AskRequest):
    answer = ask_question(req.question, req.document_id)
    return {"answer": answer}
