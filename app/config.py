import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://admin:admin@localhost:5432/vectordb")

EMBEDDING_MODEL = "models/text-embedding-004"
EMBEDDING_DIMENSION = 768

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
