"""
RAG System with Gradio Interface
Retrieval Augmented Generation for team documentation

Supports multiple LLM providers:
- Ollama (local, no API key needed)
- OpenAI (requires OPENAI_API_KEY)
- OpenRouter (requires OPENROUTER_API_KEY)
"""
import os
from langchain_community.embeddings import OllamaEmbeddings
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import gradio as gr

# Initialize components
print("🚀 Initializing RAG system...")

# Determine which LLM provider to use
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama").lower()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")

print(f"📡 LLM Provider: {LLM_PROVIDER}")

# Initialize embeddings based on provider
if LLM_PROVIDER == "ollama":
    print("🔢 Using Ollama embeddings...")
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text",
        base_url=OLLAMA_BASE_URL
    )
else:
    # Always use OpenAI embeddings for cloud providers
    # OpenRouter doesn't support embeddings API, so we use OpenAI even for OpenRouter LLM
    print("🔢 Using OpenAI embeddings...")
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY required for embeddings when using cloud providers. Get one at: https://platform.openai.com/api-keys")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        openai_api_key=OPENAI_API_KEY
    )

# Vector database
print("💾 Loading vector database...")
vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings,
    collection_name="docs"
)

# Retriever - gets relevant documents
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}  # Return top 3 relevant chunks
)

# Initialize LLM based on provider
print(f"🤖 Initializing {LLM_PROVIDER} LLM...")

if LLM_PROVIDER == "ollama":
    llm = Ollama(
        model="llama3.2",
        base_url=OLLAMA_BASE_URL,
        temperature=0.3
    )
    llm_model = "llama3.2 (Ollama)"

elif LLM_PROVIDER == "openai":
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY environment variable is required for OpenAI provider")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.3,
        openai_api_key=OPENAI_API_KEY
    )
    llm_model = "gpt-4o-mini (OpenAI)"

elif LLM_PROVIDER == "openrouter":
    if not OPENROUTER_API_KEY:
        raise ValueError("OPENROUTER_API_KEY environment variable is required for OpenRouter provider")

    llm = ChatOpenAI(
        model="anthropic/claude-3.5-sonnet",
        temperature=0.3,
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base="https://openrouter.ai/api/v1"
    )
    llm_model = "claude-3.5-sonnet (OpenRouter)"

else:
    raise ValueError(f"Unknown LLM_PROVIDER: {LLM_PROVIDER}. Use 'ollama', 'openai', or 'openrouter'")

# Custom prompt template
prompt_template = """You are a helpful assistant that answers questions based on the provided documentation.

Use the following pieces of documentation to answer the question at the end.
If you don't know the answer, just say "I don't have information about that in the documentation."
Always cite which document you got the information from.

Context:
{context}

Question: {question}

Helpful Answer:"""

PROMPT = PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"]
)

# Create RAG chain
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    return_source_documents=True,
    chain_type_kwargs={"prompt": PROMPT}
)

print(f"✅ RAG system ready! Using {llm_model}")

def chat(message, history):
    """
    Chat function for Gradio interface

    Args:
        message: User question
        history: Chat history (not used in this simple version)

    Returns:
        Answer with sources
    """
    try:
        # Get answer from RAG chain
        result = qa_chain.invoke({"query": message})

        # Handle different response formats
        if isinstance(result, dict):
            answer = result.get('result', str(result))
            sources = result.get('source_documents', [])
        else:
            answer = str(result)
            sources = []

        # Format response with sources
        if sources:
            source_list = "\n\n**Sources:**\n"
            for i, doc in enumerate(sources[:3], 1):
                source_file = doc.metadata.get('source', 'Unknown')
                source_list += f"{i}. {source_file}\n"

            answer += source_list

        return answer

    except Exception as e:
        import traceback
        error_msg = f"❌ Error: {str(e)}\n\n"

        # Print full traceback for debugging
        print("Full error traceback:")
        traceback.print_exc()

        if "Connection" in str(e) or "refused" in str(e):
            error_msg += "💡 Tip: Make sure Ollama is running or set LLM_PROVIDER to 'openai' or 'openrouter'"
        elif "API key" in str(e):
            error_msg += "💡 Tip: Set OPENAI_API_KEY or OPENROUTER_API_KEY environment variable"
        else:
            error_msg += f"💡 Debug info: Check docker logs for full error details"

        return error_msg

# Create Gradio interface
demo = gr.ChatInterface(
    chat,
    title=f"🤖 Team Documentation Assistant",
    description=f"Ask me anything about our documentation! Powered by RAG with **{llm_model}**",
    examples=[
        "How do I deploy to production?",
        "What should I do if the service won't start?",
        "How do I deploy to staging?",
        "How do I fix database connection issues?"
    ],
    theme=gr.themes.Soft(),
    retry_btn=None,
    undo_btn=None,
    clear_btn="Clear"
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )
