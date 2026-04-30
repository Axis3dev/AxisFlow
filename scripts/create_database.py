import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))

from backend.app.database.base import Base
from backend.app.database.session import engine
from backend.app.models import entities  # noqa: F401


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("Base de datos inicializada")
