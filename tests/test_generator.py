
from core.generator import build_prompt


def test_prompt_contains_question():
    chunks = [
        {
            "text": "Python is a programming language.",
            "source": "sample.pdf",
            "page": 1
        }
    ]

    prompt = build_prompt("What is Python?", chunks)

    assert "What is Python?" in prompt


def test_prompt_contains_source_and_page():
    chunks = [
        {
            "text": "Python is easy to learn.",
            "source": "sample.pdf",
            "page": 2
        }
    ]

    prompt = build_prompt("Explain Python", chunks)

    assert "sample.pdf" in prompt
    assert "Page: 2" in prompt
