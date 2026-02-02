from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.search_service import search

router = APIRouter(prefix="/api", tags=["search"])


@router.get("/search")
def search_documents(
    q: str = Query(..., min_length=1, description="검색 쿼리"),
    top_k: int = Query(5, ge=1, le=20, description="반환할 결과 수"),
    db: Session = Depends(get_db),
):
    """쿼리와 유사한 문서 청크를 벡터 검색한다."""
    results = search(query=q, db=db, top_k=top_k)
    return {"query": q, "results": results}
