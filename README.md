SIRA – Retrieval-Augmented Document Intelligence (RAG)
Overview

SIRA is a Retrieval-Augmented Generation (RAG) based application that allows users to upload PDF documents and ask questions from them. The system processes documents, converts them into vector embeddings, and retrieves relevant context to generate accurate answers.

The goal of this project is to simulate a real-world intelligent  document assistant using modern AI and backend technologies.

Key Features
Upload and process PDF documents
Chunking of documents for efficient retrieval
Vector embedding generation for semantic understanding
Semantic search using Pinecone
Chat-based question answering system
REST APIs for ingestion and querying
Full-stack integration with React frontend
Tech Stack

Frontend

React.js (Vite)
JavaScript
CSS

Backend

Python
FastAPI
REST APIs

AI / Data Processing

Vector Embeddings
Pinecone (Vector Database)
PyPDF (PDF parsing)

Tools

Git & GitHub
Project Structure
SIRA/
│
├── sira-frontend/        # React frontend
│   ├── src/
│   ├── public/
│   ├── package.json
│
├── uploads/              # Uploaded PDFs (runtime)
│
├── main.py               # API entry point
├── ingest.py             # PDF processing & embedding
├── query.py              # Query handling logic
├── Vector_store.py       # Pinecone integration
├── requirements.txt      # Dependencies
│
└── README.md

How It Works
User uploads a PDF document
Backend extracts text using PyPDF
Text is split into smaller chunks
Each chunk is converted into vector embeddings
Embeddings are stored in Pinecone
User asks a question
System performs semantic search to find relevant chunks
Retrieved context is used to generate the final answer
API Endpoints
1. Upload Document

POST /upload

Uploads and processes PDF
Stores embeddings in vector database
2. Ask Question

POST /query

Accepts user query
Returns context-aware answer
Setup Instructions
1. Clone Repository
git clone https://github.com/YOUR_USERNAME/SIRA.git
cd SIRA
2. Backend Setup
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
python main.py
3. Frontend Setup
cd sira-frontend
npm install
npm run dev
Important Notes
venv/, node_modules/, .env, and uploads/ should not be pushed
Pinecone API key must be configured in environment variables
Backend should be running before starting frontend
Use Cases
Document-based question answering
Knowledge retrieval systems
Internal company document assistants
AI-powered search systems
What This Project Demonstrates
Understanding of RAG architecture
Backend API design using FastAPI
Vector database integration (Pinecone)
Semantic search and embeddings
Full-stack integration
Author

Sahil Malaiya
