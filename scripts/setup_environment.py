from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

REQUIRED_DIRS = [
    BASE_DIR / "data/database",
    BASE_DIR / "data/files",
    BASE_DIR / "data/backups",
    BASE_DIR / "data/exports",
    BASE_DIR / "logs",
]


def main() -> None:
    for path in REQUIRED_DIRS:
        path.mkdir(parents=True, exist_ok=True)

    test_file = BASE_DIR / "logs/.write_test"
    test_file.write_text("ok", encoding="utf-8")
    test_file.unlink(missing_ok=True)

    print("Entorno inicializado correctamente")


if __name__ == "__main__":
    main()
