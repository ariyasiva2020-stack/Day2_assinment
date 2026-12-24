
from pathlib import Path

# Main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# PDF storage folder
DATA_DIR = BASE_DIR / "data"

# FAISS database storage folder
FAISS_DIR = BASE_DIR / "faiss_index"

# Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Text splitting settings
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150

# Number of relevant chunks to retrieve
TOP_K = 4

# Create folders if they do not exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
FAISS_DIR.mkdir(parents=True, exist_ok=True)
