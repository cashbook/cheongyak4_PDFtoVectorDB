import google.generativeai as genai

from app.config import GOOGLE_API_KEY, EMBEDDING_MODEL

genai.configure(api_key=GOOGLE_API_KEY)


def get_embeddings(texts: list[str]) -> list[list[float]]:
    """Google text-embedding-004로 텍스트 리스트의 임베딩을 반환한다."""
    response = genai.embed_content(
        model=EMBEDDING_MODEL,
        content=texts,
        task_type="RETRIEVAL_DOCUMENT",
    )
    return response["embedding"]


def get_query_embedding(text: str) -> list[float]:
    """검색 쿼리용 임베딩을 반환한다."""
    response = genai.embed_content(
        model=EMBEDDING_MODEL,
        content=text,
        task_type="RETRIEVAL_QUERY",
    )
    return response["embedding"]
