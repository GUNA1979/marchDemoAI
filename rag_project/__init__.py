#!/usr/bin/env python3
"""
RAG Project - Document Conversational AI

This project creates a Retrieval-Augmented Generation (RAG) system that allows
you to have conversations with your documents using local Ollama models.

QUICK START:
============
1. source .venv311/bin/activate
2. pip install -r requirements.txt
3. python main.py

DOCUMENTATION:
==============
• QUICKSTART.md       - 5-minute setup (START HERE)
• README.md           - Full documentation
• PROJECT_SUMMARY.txt - Project overview
• config.py           - Configuration reference

FILES OVERVIEW:
===============
• main.py             - Main RAG application (entry point)
• config.py           - Configuration management
• requirements.txt    - Python dependencies
• .env.example        - Environment variable template

FEATURES:
=========
✓ Multi-format support: PDF, TXT, DOCX, Markdown
✓ Local LLM via Ollama (privacy-preserving)
✓ Vector embeddings with Chroma
✓ Conversational interface with context
✓ Environment-based configuration
✓ Comprehensive error handling

ENVIRONMENT SETUP:
==================
Use Python 3.11 virtual environment (.venv311):
  source .venv311/bin/activate
  pip install -r requirements.txt

REQUIREMENTS:
=============
• Ollama installed and running
• Python 3.11+ with .venv311
• PDF, TXT, DOCX, or MD files in Knowledge/ directory

CONFIGURATION:
==============
All settings via environment variables (see .env.example):
  LLM_MODEL              - Model for inference
  EMBEDDING_MODEL        - Model for embeddings
  LLM_BASE_URL          - Ollama API endpoint
  CHUNK_SIZE            - Document chunk size
  CHUNK_OVERLAP         - Chunk overlap
  RETRIEVER_K           - Documents to retrieve

TROUBLESHOOTING:
================
See README.md for detailed troubleshooting section.

Common issues:
  • No documents loaded → Add files to Knowledge/
  • Connection refused → Start Ollama: ollama serve
  • Module not found → pip install -r requirements.txt

STATUS:
=======
✅ Production Ready
✅ All syntax verified
✅ All imports tested
✅ Documentation complete

For detailed information, see README.md or QUICKSTART.md
"""

if __name__ == "__main__":
    print(__doc__)
