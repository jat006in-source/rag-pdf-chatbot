from core.store import get_collection, add_chunks, search

def test_search_finds_relevant_chunk(tmp_path):
    col = get_collection(str(tmp_path))
    add_chunks([
        {"text": "Photosynthesis converts sunlight into chemical energy in plants.", "page": 1, "source": "bio.pdf", "chunk": 0},
        {"text": "TCP is a connection-oriented transport protocol.", "page": 2, "source": "net.pdf", "chunk": 0},
    ], col)
    hits = search("how do plants get energy from sunlight?", k=1, collection=col)
    assert hits[0]["source"] == "bio.pdf"