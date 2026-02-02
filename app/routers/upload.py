import io

from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Document, DocumentChunk
from app.services.pdf_service import process_pdf
from app.services.embedding_service import get_embeddings

router = APIRouter(prefix="/api", tags=["upload"])


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """PDF 파일을 업로드하고, 청크 분할 → 임베딩 → DB 저장."""
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="PDF 파일만 업로드할 수 있습니다.")

    content = await file.read()
    file_bytes = io.BytesIO(content)

    # PDF 파싱 및 청크 분할
    chunks = process_pdf(file_bytes)
    if not chunks:
        raise HTTPException(status_code=400, detail="PDF에서 텍스트를 추출할 수 없습니다.")

    # 임베딩 생성 (배치)
    texts = [c["content"] for c in chunks]
    embeddings = get_embeddings(texts)

    # DB 저장
    page_count = max(c["page_number"] for c in chunks)
    doc = Document(filename=file.filename, page_count=page_count)
    db.add(doc)
    db.flush()

    for chunk_data, embedding in zip(chunks, embeddings):
        db_chunk = DocumentChunk(
            document_id=doc.id,
            page_number=chunk_data["page_number"],
            chunk_index=chunk_data["chunk_index"],
            content=chunk_data["content"],
            embedding=embedding,
        )
        db.add(db_chunk)

    db.commit()

    return {
        "message": "업로드 완료",
        "filename": file.filename,
        "page_count": page_count,
        "chunk_count": len(chunks),
    }
