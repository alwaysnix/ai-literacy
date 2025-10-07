# RAG System - Complete Working Example

A production-ready Retrieval Augmented Generation (RAG) system with multiple LLM provider support.

## Features

- 🔍 Smart document search with ChromaDB vector database
- 🤖 **Multiple LLM providers**: Ollama (local), OpenAI, or OpenRouter
- 💬 Beautiful chat interface using Gradio
- 🐳 Docker deployment - just `docker-compose up`
- 📚 Sample documentation included
- 🔑 No API keys required (if using Ollama)

## Prerequisites

- Docker & Docker Compose installed
- **Option 1 (Ollama):** 8GB+ RAM for local LLM
- **Option 2 (OpenAI/OpenRouter):** API key from provider
- 30 minutes of your time

## Quick Start

Choose your LLM provider:

### Option 1: Using Ollama (Local, No API Key)

```bash
# 1. Start Ollama
docker-compose --profile ollama up -d ollama

# Wait for it to be ready (about 10 seconds)
sleep 10

# 2. Pull models (this will take a few minutes)
docker exec rag-ollama ollama pull llama3.2
docker exec rag-ollama ollama pull nomic-embed-text

# 3. Build and ingest
docker-compose build rag-app
docker-compose run --rm rag-app python ingest.py

# 4. Start RAG system
docker-compose up
```

### Option 2: Using OpenAI

```bash
# 1. Create .env file
cp .env.example .env

# 2. Edit .env and set:
# LLM_PROVIDER=openai
# OPENAI_API_KEY=your_key_here

# 3. Build and ingest
docker-compose build rag-app
docker-compose run --rm rag-app python ingest.py

# 4. Start RAG system
docker-compose up
```

### Option 3: Using OpenRouter

```bash
# 1. Create .env file
cp .env.example .env

# 2. Edit .env and set:
# LLM_PROVIDER=openrouter
# OPENROUTER_API_KEY=your_key_here

# 3. Build and ingest
docker-compose build rag-app
docker-compose run --rm rag-app python ingest.py

# 4. Start RAG system
docker-compose up
```

### Access the Interface

Open your browser to: **http://localhost:7860**

## Try These Questions

- "How do I deploy to production?"
- "What should I do if the service won't start?"
- "How do I deploy to staging?"
- "How do I fix database connection issues?"

## Project Structure

```
rag-system/
├── docker-compose.yml     # Docker orchestration
├── Dockerfile            # RAG app container
├── requirements.txt      # Python dependencies
├── app.py               # Main RAG application
├── ingest.py            # Document ingestion
├── docs/                # Your documentation
│   ├── deployment.md
│   └── troubleshooting.md
└── chroma_db/           # Vector database (auto-created)
```

## Adding Your Own Documents

1. Add markdown files to `./docs/` directory
2. Re-run ingestion:
```bash
docker-compose run --rm rag-app python ingest.py
```
3. Restart the app:
```bash
docker-compose restart rag-app
```

## LLM Provider Comparison

| Provider | Cost | Speed | Privacy | Setup |
|----------|------|-------|---------|-------|
| **Ollama** | Free | Medium | 100% Private | Requires 8GB+ RAM |
| **OpenAI** | $0.15/1M tokens | Fast | Sent to OpenAI | API key only |
| **OpenRouter** | Varies by model | Fast | Sent to provider | API key only |

### Switching Providers

Edit `.env`:
```bash
# Use Ollama (local)
LLM_PROVIDER=ollama

# Use OpenAI
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...

# Use OpenRouter (access to multiple models)
LLM_PROVIDER=openrouter
OPENROUTER_API_KEY=sk-or-...
```

Then restart:
```bash
docker-compose restart rag-app
```

## Customization

### Change Ollama Model

```bash
# Pull different model
docker exec rag-ollama ollama pull llama3.1:8b

# Update app.py line 71:
# Change: model="llama3.2" to model="llama3.1:8b"
```

### Change OpenAI Model

Edit `app.py` line 79:
```python
llm = ChatOpenAI(
    model="gpt-4o",  # or gpt-4, gpt-3.5-turbo
    temperature=0.3,
    openai_api_key=OPENAI_API_KEY
)
```

### Change OpenRouter Model

Edit `app.py` line 87:
```python
llm = ChatOpenAI(
    model="anthropic/claude-3.5-sonnet",  # or any OpenRouter model
    # Other options:
    # "meta-llama/llama-3.1-70b-instruct"
    # "google/gemini-pro"
    # "openai/gpt-4"
    temperature=0.3,
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1"
)
```

### Adjust Chunk Size

Edit `ingest.py`:
```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,   # Smaller = more precise
    chunk_overlap=100
)
```

### Return More Context

Edit `app.py`:
```python
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 5}  # Return top 5 chunks
)
```

## Troubleshooting

### "ModuleNotFoundError"
```bash
docker-compose build --no-cache
```

### "Ollama connection refused"
```bash
# Check Ollama is running
docker ps | grep ollama

# Check logs
docker logs rag-ollama
```

### "No documents found"
```bash
# Re-run ingestion
docker-compose run --rm rag-app python ingest.py
```

### Slow responses
```bash
# Use smaller model
docker exec rag-ollama ollama pull llama3.2:1b

# Update app.py model name
```

## Useful Commands

```bash
# View logs
docker-compose logs -f

# Stop everything
docker-compose down

# Reset database
docker-compose down -v
rm -rf chroma_db

# Re-ingest documents
docker-compose run --rm rag-app python ingest.py

# Check what's running
docker-compose ps
```

## Architecture

```
┌─────────────┐
│   Gradio    │ ← User interface
│     UI      │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  RAG App    │ ← Orchestrates everything
└──────┬──────┘
       │
   ┌───┴────┬──────────┬──────────┐
   │        │          │          │
   ▼        ▼          ▼          ▼
┌─────┐ ┌──────┐ ┌─────────┐ ┌────────┐
│Docs │ │Chroma│ │ Ollama  │ │Embeddings│
│ DB  │ │Vector│ │  LLM    │ │  Model  │
└─────┘ └──────┘ └─────────┘ └────────┘
```

## Production Deployment

### Add Authentication

Edit `app.py`:
```python
demo.launch(
    server_name="0.0.0.0",
    auth=("username", "password")
)
```

### Add Monitoring

```python
import time

def chat(message, history):
    start = time.time()
    result = qa_chain({"query": message})
    duration = time.time() - start

    print(f"Query: {message}")
    print(f"Duration: {duration:.2f}s")

    return result['result']
```

## License

MIT

## Support

For issues or questions, please open an issue on GitHub or contact the AI Literacy team.

**Want to learn more?** Check out our [AI Literacy Training](https://ailiteracyclass.com)
