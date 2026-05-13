from app.core.folio_manager import build_folio

def test_folio():
    assert build_folio('AX', 150) == 'AX-000150'
