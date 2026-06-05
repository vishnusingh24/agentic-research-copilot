# Agentic Research Copilot

An AI-powered research assistant that can answer questions from uploaded documents and live web data.

## Features

- Multi-document support (PDF, CSV, TXT)
- FAISS Vector Database
- Sentence Transformers Embeddings
- Ollama Local LLM
- Tavily Web Search
- Agentic Tool Selection
- Chat History
- Source Attribution
- Streamlit UI

## Tech Stack

- Python
- LangChain
- Ollama
- FAISS
- Sentence Transformers
- Tavily API
- Streamlit

## Architecture

User Query
↓
Agent
↓
Document Tool | Web Tool | Both
↓
FAISS + Tavily
↓
Ollama
↓
Final Answer

## Run Locally

```bash
pip install -r requirements.txt

streamlit run app.py
```

## Future Improvements

- LangGraph Agent
- Memory
- PDF Report Generation
- Multi-Agent Research Workflows