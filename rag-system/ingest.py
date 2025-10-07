"""
Document Ingestion Script
Loads documents and creates vector embeddings

Supports multiple embedding providers:
- Ollama (local, no API key needed)
- OpenAI (requires OPENAI_API_KEY)
- OpenRouter (requires OPENROUTER_API_KEY)
"""
import os
import glob
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

def ingest_documents():
    """Load and process documents into vector database"""

    print("📚 Loading documents from ./docs...")

    # Load all markdown files
    loader = DirectoryLoader(
        './docs',
        glob="**/*.md",
        loader_cls=TextLoader,
        show_progress=True
    )

    documents = loader.load()
    print(f"✅ Loaded {len(documents)} documents")

    # Split documents into chunks
    print("✂️  Splitting documents into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )

    chunks = text_splitter.split_documents(documents)
    print(f"✅ Created {len(chunks)} chunks")

    # Determine which embedding provider to use
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama").lower()
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")

    print(f"📡 Using {LLM_PROVIDER} for embeddings...")

    # Create embeddings based on provider
    if LLM_PROVIDER == "ollama":
        embeddings = OllamaEmbeddings(
            model="nomic-embed-text",
            base_url=OLLAMA_BASE_URL
        )
    else:
        # Always use OpenAI embeddings for cloud providers
        # OpenRouter doesn't support embeddings API, so we use OpenAI even for OpenRouter LLM
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY required for embeddings when using cloud providers. Get one at: https://platform.openai.com/api-keys")

        embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            openai_api_key=OPENAI_API_KEY
        )

    # Store in ChromaDB
    print("💾 Storing in vector database...")
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="./chroma_db",
        collection_name="docs"
    )

    print("✨ Ingestion complete!")
    print(f"📊 Total chunks stored: {len(chunks)}")

    return vectorstore

if __name__ == "__main__":
    ingest_documents()
