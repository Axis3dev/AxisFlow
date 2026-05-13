import pytest
from app.services.stl_analysis_service import analyze_stl

def test_stl_missing_file():
    with pytest.raises(Exception):
        analyze_stl('missing_file.stl')
