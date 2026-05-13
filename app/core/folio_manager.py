def build_folio(prefix: str, number: int, width: int = 6) -> str:
    return f"{prefix}-{number:0{width}d}"
