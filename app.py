
from fastapi import FastAPI  
from pydantic import BaseModel 
from fastapi.middleware.cors import CORSMiddleware  
from sentence_transformers import SentenceTransformer 
import faiss 
from pathlib import Path
import sys
import importlib.util
import time

ROOT_DIR = Path(__file__).resolve().parent
documents_path = ROOT_DIR / "documents.py"
if not documents_path.exists():
    raise ImportError(f"Could not find documents.py in {ROOT_DIR}")

spec = importlib.util.spec_from_file_location("documents", documents_path)
if spec is None or spec.loader is None:
    raise ImportError(f"Could not load documents module from {documents_path}")

documents = importlib.util.module_from_spec(spec)
spec.loader.exec_module(documents)
DOCUMENT_CHUNKS = documents.DOCUMENT_CHUNKS

MODEL_NAME = "all-MiniLM-L6-v2"

app = FastAPI(title="FAISS Semantic Search API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = SentenceTransformer(MODEL_NAME)

chunk_texts = [doc["text"] for doc in DOCUMENT_CHUNKS]
embeddings = model.encode(chunk_texts, convert_to_numpy=True, show_progress_bar=False)
embeddings = embeddings.astype("float32")
faiss.normalize_L2(embeddings)

dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)
index.add(embeddings)


class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


@app.get("/api/status")
def status():
    return {
        "status": "ready",
        "total_chunks": index.ntotal,
        "dimension": dimension,
        "model": MODEL_NAME,
    }


@app.post("/api/search")
def search(request: SearchRequest):
    start_time = time.time()
    
    query_vec = model.encode([request.query], convert_to_numpy=True).astype("float32")
    faiss.normalize_L2(query_vec)

    scores, indices = index.search(query_vec, request.top_k)

    results = [
        {
            "rank": rank,
            "source": DOCUMENT_CHUNKS[idx]["source"],
            "text": DOCUMENT_CHUNKS[idx]["text"],
            "score": float(score),
        }
        for rank, (idx, score) in enumerate(zip(indices[0], scores[0]), start=1)
    ]

    search_time_ms = int((time.time() - start_time) * 1000)

    return {
        "query": request.query, 
        "results": results,
        "search_time_ms": search_time_ms,
        "total_indexed": index.ntotal
    }