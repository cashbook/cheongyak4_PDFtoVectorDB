from pypdf import PdfReader

from app.config import CHUNK_SIZE, CHUNK_OVERLAP


def extract_pages(file_bytes: bytes) -> list[dict]:
    """PDF 바이트에서 페이지별 텍스트를 추출한다.

    Returns:
        [{"page_number": 1, "text": "..."}, ...]
    """
    reader = PdfReader(file_bytes)
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append({"page_number": i, "text": text})
    return pages


def split_into_chunks(text: str) -> list[str]:
    """텍스트를 고정 크기로 분할한다 (오버랩 포함)."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + CHUNK_SIZE
        chunks.append(text[start:end])
        start += CHUNK_SIZE - CHUNK_OVERLAP
    return chunks


def process_pdf(file_bytes: bytes) -> list[dict]:
    """PDF → 페이지별 청크 리스트로 변환.

    Returns:
        [{"page_number": 1, "chunk_index": 0, "content": "..."}, ...]
    """
    pages = extract_pages(file_bytes)
    results = []
    for page in pages:
        chunks = split_into_chunks(page["text"])
        for idx, chunk in enumerate(chunks):
            results.append({
                "page_number": page["page_number"],
                "chunk_index": idx,
                "content": chunk,
            })
    return results
