# PDF Vector Search

PDF 문서를 벡터 임베딩으로 변환하여 PostgreSQL(pgvector)에 저장하고, 유사도 검색을 수행하는 웹 애플리케이션.

## 기술 스택

- **Backend**: FastAPI
- **Database**: PostgreSQL + pgvector
- **Embedding**: Google text-embedding-004
- **PDF 파싱**: pypdf
- **ORM**: SQLAlchemy

## 프로젝트 구조

```
app/
├── main.py                 # FastAPI 앱 엔트리포인트
├── config.py               # 환경변수 및 설정
├── database.py             # DB 연결 및 초기화
├── models.py               # SQLAlchemy 모델
├── routers/
│   ├── upload.py           # PDF 업로드 API
│   └── search.py           # 벡터 검색 API
├── services/
│   ├── pdf_service.py      # PDF 파싱 및 청크 분할
│   ├── embedding_service.py # Google 임베딩
│   └── search_service.py   # 벡터 유사도 검색
└── templates/
    └── index.html          # 웹 UI
```

## 사전 준비

1. **PostgreSQL** 실행 및 `vectordb` 데이터베이스 생성
2. **pgvector** 확장 설치 (앱 시작 시 자동 활성화)
3. **Google AI API 키** 발급

```sql
CREATE DATABASE vectordb;
```

## 설치 및 실행

```bash
# 의존성 설치
pip install -r requirements.txt

# 환경변수 설정
cp .env.example .env
# .env 파일에 GOOGLE_API_KEY 입력

# 서버 실행
uvicorn app.main:app --reload
```

브라우저에서 `http://localhost:8000` 접속.

## API

| Method | Endpoint       | 설명              |
|--------|---------------|-------------------|
| GET    | `/`           | 웹 UI             |
| POST   | `/api/upload` | PDF 업로드 및 저장 |
| GET    | `/api/search` | 벡터 유사도 검색   |
