from app.services.pricing_service import normalize_percent, PricingInput, calculate_price

def test_normalize_percent():
    assert normalize_percent('30%') == 0.3
    assert normalize_percent(30) == 0.3
    assert normalize_percent(0.3) == 0.3

def test_calculate_price_total_positive():
    r = calculate_price(PricingInput(material_cost=100,machine_hours=2,machine_hour_rate=50,energy_cost=10,labor_cost=20,iva_percent=0.16))
    assert r['total'] > r['subtotal']
