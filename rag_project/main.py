"""Main RAG application with document loading, embeddings, and conversational loop."""

import os
from pathlib import Path
from typing import List

from langchain_ollama import ChatOllama
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredFileLoader,
    UnstructuredWordDocumentLoader,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.documents import Document

from config import (
    DATA_PATH,
    DB_PATH,
    LLM_MODEL,
    LLM_BASE_URL,
    LLM_TEMPERATURE,
    EMBEDDING_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    RETRIEVER_K,
    SYSTEM_PROMPT,
)


def load_documents() -> List[Document]:
    """Load documents from DATA_PATH directory.
    
    Supports: PDF, TXT, DOCX, DOC, MD files.
    Returns a list of loaded documents.
    """
    documents = []
    
    if not DATA_PATH.exists():
        print(f"Warning: DATA_PATH '{DATA_PATH}' does not exist. Creating it...")
        DATA_PATH.mkdir(parents=True, exist_ok=True)
        return documents
    
    for file in os.listdir(DATA_PATH):
        file_path = os.path.join(DATA_PATH, file)
        
        try:
            if file.endswith(".pdf"):
                loader = PyPDFLoader(file_path)
                documents.extend(loader.load())
                print(f"✓ Loaded PDF: {file}")
            
            elif file.endswith(".txt"):
                loader = TextLoader(file_path, encoding="utf-8")
                documents.extend(loader.load())
                print(f"✓ Loaded TXT: {file}")
            
            elif file.endswith((".docx", ".doc")):
                loader = UnstructuredWordDocumentLoader(file_path)
                documents.extend(loader.load())
                print(f"✓ Loaded DOCX/DOC: {file}")
            
            elif file.endswith(".md"):
                loader = UnstructuredFileLoader(file_path)
                documents.extend(loader.load())
                print(f"✓ Loaded MD: {file}")
            
            else:
                print(f"⚠ Unsupported file format: {file}")
        
        except Exception as e:
            print(f"✗ Error loading {file}: {e}")
    
    return documents


def create_retriever(documents: List[Document]):
    """Create vector store and retriever from documents.
    
    Args:
        documents: List of loaded documents
    
    Returns:
        retriever: LangChain retriever object
    """
    if not documents:
        raise ValueError("No documents to process. Please add files to the Knowledge directory.")
    
    # Split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )
    chunks = text_splitter.split_documents(documents)
    print(f"\n✓ Created {len(chunks)} chunks from {len(documents)} documents")
    
    # Create embeddings and vector store
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(DB_PATH)
    )
    print(f"✓ Vector DB created at: {DB_PATH}")
    
    # Create retriever
    retriever = vectorstore.as_retriever(search_kwargs={"k": RETRIEVER_K})
    print(f"✓ Retriever configured (k={RETRIEVER_K})")
    
    return retriever


def initialize_llm() -> ChatOllama:
    """Initialize the LLM.
    
    Returns:
        llm: ChatOllama instance
    """
    llm = ChatOllama(
        model=LLM_MODEL,
        base_url=LLM_BASE_URL,
        temperature=LLM_TEMPERATURE
    )
    print(f"✓ LLM initialized: {LLM_MODEL} at {LLM_BASE_URL}")
    return llm


def create_prompt() -> ChatPromptTemplate:
    """Create the chat prompt template for RAG.
    
    Returns:
        prompt: ChatPromptTemplate instance
    """
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("system", "Previous conversation:\n{history}"),
        ("system", "Context from documents:\n{context}"),
        ("human", "{input}")
    ])
    return prompt


def format_chat_history(chat_history: List) -> str:
    """Format chat history for the prompt.
    
    Args:
        chat_history: List of HumanMessage and AIMessage objects
    
    Returns:
        formatted_history: String representation of chat history
    """
    if not chat_history:
        return ""
    
    history_lines = []
    for msg in chat_history[-4:]:  # Show last 4 messages for context
        if isinstance(msg, HumanMessage):
            history_lines.append(f"User: {msg.content}")
        elif isinstance(msg, AIMessage):
            history_lines.append(f"Assistant: {msg.content}")
    
    return "\n".join(history_lines)


def run_conversation(llm: ChatOllama, retriever, prompt: ChatPromptTemplate):
    """Run the main conversation loop.
    
    Args:
        llm: ChatOllama instance
        retriever: LangChain retriever
        prompt: ChatPromptTemplate instance
    """
    chat_history = []
    print("\n" + "="*60)
    print("📚 Document Conversational RAG")
    print("="*60)
    print("Type 'exit' to end the conversation, 'clear' to reset history\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == "exit":
                print("\n✓ Conversation ended. Goodbye!")
                break
            
            if user_input.lower() == "clear":
                chat_history = []
                print("✓ Chat history cleared\n")
                continue
            
            # Retrieve relevant documents
            try:
                retrieved_docs = retriever.invoke(user_input)
            except AttributeError:
                # Fallback for different retriever API versions
                retrieved_docs = retriever.get_relevant_documents(user_input)
            
            context = "\n".join([doc.page_content for doc in retrieved_docs])
            
            # Generate response
            history_str = format_chat_history(chat_history)
            formatted_prompt = prompt.format(
                history=history_str,
                context=context,
                input=user_input
            )
            
            # Get response from LLM
            try:
                # Try langchain_ollama style invoke
                response_obj = llm.invoke(formatted_prompt)
                response = getattr(response_obj, "content", str(response_obj))
            except Exception:
                # Fallback for older API
                response = llm(formatted_prompt)
            
            # Update chat history
            chat_history.append(HumanMessage(content=user_input))
            chat_history.append(AIMessage(content=response))
            
            print(f"\nAssistant: {response}\n")
        
        except KeyboardInterrupt:
            print("\n\n✓ Conversation interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n✗ Error: {e}\n")


def main():
    """Main entry point for the RAG application."""
    try:
        print("🚀 Starting RAG Application...\n")
        
        # Load documents
        print("📖 Loading documents...")
        documents = load_documents()
        
        if not documents:
            print("\n✗ No documents loaded. Please add files to the Knowledge directory.")
            return
        
        print(f"✓ Total documents loaded: {len(documents)}\n")
        
        # Create retriever
        print("🔧 Setting up retriever...")
        retriever = create_retriever(documents)
        
        # Initialize LLM
        print("\n🤖 Initializing LLM...")
        llm = initialize_llm()
        
        # Create prompt
        print("✓ Prompt template created\n")
        prompt = create_prompt()
        
        # Run conversation loop
        run_conversation(llm, retriever, prompt)
    
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
