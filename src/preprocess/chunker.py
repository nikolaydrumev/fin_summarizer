from typing import List

def chunk_text(text: str, max_chars: int = 8000) -> List[str]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks = []
    current = []
    current_len = 0

    for p in paragraphs:
        add_len = len(p) + 2
        if current_len + add_len > max_chars and current:
            chunks.append("\n\n".join(current))
            current = [p]
            current_len = len(p)
        else:
            current.append(p)
            current_len += add_len

    if current:
        chunks.append("\n\n".join(current))

    return chunks
