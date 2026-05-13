from dataclasses import dataclass
from app.core.validators import normalize_percentage

@dataclass
class PricingInput:
    material: float
    machine_time: float
    electricity: float
    depreciation: float
    labor: float
    postprocess: float = 0
    packaging: float = 0
    design: float = 0
    waste_pct: float | str = 0
    contingency_pct: float | str = 0
    discount_pct: float | str = 0
    tax_pct: float | str = 0.16


def calculate_quote_price(data: PricingInput) -> dict:
    subtotal_cost = data.material + data.machine_time + data.electricity + data.depreciation + data.labor + data.postprocess + data.packaging + data.design
    waste = subtotal_cost * normalize_percentage(data.waste_pct)
    contingency = subtotal_cost * normalize_percentage(data.contingency_pct)
    base = subtotal_cost + waste + contingency
    discount = base * normalize_percentage(data.discount_pct)
    taxable = base - discount
    tax = taxable * normalize_percentage(data.tax_pct)
    total = taxable + tax
    margin = 0 if total == 0 else (total - subtotal_cost) / total
    return {"subtotal_cost": round(subtotal_cost,2), "waste": round(waste,2), "contingency": round(contingency,2), "discount": round(discount,2), "tax": round(tax,2), "total": round(total,2), "margin": round(margin,4)}
