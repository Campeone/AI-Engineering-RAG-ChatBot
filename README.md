# 🤖 AI Engineering RAG Chatbot

A production-style **Retrieval-Augmented Generation (RAG)** chatbot built with modern AI engineering practices.  
This system answers questions about AI Engineering using textbooks as its knowledge base.

---

## 🚀 Overview

This project implements a full **end-to-end RAG pipeline**:

- Load and process AI textbooks (PDFs)
- Chunk and embed documents
- Store embeddings in a vector database (ChromaDB)
- Perform **hybrid retrieval** (Vector + BM25)
- Improve relevance using **cross-encoder reranking**
- Generate grounded answers using an LLM
- Serve via an interactive **Streamlit chat interface**

---

## 🧠 Architecture
```
User Query
↓
Hybrid Retrieval (Vector + BM25)
↓
Reranking (Cross-Encoder)
↓
Top-K Relevant Chunks
↓
Prompt Construction
↓
LLM (OpenAI)
↓
Final Answer (with Sources)

```
---

## ⚙️ Features

- ✅ Hybrid Retrieval (Semantic + Keyword search)
- ✅ Cross-Encoder Reranking for high relevance
- ✅ ChromaDB Vector Store
- ✅ Streamlit Chat UI
- ✅ Source Document Transparency
- ✅ Streaming Response Simulation
- ✅ Modular, production-style codebase

---

## 📁 Project Structure

```

.
├── app/
│   └── streamlit_app.py        # Streamlit UI
├── ingestion/
│   ├── load_documents.py
│   ├── chunk_documents.py
│   └── embed_store.py
├── retrieval/
│   ├── vector_search.py
│   ├── bm25_search.py
│   ├── hybrid_retriever.py
│   └── reranker.py
├── generation/
│   ├── prompt_template.py
│   ├── generator.py
│   └── rag_pipeline.py
├── vectorstore/               # Persisted embeddings
├── requirements.txt
├── Dockerfile
└── README.md

````

---

## 🛠️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-engineering-rag-chatbot.git
cd ai-engineering-rag-chatbot
````

---

### 2. Create environment

```bash
conda create -n rag-chatbot python=3.10
conda activate rag-chatbot
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Set API Key

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## 📚 Data Ingestion

Place your AI textbooks (PDFs) inside:

```
AI_pdf_files/
```

Then run:

```bash
python -m ingestion.embed_store
```

This will:

* Load PDFs
* Chunk documents
* Generate embeddings
* Store them in `vectorstore/`

---

## 🧪 Run the RAG Pipeline (CLI Test)

```bash
python -m generation.rag_pipeline
```

---

## 💬 Run Streamlit App

```bash
streamlit run app/streamlit_app.py
```

Then open:

```
http://localhost:8501
```

---

## 🐳 Docker Deployment (Hugging Face Spaces)

This project includes a Dockerfile for deployment.

### Steps:

1. Push project to Hugging Face Spaces (Docker template)
2. Add environment variable:

```
OPENAI_API_KEY=your_key
```

3. App will automatically run on port `7860`

---

## ⚡ Performance Optimizations

* Caching BM25 retriever using `lru_cache`
* Caching vector store loading
* Precomputed embeddings (no runtime recomputation)
* Efficient chunking strategy

---

## 📊 Tech Stack

* **LLM**: OpenAI GPT models
* **Embeddings**: text-embedding-3-small
* **Vector DB**: ChromaDB
* **Framework**: LangChain
* **Reranking**: SentenceTransformers CrossEncoder
* **Frontend**: Streamlit
* **Deployment**: Docker + Hugging Face Spaces

---

## 🎯 Key Learnings

* Importance of retrieval quality in RAG systems
* Trade-offs between semantic and keyword search
* Latency challenges in real-world AI systems
* Modular design for scalable AI pipelines
* Prompt engineering for grounded responses

---

## 🚀 Future Improvements

* Query rewriting for better retrieval
* Evaluation pipeline (RAG metrics)
* Streaming responses via true token streaming
* Multi-turn conversational memory
* Cloud deployment optimization
* UI enhancements (filters, citations, highlighting)

---

## 📌 Author

**Ojo Timilehin**
AI Engineer | Data Scientist

---

## ⭐ Acknowledgements

This project is inspired by modern AI engineering practices in building scalable and reliable RAG systems.

---

## 📄 License

This project is open-source and available under the MIT License.

---
