"""Configuration for the RAG project."""

import os
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).parent
DATA_PATH = PROJECT_ROOT / "Knowledge"
DB_PATH = PROJECT_ROOT / "multirag_db"

# LLM Configuration
LLM_MODEL = os.getenv("LLM_MODEL", "llama3.2:1b")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "http://localhost:11434")
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.1"))

# Embeddings Configuration
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "llama3.2:1b")

# RAG Configuration
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "200"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "20"))
RETRIEVER_K = int(os.getenv("RETRIEVER_K", "3"))

# System prompt for RAG assistant
SYSTEM_PROMPT = """You are a helpful assistant that provides information from uploaded documents.
You must provide information only from the uploaded documents.
Do not provide any information outside of the documents.
If the information is not in the documents, say so clearly."""
