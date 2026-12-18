import chromadb
from sentence_transformers import SentenceTransformer

_model = None

def embed(texts):
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model.encode(texts, normalize_embeddings=True).tolist()

def get_collection(path="chroma_db", name="documents"):
    return chromadb.PersistentClient(path=path).get_or_create_collection(name)

def add_chunks(chunks, collection=None):
    collection = collection or get_collection()
    ids = [f"{c['source']}-p{c['page']}-c{c['chunk']}" for c in chunks]
    collection.upsert(
        ids=ids,
        documents=[c["text"] for c in chunks],
        embeddings=embed([c["text"] for c in chunks]),
        metadatas=[{"source": c["source"], "page": c["page"]} for c in chunks],
    )

def search(query, k=4, collection=None):
    collection = collection or get_collection()
    n = collection.count()
    if n == 0:
        return []
    res = collection.query(query_embeddings=embed([query]), n_results=min(k, n))
    return [
        {"text": d, "source": m["source"], "page": m["page"], "distance": dist}
        for d, m, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0])
    ]