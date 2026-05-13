from app.core.validators import normalize_percentage

def test_percentage_normalization():
    assert normalize_percentage(30) == 0.3
    assert normalize_percentage("30%") == 0.3
    assert normalize_percentage(0.30) == 0.3
