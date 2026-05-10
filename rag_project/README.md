# Document Conversational RAG (Retrieval-Augmented Generation)

A robust Retrieval-Augmented Generation (RAG) application that enables conversational interaction with your documents using local Ollama models. Supports PDF, TXT, DOCX, and Markdown files.

## Features

- 📚 **Multi-format Document Support**: Load PDF, TXT, DOCX, and Markdown files
- 🤖 **Local LLM Integration**: Uses Ollama for privacy-preserving AI inference
- 🔍 **Semantic Search**: Vector embeddings for accurate document retrieval
- 💬 **Conversational Interface**: Chat-like interaction with context awareness
- ⚙️ **Configurable**: Environment variables for easy customization
- 🛡️ **Error Handling**: Graceful handling of missing files and model issues

## Prerequisites

1. **Ollama Installation**: Download from [ollama.ai](https://ollama.ai)
   - Ensure Ollama is running: `ollama serve` (or check if it's running as a service)
   - Verify models are available: `ollama list`

2. **Python 3.11+** (recommended: Python 3.11)
   - Create virtual environment: `.venv311`
   - Reason: Better binary wheel support than Python 3.15+

3. **Required Ollama Models**:
   ```bash
   # For LLM (inference)
   ollama pull qwen3.5:0.8b
   
   # For embeddings (recommended)
   ollama pull nomic-embed-text
   ```

## Installation

### 1. Create Virtual Environment (Python 3.11)

```bash
# Using Homebrew (macOS)
brew install python@3.11
python3.11 -m venv .venv311

# Or if you already have Python 3.11
python3.11 -m venv .venv311

# Activate the environment
source .venv311/bin/activate
```

### 2. Install Dependencies

```bash
cd /path/to/rag_project
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Create Knowledge Directory

```bash
mkdir -p Knowledge
# Add your PDF, TXT, DOCX, or MD files to this directory
```

### 4. Initialize Vector Database

The vector database (`chroma_db`) is created automatically on first run if it doesn't exist.

To reset it:
```bash
rm -rf chroma_db/
```

## Configuration

### Environment Variables

Configure the application using environment variables:

```bash
# LLM Configuration
export LLM_MODEL="qwen3.5:0.8b"           # Model name from 'ollama list'
export LLM_BASE_URL="http://localhost:11434"  # Ollama API endpoint
export LLM_TEMPERATURE="0.1"              # Creativity level (0.0-1.0)

# Embedding Configuration
export EMBEDDING_MODEL="nomic-embed-text" # Embedding model name

# RAG Tuning
export CHUNK_SIZE="200"                   # Document chunk size
export CHUNK_OVERLAP="20"                 # Overlap between chunks
export RETRIEVER_K="3"                    # Number of documents to retrieve
```

### Persistent Configuration (Optional)

Create a `.env` file in the `rag_project` directory:

```bash
# .env file
LLM_MODEL=qwen3.5:0.8b
LLM_BASE_URL=http://localhost:11434
LLM_TEMPERATURE=0.1
EMBEDDING_MODEL=nomic-embed-text
CHUNK_SIZE=200
CHUNK_OVERLAP=20
RETRIEVER_K=3
```

Then load it:
```bash
source .env
```

## Usage

### Basic Usage

```bash
# Activate the virtual environment
source .venv311/bin/activate

# Run the application
python main.py
```

### Conversation Commands

- **Ask a question**: Type your question and press Enter
- **Reset history**: Type `clear` to reset the conversation history
- **Exit**: Type `exit` to end the conversation

### Example Session

```
🚀 Starting RAG Application...

📖 Loading documents...
✓ Loaded PDF: research_paper.pdf
✓ Loaded TXT: notes.txt
✓ Total documents loaded: 2

🔧 Setting up retriever...
✓ Created 15 chunks from 2 documents
✓ Vector DB created at: /path/to/chroma_db
✓ Retriever configured (k=3)

🤖 Initializing LLM...
✓ LLM initialized: qwen3.5:0.8b at http://localhost:11434
✓ Prompt template created

============================================================
📚 Document Conversational RAG
============================================================
Type 'exit' to end the conversation, 'clear' to reset history

You: What topics are covered in the documents?
Assistant: Based on the documents, the main topics covered include...

You: Tell me more about section 3.
Assistant: Section 3 discusses...

You: exit
✓ Conversation ended. Goodbye!
```

## Troubleshooting

### "Ollama: command not found"
**Problem**: Ollama CLI is not installed or not in PATH.
**Solution**: 
```bash
# Check if Ollama is installed
which ollama

# Install from https://ollama.ai
# Or if on macOS with Homebrew:
brew install ollama
```

### "Connection refused at localhost:11434"
**Problem**: Ollama server is not running.
**Solution**:
```bash
# Start Ollama
ollama serve

# Or check if it's running as a service (macOS)
launchctl start com.ollama.server
```

### "No documents loaded"
**Problem**: No files in the `Knowledge` directory.
**Solution**:
```bash
# Add files to Knowledge directory
cp /path/to/your/document.pdf Knowledge/
```

### "Module not found: langchain_ollama"
**Problem**: Dependencies not installed or wrong Python version.
**Solution**:
```bash
# Ensure you're using .venv311
which python
# Should show: /path/to/.venv311/bin/python

# Reinstall dependencies
pip install --upgrade --force-reinstall -r requirements.txt
```

### "Model not found"
**Problem**: The configured model is not available.
**Solution**:
```bash
# List available models
ollama list

# Pull a model
ollama pull qwen3.5:0.8b

# Update environment variable if needed
export LLM_MODEL="qwen3.5:0.8b"
```

## Project Structure

```
rag_project/
├── main.py                 # Main RAG application
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── Knowledge/            # Directory for document files (auto-created)
│   ├── document1.pdf
│   ├── document2.txt
│   └── ...
└── chroma_db/           # Vector database (auto-created)
    ├── chroma.sqlite3
    └── ...
```

## Performance Tips

1. **Chunk Size**: Smaller chunks (100-200) = more precise but slower retrieval
2. **Retriever K**: More results (5-10) = more context but slower
3. **Model Size**: Smaller models (0.8B) = faster but less accurate
4. **Embeddings**: Use dedicated embedding models for better quality

Example optimized config:
```bash
export CHUNK_SIZE="150"
export CHUNK_OVERLAP="30"
export RETRIEVER_K="5"
export LLM_MODEL="qwen3.5:0.8b"
export EMBEDDING_MODEL="nomic-embed-text"
```

## Advanced Configuration

### Using Different Models

List available Ollama models:
```bash
ollama list
```

Pull additional models:
```bash
ollama pull llama2           # General purpose
ollama pull mistral          # Faster inference
ollama pull neural-chat      # Optimized for chat
```

Switch models via environment variable:
```bash
export LLM_MODEL="mistral"
python main.py
```

### Custom System Prompt

Edit `config.py` and modify `SYSTEM_PROMPT`:
```python
SYSTEM_PROMPT = """You are a specialized Q&A assistant for technical documentation.
Provide concise, code-focused answers based only on the provided documents.
Include code examples when relevant."""
```

## Limitations

- **Speed**: Local LLMs are slower than cloud APIs
- **Memory**: Requires sufficient RAM for embeddings (4GB+ recommended)
- **Accuracy**: Depends on document quality and model selection
- **Language**: May perform better on English documents

## License

This project is provided as-is for personal and educational use.
