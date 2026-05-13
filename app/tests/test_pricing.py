from app.services.pricing_service import PricingInput, calculate_quote_price

def test_pricing_total():
    out = calculate_quote_price(PricingInput(material=100, machine_time=50, electricity=10, depreciation=10, labor=30, waste_pct='10%', tax_pct=0.16))
    assert out['total'] > 0
    assert out['tax'] > 0
