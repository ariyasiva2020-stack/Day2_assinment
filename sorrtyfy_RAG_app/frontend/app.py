import os
import streamlit as st
import requests

# FastAPI backend URL
API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
)

# Page configuration
st.set_page_config(
    page_title="Spotify Architecture RAG",
    page_icon="🎵",
    layout="wide"
)

# Application title
st.title("🎵 Spotify Architecture RAG Assistant")

st.write(
    "Upload your PDF document and ask questions "
    "using your local AI model."
)

st.divider()

# STEP 1: PDF UPLOAD
st.header("1. Upload PDF Document")

uploaded_file = st.file_uploader(
    "Choose your PDF file",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button("Upload PDF"):

        try:
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    "application/pdf"
                )
            }

            response = requests.post(
                f"{API_URL}/upload-pdf",
                files=files,
                timeout=120
            )

            if response.status_code == 200:
                st.success("PDF uploaded successfully!")
                st.json(response.json())
            else:
                st.error(response.text)

        except requests.exceptions.RequestException as error:
            st.error(f"Backend connection error: {error}")

st.divider()

# STEP 2: PROCESS PDF
st.header("2. Process PDF and Create FAISS Database")

if st.button("Process PDF"):

    try:
        with st.spinner("Processing PDF and creating FAISS database..."):

            response = requests.post(
                f"{API_URL}/ingest",
                timeout=600
            )

        if response.status_code == 200:
            st.success("PDF processing completed!")
            st.json(response.json())
        else:
            st.error(response.text)

    except requests.exceptions.RequestException as error:
        st.error(f"Backend connection error: {error}")

st.divider()

# STEP 3: ASK QUESTIONS
st.header("3. Ask Your Question")

question = st.text_area(
    "Enter your question:",
    placeholder="Example: What are the main features of the Spotify web application?"
)

if st.button("Ask AI"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        try:
            with st.spinner("Qwen AI is generating your answer..."):

                response = requests.post(
                    f"{API_URL}/ask",
                    json={"question": question},
                    timeout=600
                )

            if response.status_code == 200:
                result = response.json()

                st.subheader("AI Generated Answer")
                st.write(result["answer"])

            else:
                st.error(response.text)

        except requests.exceptions.RequestException as error:
            st.error(f"Backend connection error: {error}")

st.divider()

st.caption(
    "Powered by FastAPI | LangChain | FAISS | "
    "Hugging Face | Ollama Qwen 3.5"
)
