from sqlalchemy.orm import Session

from app.models import DocumentChunk, Document
from app.services.embedding_service import get_query_embedding


def search(query: str, db: Session, top_k: int = 5) -> list[dict]:
    """쿼리와 가장 유사한 청크를 cosine distance로 검색한다."""
    query_embedding = get_query_embedding(query)

    results = (
        db.query(
            DocumentChunk.content,
            DocumentChunk.page_number,
            Document.filename,
            DocumentChunk.embedding.cosine_distance(query_embedding).label("distance"),
        )
        .join(Document, DocumentChunk.document_id == Document.id)
        .order_by("distance")
        .limit(top_k)
        .all()
    )

    return [
        {
            "content": r.content,
            "page_number": r.page_number,
            "filename": r.filename,
            "score": round(1 - r.distance, 4),
        }
        for r in results
    ]
