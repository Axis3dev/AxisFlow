from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.paths import DB_PATH, ensure_dirs

ensure_dirs()
engine = create_engine(f"sqlite:///{DB_PATH}", future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
