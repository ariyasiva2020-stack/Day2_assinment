
# =====================================================
# SPOTIFY ARCHITECTURE RAG APPLICATION
# FAISS + HUGGING FACE + OLLAMA QWEN 3.5
# Local and Docker compatible
# =====================================================

import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import ChatOllama

from config import (
    DATA_DIR,
    FAISS_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    TOP_K
)


# STEP 1: LOAD PDF
def load_pdf(file_path):

    loader = PyPDFLoader(str(file_path))
    documents = loader.load()

    return documents


# STEP 2: SPLIT PDF INTO CHUNKS
def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    return chunks


# STEP 3: LOAD HUGGING FACE EMBEDDING MODEL
def get_embedding_model():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return embeddings


# STEP 4: GENERATE EMBEDDINGS
def generate_embeddings(chunks):

    embeddings = get_embedding_model()

    vectors = embeddings.embed_documents(
        [chunk.page_content for chunk in chunks]
    )

    return vectors


# STEP 5: CREATE FAISS DATABASE
def create_faiss_database(chunks):

    embeddings = get_embedding_model()

    vector_db = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    vector_db.save_local(str(FAISS_DIR))

    return vector_db


# STEP 6: LOAD EXISTING FAISS DATABASE
def load_faiss_database():

    embeddings = get_embedding_model()

    vector_db = FAISS.load_local(
        folder_path=str(FAISS_DIR),
        embeddings=embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_db


# STEP 7: SEARCH RELEVANT DOCUMENTS
def search_documents(question):

    vector_db = load_faiss_database()

    results = vector_db.similarity_search(
        query=question,
        k=TOP_K
    )

    return results


# STEP 8: CONNECT TO OLLAMA QWEN MODEL
def get_llm():

    ollama_url = os.getenv(
        "OLLAMA_BASE_URL",
        "http://localhost:11434"
    )

    llm = ChatOllama(
        model="qwen3.5:4b",
        base_url=ollama_url,
        temperature=0,
        reasoning=False,
        num_predict=1024
    )

    return llm


# STEP 9: GENERATE ANSWER USING RAG
def generate_answer(question):

    documents = search_documents(question)

    if not documents:
        return "No relevant information was found in the document."

    context = "\n\n".join(
        document.page_content for document in documents
    )

    llm = get_llm()

    prompt = f"""
You are a document-based AI assistant.

Answer the user's question using ONLY the information
provided in the context.

Instructions:
1. Use the supplied context to answer.
2. Do not invent information.
3. If information is missing, clearly say it is not
   available in the provided document.
4. Give a clear and simple answer.
5. Organize the answer using bullet points when useful.

CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    response = llm.invoke(prompt)

    return response.content


# STEP 10: TEST RAG APPLICATION
if __name__ == "__main__":

    print("\n======================================")
    print("SPOTIFY ARCHITECTURE RAG APPLICATION")
    print("======================================")

    index_file = FAISS_DIR / "index.faiss"
    pickle_file = FAISS_DIR / "index.pkl"

    if not index_file.exists() or not pickle_file.exists():

        print("\nFAISS database not found.")
        print("Creating new FAISS database...")

        pdf_path = DATA_DIR / "spotify_web_app_architecture.pdf"

        if not pdf_path.exists():
            raise FileNotFoundError(
                f"PDF file not found: {pdf_path}"
            )

        documents = load_pdf(pdf_path)

        print("Total PDF pages:", len(documents))

        chunks = split_documents(documents)

        print("Total text chunks:", len(chunks))

        create_faiss_database(chunks)

        print("FAISS database created successfully!")

    else:

        print("\nExisting FAISS database found.")

    print("\n======================================")
    print("DOCUMENT RETRIEVAL TEST")
    print("======================================")

    question = (
        "What are the main features of the Spotify web application?"
    )

    print("\nQuestion:", question)

    retrieved_documents = search_documents(question)

    print(
        "\nRetrieved document chunks:",
        len(retrieved_documents)
    )

    for i, document in enumerate(
        retrieved_documents,
        start=1
    ):

        print(f"\n--- Retrieved Chunk {i} ---")

        print(
            "Page:",
            document.metadata.get("page", "Unknown")
        )

        print(document.page_content[:500])

    print("\n======================================")
    print("OLLAMA QWEN RAG ANSWER")
    print("======================================")

    answer = generate_answer(question)

    print("\nGenerated Answer:")
    print(answer)

    print("\n======================================")
    print("RAG APPLICATION TEST COMPLETED")
    print("======================================")
