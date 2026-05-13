def normalize_percentage(value: float | str | int) -> float:
    if isinstance(value, str):
        value = value.strip().replace("%", "")
        value = float(value)
    value = float(value)
    if value > 1:
        return value / 100
    if value < 0:
        raise ValueError("El porcentaje no puede ser negativo")
    return value
