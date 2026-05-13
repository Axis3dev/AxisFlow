from app.db.base import Base
from app.db.session import engine
from app.db.models import models  # noqa

def main() -> None:
    Base.metadata.create_all(bind=engine)
    print("Base de datos inicializada")

if __name__ == "__main__":
    main()
