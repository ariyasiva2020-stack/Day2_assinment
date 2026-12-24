
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
from pydantic import BaseModel

# Import RAG functions
from rag import (
    load_pdf,
    split_documents,
    create_faiss_database,
    generate_answer
)

# Import project paths
from config import DATA_DIR, FAISS_DIR


# Create FastAPI application
app = FastAPI(
    title="Spotify Architecture RAG API",
    description="Backend API for our local RAG application",
    version="1.0.0"
)


# Request model for asking questions
class QuestionRequest(BaseModel):
    question: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Spotify RAG Backend is running successfully!"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Spotify Architecture RAG"
    }


# PDF upload endpoint
@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    filename = Path(file.filename).name
    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded PDF is empty."
        )

    file_path = DATA_DIR / filename
    file_path.write_bytes(content)

    return {
        "message": "PDF uploaded successfully!",
        "filename": filename,
        "size_bytes": len(content),
        "saved_location": str(file_path)
    }


# Create FAISS database from uploaded PDFs
@app.post("/ingest")
def ingest_documents():

    pdf_files = list(DATA_DIR.glob("*.pdf"))

    if not pdf_files:
        raise HTTPException(
            status_code=404,
            detail="No PDF files found in the data folder."
        )

    all_chunks = []

    for pdf_file in pdf_files:
        documents = load_pdf(pdf_file)
        chunks = split_documents(documents)
        all_chunks.extend(chunks)

    if not all_chunks:
        raise HTTPException(
            status_code=400,
            detail="No readable text found in the PDF files."
        )

    create_faiss_database(all_chunks)

    return {
        "message": "FAISS database created successfully!",
        "pdf_files_processed": len(pdf_files),
        "total_chunks": len(all_chunks)
    }


# Ask a question using the RAG application
@app.post("/ask")
def ask_question(request: QuestionRequest):

    index_file = FAISS_DIR / "index.faiss"
    pickle_file = FAISS_DIR / "index.pkl"

    if not index_file.exists() or not pickle_file.exists():
        raise HTTPException(
            status_code=400,
            detail="FAISS database not found. Please run /ingest first."
        )

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        answer = generate_answer(request.question)

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate answer: {str(error)}"
        )

