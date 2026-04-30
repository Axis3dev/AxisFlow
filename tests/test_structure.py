from pathlib import Path


def test_required_directories_exist():
    required = [
        "backend/app",
        "desktop_app/app",
        "mobile_web",
        "shared",
        "data/database",
        "logs",
    ]
    for rel in required:
        assert Path(rel).exists(), f"Missing {rel}"
