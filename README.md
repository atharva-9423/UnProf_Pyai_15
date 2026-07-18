<div align="center">
  <h1>🔍 FAISS Semantic Search</h1>
  <p><strong>A lightning-fast semantic search engine powered by AI.</strong></p>

  [![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
  [![FastAPI](https://img.shields.io/badge/FastAPI-0.100-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
  [![FAISS](https://img.shields.io/badge/FAISS-Vector%20DB-red?style=for-the-badge&logo=facebook&logoColor=white)](https://github.com/facebookresearch/faiss)
  [![Vanilla JS](https://img.shields.io/badge/Frontend-Vanilla_JS-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/)
</div>

<br>

This project demonstrates how to build a powerful semantic search engine using **FastAPI**, **Sentence-Transformers**, and **FAISS**.

> 💡 **What is Semantic Search?** <br>
> Unlike traditional keyword-based search (which looks for exact word matches), semantic search finds results based on the actual *meaning* and context of your query.

---

## 🏗 Architecture

```mermaid
graph TD
    classDef frontend fill:#1E1E25,stroke:#3B5FCC,stroke-width:2px,color:#F5F5F5;
    classDef backend fill:#0B0B0E,stroke:#E23636,stroke-width:2px,color:#F5F5F5;
    classDef ai fill:#232329,stroke:#8B8B93,stroke-width:2px,color:#F5F5F5;

    A[User Interface<br>Vanilla JS + HTML]:::frontend -->|POST /api/search| B(FastAPI Backend):::backend
    B -->|Convert Query| C{Sentence<br>Transformers}:::ai
    C -->|Return Vector Embedding| B
    B -->|Cosine Similarity Search| D[(FAISS Vector Index)]:::ai
    D -->|Top K Results| B
    B -->|JSON Response| A
```

---

## ⚙️ How It Works

The system operates in three main computational phases:

### 1️⃣ Generating Embeddings
To perform semantic search, we must first convert our textual data into numbers that a computer can understand. We use a pre-trained Large Language Model (specifically `all-MiniLM-L6-v2` from the `sentence-transformers` library).

- When the server starts, it takes every document chunk in `documents.py` and passes it through this model.
- The model outputs a **vector embedding** for each chunk. An embedding is a dense array of floating-point numbers (384 dimensions) that captures the semantic meaning of the text. Sentences with similar meanings will have vectors that point in roughly the same direction in this multidimensional space.

### 2️⃣ Storing Embeddings with FAISS
Once we have the embeddings, we need a way to store them and search through them quickly. Traditional databases are not designed for this. Instead, we use **FAISS**.

- **FAISS** is an open-source library developed by Meta (Facebook) specifically optimized for storing large collections of dense vectors and performing rapid similarity searches.
- In our app, we initialize an in-memory FAISS index (`faiss.IndexFlatIP`) and add our document embeddings to it for blazing-fast retrieval.

### 3️⃣ Performing Similarity Search
When a user submits a search query via the frontend:

1. **Query Embedding**: The backend takes the user's search string and passes it through the exact same `sentence-transformers` model to generate a query vector.
2. **Vector Comparison**: The query vector is passed to the FAISS index. FAISS compares the query vector against all the stored document vectors using **Cosine Similarity** (via inner product on L2-normalized vectors).
3. **Nearest Neighbors**: FAISS returns the top *K* closest vectors in the mathematical space. Because distance in this vector space corresponds to semantic similarity, the closest vectors are the documents most relevant to the user's query.
4. **Results**: The backend retrieves the original text associated with these top indices and returns them to the frontend.

---

## 📸 Screenshots

![Search Results UI](screenshot1.png)

![Vector Index Stats](screenshot2.png)

---

## 🚀 Running the Application

To run the application locally, start both the backend and frontend servers in separate terminals:

### Start the API Backend
```bash
.\.venv\Scripts\uvicorn.exe app:app --reload --port 8000
```

### Start the Frontend Server
```bash
.\.venv\Scripts\python.exe -m http.server 8080
```

Then visit 👉 **[http://localhost:8080/templates/index.html](http://localhost:8080/templates/index.html)** in your browser!
