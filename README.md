# CEO AI Assistant

A lightweight, modular web service for CEO-focused knowledge search and answer generation using embeddings + vector search.

## 🚀 Project Overview

`ceo_ai` turns PDF documents into embeddings and stores them in Qdrant. The API accepts questions, finds relevant context from the vector store, and generates answers with Ollama language models.

## 🧩 Architecture

- `ingestion/`
  - `pdf_loader.py`: scan PDFs and extract text
  - `chunker.py`: split text into overlapping chunks
  - `embedder.py`: call Ollama `nomic-embed-text`
  - `vector_store.py`: store embeddings in Qdrant
- `retrieval/`
  - `query_embedder.py`: embed user query
  - `search.py`: nearest-neighbor search in Qdrant
  - `context_builder.py`: concat results as prompt context
- `generation/`
  - `answer_generator.py`: generate final response (OpenAI/Ollama style)
- `api/server.py`
  - FastAPI endpoint `/query`
- `frontend/index.html`
  - basic JS-based query UI
- `query.py`
  - local CLI flow for experimentation

## 📦 Requirements

- Python 3.11+ recommended
- Qdrant running at `IP:6333`
- Ollama client accessible at `IP:11434`
- `requirements.txt` dependencies


## ⚙️ Quick install

```bash
python -m pip install -r requirements.txt
```

## 🏗️ Run the service

### 1. Ensure backing services are running

- Qdrant: `QdrantClient(host='IP', port=6333)`
- Ollama: `http://IP:11434`

### 2. Create collection (once)

```bash
python ingestion/vector_store.py
```

### 3. Ingest docs

1. put PDF files in `data/DocumentacionEmpresarial`
2. run ingestion flow manually:
```bash
python - <<'PY'
from ingestion.pdf_loader import load_pdfs
from ingestion.chunker import chunk_text
from ingestion.embedder import embed_chunks
from ingestion.vector_store import store_embeddings

raw = load_pdfs('data/DocumentacionEmpresarial')
for doc in raw:
    chunks = chunk_text(doc['text'])
    embs = embed_chunks(chunks)
    store_embeddings(chunks, embs, doc['source'])
PY
```

### 4. Launch API

```bash
uvicorn api.server:app --host 0.0.0.0 --port 8000
```

### 5. Open web UI

Open `frontend/index.html` directly or serve using `python -m http.server`.

## 🧪 CLI Query Runner

```bash
python query.py
```

## 📡 API

POST `/query`
- request body: `{'query': '...'}`
- response: `{'query': '...', 'answer': '...'}`

## ✅ Extensibility

- Add new embedding model in `retrieval/query_embedder.py` and `ingestion/embedder.py`
- Add search filtering in `retrieval/search.py` (by `source` metadata)
- Improve answer generation prompt in `generation/answer_generator.py`
- Support `POST /ingest` and `GET /health` in `api/server.py`

## 🧰 Dev tasks

- Add tests for `chunker`, `embedder`, `query_embedder`, `search`, `context_builder`, `answer_generator`
- Add Dockerfile + compose (Qdrant + Ollama + API)
- Add model config and vector TTL
- Secure CORS / API key

## 🧹 Notes

- Current code uses raw `print` debugging; switch to `logging`.
- Ensure `nomic-embed-text` returns 768-d vectors, consistent with collection config.

---

Powered by CEO subject docs + semantic retrieval.
