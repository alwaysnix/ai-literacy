# AI Literacy for Engineers - Code Examples

Public repository containing code examples and tutorials from the **AI Literacy for Engineers** training program.

## 📚 What's Inside

This repository contains complete, production-ready code examples from our blog tutorials and training materials. Each directory is a standalone project you can clone and run.

### Available Projects

#### 🔍 [RAG System](./rag-system/)
**Tutorial:** [Build a ChatGPT for Your Team Docs](https://ailiteracyclass.com/blog/building-first-rag-system)

A complete Retrieval Augmented Generation (RAG) system with:
- Multiple LLM provider support (Ollama, OpenAI, OpenRouter)
- ChromaDB vector database
- Beautiful Gradio chat interface
- Docker deployment
- Sample documentation included

**Quick Start:**
```bash
cd rag-system
docker-compose build
docker-compose run --rm rag-app python ingest.py
docker-compose up
```

Open http://localhost:7860 and start asking questions!

---

## 🎯 About AI Literacy for Engineers

These examples come from our hands-on training program designed specifically for infrastructure engineers (DevOps, SRE, Platform Engineers, DBAs, Network/Security Engineers).

**What makes our training different:**
- ✅ **No AI background required** - Start from zero
- ✅ **100% hands-on labs** - Build real solutions
- ✅ **Infrastructure focus** - RAG, monitoring, automation, IaC
- ✅ **Production-ready code** - Not toy examples
- ✅ **Multiple LLM options** - Local (Ollama) or Cloud (OpenAI/OpenRouter)

### Learn More

- 🌐 **Website:** [ailiteracyclass.com](https://ailiteracyclass.com)
- 📝 **Blog:** [ailiteracyclass.com/blog](https://ailiteracyclass.com/blog)
- 📧 **Contact:** training@ailiteracy.com
- 🎓 **Register:** [Next Cohort](https://ailiteracyclass.com/register)

---

## 🚀 Getting Started

Each project directory contains:
- Complete source code
- Detailed README with setup instructions
- Docker configuration for easy deployment
- Sample data/documentation
- Troubleshooting guide

**Prerequisites:**
- Docker & Docker Compose installed
- Basic command line knowledge
- 30-60 minutes per tutorial

---

## 📂 Repository Structure

```
ai-literacy/
├── rag-system/              # RAG system tutorial
│   ├── README.md
│   ├── docker-compose.yml
│   ├── app.py
│   └── docs/
├── [future-project-1]/      # Coming soon
├── [future-project-2]/      # Coming soon
└── README.md                # You are here
```

---

## 🤝 Contributing

Found an issue or have a suggestion?

1. Open an issue describing the problem or enhancement
2. Include steps to reproduce (if applicable)
3. Share your environment details (OS, Docker version, etc.)

---

## 📖 Tutorials & Blog Posts

All code in this repository is accompanied by detailed blog tutorials:

- **[Build a ChatGPT for Your Team Docs](https://ailiteracyclass.com/blog/building-first-rag-system)** - RAG system from scratch
- More tutorials coming soon!

---

## 💡 What You'll Learn

By working through these examples, you'll understand:

- **RAG Systems:** How to build intelligent document Q&A systems
- **Vector Databases:** Embeddings, similarity search, ChromaDB
- **LLM Integration:** OpenAI API, Ollama (local), OpenRouter
- **Production Deployment:** Docker, environment management, monitoring
- **Best Practices:** Error handling, logging, configuration management

---

## 🛠️ Technologies Used

- **Python 3.11+** - Primary language
- **LangChain** - LLM orchestration framework
- **ChromaDB** - Vector database
- **Ollama** - Local LLM runtime
- **Gradio** - ML web interfaces
- **Docker** - Containerization
- **OpenAI API** - Cloud LLMs
- **OpenRouter** - Multi-model API gateway

---

## 📜 License

MIT License - Feel free to use these examples for learning and in your own projects.

---

## 🎓 Training Program

Want to master these concepts and more?

**Our 2-week intensive training covers:**

- Week 1: Foundations, LLM APIs, Prompting, RAG Systems
- Week 2: Advanced RAG, AI Agents, Production Deployment, Cost Optimization

**Format:** 2 Saturdays (9am-1:30pm), Hybrid (in-person + virtual)
**Next Cohort:** Check [ailiteracyclass.com/schedule](https://ailiteracyclass.com/schedule)

[Register Now →](https://ailiteracyclass.com/register)

---

## ❓ FAQ

**Q: Do I need AI experience to use these examples?**
A: No! They're designed for infrastructure engineers with no AI background.

**Q: Can I use these in production?**
A: Yes, but add proper security, monitoring, and error handling for production use.

**Q: Which LLM provider should I use?**
A: Ollama (free, private, requires 8GB+ RAM), OpenAI (fast, cloud), or OpenRouter (multi-model access).

**Q: How do I get help?**
A: Open an issue on GitHub or check our [FAQ](https://ailiteracyclass.com/faq).

---

## 🌟 Stay Updated

- ⭐ Star this repo to stay notified of new tutorials
- 📧 Subscribe to our newsletter at [ailiteracyclass.com](https://ailiteracyclass.com)
- 🐦 Follow us for AI tips and updates

---

**Built with ❤️ by the AI Literacy Team**

Empowering infrastructure engineers to leverage AI in their daily work.
