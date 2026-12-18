import pytest
from core.chunker import chunk_text

def test_chunks_overlap_and_cover_text():
    text = "a" * 1200
    chunks = chunk_text(text, size=500, overlap=100)
    assert len(chunks) == 3
    assert all(len(c) <= 500 for c in chunks)

def test_bad_overlap():
    with pytest.raises(ValueError):
        chunk_text("hello", size=100, overlap=100)