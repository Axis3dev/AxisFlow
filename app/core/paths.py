from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / ".local_data"
STORAGE_DIR = ROOT / "app" / "storage"
DB_PATH = DATA_DIR / "axis3d_local.db"
EXPORTS_DIR = STORAGE_DIR / "exports"
BACKUPS_DIR = STORAGE_DIR / "backups"

def ensure_dirs() -> None:
    for path in [DATA_DIR, STORAGE_DIR, EXPORTS_DIR, BACKUPS_DIR, STORAGE_DIR / "attachments", STORAGE_DIR / "quotes", STORAGE_DIR / "orders"]:
        path.mkdir(parents=True, exist_ok=True)
