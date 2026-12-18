def chunk_text(text, size=500, overlap=100):
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")
    chunks, start = [], 0
    while start < len(text):
        chunk = text[start:start + size].strip()
        if chunk:
            chunks.append(chunk)
        if start + size >= len(text):
            break
        start += size - overlap
    return chunks

def chunk_pages(pages, size=500, overlap=100):
    out = []
    for p in pages:
        for j, c in enumerate(chunk_text(p["text"], size, overlap)):
            out.append({"text": c, "page": p["page"], "source": p["source"], "chunk": j})
    return out